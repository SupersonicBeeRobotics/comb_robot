# Comb Rover V1

Robot bringup package and integration workspace for SupersonicBee Robotics. The V1 description, controller settings, navigation assets and RViz views live in sibling repositories during the initial migration.

Shared packages use the sbrobotics_ prefix. The comb_ packages describe and configure this robot. Future robots use their own name prefix and consume the same SB Robotics packages.

## Start from comb_robot

```bash
mkdir -p comb_ws/src
cd comb_ws/src
git clone https://github.com/SupersonicBeeRobotics/comb_robot.git
cd comb_robot
```

Open `comb_robot` in VS Code and select **Dev Containers: Reopen in Container**. From the terminal in `comb_robot`, import the pinned dependencies into its parent directory once per fresh workspace:

```bash
vcs import .. < comb.repos
```

For a workspace that already contains the pinned siblings, proceed directly to the build:

```bash
bash scripts/setup.sh deps
bash scripts/setup.sh build
bash scripts/setup.sh test
source /workspaces/install/setup.bash
ros2 pkg executables sbrobotics_control
```

The image includes the ROS 2 Kilted compiler and build tools, standard controllers, Gazebo integration and RViz2. The deps step resolves build, build-tool and test dependencies. Legacy ROS 1 runtime dependencies remain documented in the corresponding package manifests. The default development container supports headless builds. Host CAN configuration, physical device access and desktop display forwarding are separate from the build.

For a native Kilted installation set COMB_BUILD_ROOT to a writable build workspace outside the source tree. The script discovers sibling packages relative to itself. Install the runtime tools listed in the Dockerfile before running the installed-description check.

For a release build, check out the selected integration tag or commit before importing `comb.repos`. The manifest pins the eight other ROS packages and the firmware and CAD repositories. The firmware uses its own embedded toolchain.
