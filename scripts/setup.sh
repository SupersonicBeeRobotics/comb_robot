#!/usr/bin/env bash
# Build the ROS packages in this checkout's sibling workspace.
set -eo pipefail
source /opt/ros/kilted/setup.bash
robot=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)
source_dir=$(dirname "$robot")
work_dir=${COMB_BUILD_ROOT:-/workspaces}
packages=(comb_robot sbrobotics_interfaces sbrobotics_control comb_legacy_bridge comb_controllers
          comb_description comb_simulation comb_navigation comb_viz)
paths=()
for package in "${packages[@]}"; do
  path="$source_dir/$package"
  if [[ ! -f "$path/package.xml" ]]; then
    echo "Missing $path/package.xml. Import comb.repos into $source_dir first." >&2
    exit 1
  fi
  paths+=("$path")
done
mkdir -p "$work_dir"
cd "$work_dir"
case "${1:-build}" in
  deps)
    rosdep update --include-eol-distros --rosdistro kilted
    rosdep install --from-paths "${paths[@]}" --ignore-src --rosdistro kilted \
      --dependency-types build --dependency-types buildtool --dependency-types test -y
    ;;
  build) colcon build --paths "${paths[@]}" --parallel-workers 2 ;;
  test)
    colcon test --paths "${paths[@]}" --return-code-on-test-failure
    colcon test-result --verbose
    ;;
  *) echo "Usage: $0 {deps|build|test}" >&2; exit 2 ;;
esac
