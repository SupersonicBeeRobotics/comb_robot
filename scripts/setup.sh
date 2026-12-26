#!/usr/bin/env bash
# Comb Robot workspace helper, used by the dev container and the VS Code tasks.
#
# Sources are the sibling checkouts of this repository. build, install and log go to
# $BUILD_ROOT (the dev container sets ~/comb_ws, persisted on the host). colcon builds only
# the targets below and their dependencies, so other checkouts next to this one are ignored.
set -eo pipefail
distro=${ROS_DISTRO:-lyrical}
# shellcheck source=/dev/null
source "/opt/ros/$distro/setup.bash"
repo=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)
src=$(dirname "$repo")
work=${BUILD_ROOT:-$HOME/comb_ws}

# Top-level packages of the development workspace: robot, simulation and visualization.
targets=(comb_robot comb_simulation comb_viz)

# ROS 1 dependencies still declared by packages that are not ported yet.
skip_keys=(openni_launch razor_imu_9dof rosserial_python ydlidar_ros amcl dwa_local_planner gmapping)

colcon_paths() { colcon list --base-paths "$src" --packages-up-to "${targets[@]}" --paths-only; }

mkdir -p "$work"
cd "$work"
cmd=${1:-build}
shift || true
case "$cmd" in
  import)
    # Clone only the repositories that are missing; existing checkouts are left untouched.
    missing=$(python3 - "$repo/comb_dev.repos" "$src" <<'PY'
import os, sys, yaml
repos = yaml.safe_load(open(sys.argv[1]))['repositories']
todo = {k: v for k, v in repos.items() if not os.path.exists(os.path.join(sys.argv[2], k))}
print(yaml.safe_dump({'repositories': todo}) if todo else '', end='')
PY
)
    if [[ -n "$missing" ]]; then vcs import "$src" <<< "$missing"; else echo "All repositories present."; fi
    ;;
  deps)
    rosdep update --rosdistro "$distro"
    sudo apt-get update
    mapfile -t paths < <(colcon_paths)
    rosdep install --from-paths "${paths[@]}" --ignore-src --rosdistro "$distro" -y \
      --skip-keys "${skip_keys[*]}"
    ;;
  build)
    colcon build --base-paths "$src" --symlink-install --packages-up-to "${@:-${targets[@]}}" \
      --cmake-args -DCMAKE_EXPORT_COMPILE_COMMANDS=ON
    # One compile_commands.json for IntelliSense and clang-tidy.
    python3 - "$work/build" <<'PY'
import glob, json, os, sys
entries = [e for f in sorted(glob.glob(os.path.join(sys.argv[1], '*', 'compile_commands.json')))
           for e in json.load(open(f))]
json.dump(entries, open(os.path.join(sys.argv[1], 'compile_commands.json'), 'w'), indent=1)
PY
    ;;
  test)
    colcon test --base-paths "$src" --packages-up-to "${targets[@]}" --return-code-on-test-failure
    colcon test-result --verbose
    ;;
  clean)
    rm -rf "$work/build" "$work/install" "$work/log"
    ;;
  bootstrap)
    bash "$repo/scripts/setup.sh" import
    bash "$repo/scripts/setup.sh" deps
    bash "$repo/scripts/setup.sh" build
    ;;
  clang-format)
    # Checks only packages that ship a .clang-format.
    mapfile -t files < <(colcon_paths | xargs -I{} find {} -regex '.*\.\(c\|cc\|cpp\|h\|hpp\)$')
    [[ ${#files[@]} -eq 0 ]] || clang-format --dry-run --Werror --style=file --fallback-style=none "${files[@]}"
    ;;
  cppcheck)
    mapfile -t dirs < <(colcon_paths | xargs -I{} find {} -maxdepth 1 -type d -name src)
    [[ ${#dirs[@]} -eq 0 ]] || cppcheck --enable=warning,style,performance,portability --inline-suppr \
      --std=c++20 --quiet "${dirs[@]}"
    ;;
  shellcheck)
    shellcheck "$repo"/scripts/*.sh
    ;;
  can)
    # Virtual CAN bus for the simulated IO board. Gone after a container or WSL restart.
    if ! ip link show vcan0 >/dev/null 2>&1 && ! sudo ip link add dev vcan0 type vcan; then
      echo "Could not create vcan0. Run 'sudo modprobe vcan' in WSL, then try again." >&2
      exit 1
    fi
    sudo ip link set vcan0 up
    ip -brief link show vcan0
    ;;
  run)
    # shellcheck source=/dev/null
    source "$work/install/setup.bash"
    exec "$@"
    ;;
  *)
    echo "Usage: $0 {bootstrap|import|deps|build [package...]|test|clean|clang-format|cppcheck|shellcheck|can|run <command...>}" >&2
    exit 2
    ;;
esac
