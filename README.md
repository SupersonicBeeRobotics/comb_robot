# Comb Robot

Robot packages and development workspace for the Comb Rover on ROS 2 Lyrical.

## Quick start

Use VS Code with the Dev Containers extension installed.

```bash
mkdir comb_ws && cd comb_ws
git clone git@github.com:SupersonicBeeRobotics/comb_robot.git
code comb_robot
```

Then reopen the folder in the container. On the first start it clones the other repositories next to `comb_robot`, installs the dependencies and builds everything.

> Note: The full workspace is available under `~/comb_ws` in the container. Sources stay on the host next to `comb_robot`, and build data is persisted on the host in `~/.cache/sbrobotics/comb_ws` across container rebuilds.

## Dev container

The container runs as your host user and mounts `~/.ssh`, `~/.claude`, `~/.codex`, `~/.copilot` and `~/.vscode-server` from the host. It has access to `/dev` for the IO board, joystick and cameras, and uses WSLg for Gazebo and RViz windows.

## Packages

- **comb_robot**: Metapackage, everything the robot computer needs
- **comb_bringup**: Launch file, parameters and udev rules for the real robot
- **comb_controllers**: Controller configuration and teleop
- **comb_navigation**: Maps, localization and navigation
- **comb_viz**: RViz configurations (not installed on the robot)

Sensors that still need a driver are listed in [docs/SENSORS_TODO.md](docs/SENSORS_TODO.md).

## Repositories

- **comb.repos**: Repositories for the robot computer
- **comb_dev.repos**: Same plus `comb_simulation` and `sbrobotics_simulation`, used by the dev container

## VS Code tasks

Below is a list of tasks configured for this project:

- **Workspace: Bootstrap**: Clones missing repositories, installs dependencies and builds
- **Workspace: Build**: Builds the workspace (Ctrl+Shift+B)
- **Workspace: Build package**: Builds one selected package and its dependencies
- **Workspace: Test**: Runs the tests
- **Workspace: Clean build**: Removes build, install and log
- **Static Analysis**: Runs clang-format, cppcheck and shellcheck
- **Launch: Simulation**: Starts Gazebo with the robot (simple, room or empty world)
- **Launch: Robot hardware**: Starts the robot software. The motors do not move until the CAN driver exists
- **Launch: Navigation**: Drives to goals in the simulation while building a map
- **Launch: RViz**: Opens the model, robot or navigation view
- **Teleop**: Keyboard or joystick control, for the simulation or the robot

## Robot computer

> Note: The automatic setup of the robot PC is planned in [docs/ROBOT_PC_TODO.md](docs/ROBOT_PC_TODO.md).

```bash
vcs import --input comb_robot/comb.repos src
colcon build --base-paths src --packages-up-to comb_robot
```
