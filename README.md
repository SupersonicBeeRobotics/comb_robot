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

> Note: Sources stay on the host in `comb_ws/`. Build data lives in the container under `/workspaces` and is rebuilt after a container rebuild.

## Packages

- **comb_robot**: Metapackage, everything the robot computer needs
- **comb_bringup**: Launch files, parameters and udev rules for the real robot
- **comb_controllers**: Controller configuration and teleop
- **comb_navigation**: Navigation configuration and maps
- **comb_viz**: RViz configurations (not installed on the robot)

## Repositories

- **comb.repos**: Repositories for the robot computer
- **comb_dev.repos**: Same plus `comb_simulation`, used by the dev container

## VS Code tasks

Below is a list of tasks configured for this project:

- **Bootstrap workspace**: Clones missing repositories, installs dependencies and builds
- **Build**: Builds the workspace (Ctrl+Shift+B)
- **Build package**: Builds one selected package and its dependencies
- **Test**: Runs the tests
- **Clean build**: Removes build, install and log
- **Launch: simulation**: Starts Gazebo with the robot (simple or empty world)
- **Launch: robot hardware**: Starts the real robot
- **Launch: RViz**: Opens the model or robot view
- **Teleop**: Keyboard or joystick control

## Robot computer

```bash
vcs import --input comb_robot/comb.repos src
colcon build --base-paths src --packages-up-to comb_robot
```
