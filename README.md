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

How the parts work together is drawn in [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md). Sensors that still need a driver are listed in [docs/SENSORS_TODO.md](docs/SENSORS_TODO.md).

## Repositories

- **comb.repos**: Repositories for the robot computer
- **comb_dev.repos**: Same plus `comb_simulation`, `sbrobotics_simulation` and `sbrobotics_io_board`, used by the dev container

## Drive and navigate in simulation

Start each task with **Terminal > Run Task**. Every task opens its own terminal, Ctrl+C in it stops the task.

### Drive yourself

1. **Launch: Simulation (room world)**
2. **Teleop: Joystick (simulation)** or **Teleop: Keyboard (simulation)**

The joystick drives at 2 m/s, at 0.5 m/s while button 4 is held and at 4 m/s while button 5 is held. See [comb_controllers](comb_controllers/README.md).

### Drive over CAN

1. **CAN: Create vcan0**, once after every container start
2. **Launch: Simulation over CAN (room world)**

The commands then take the same way as on the robot: through CAN and the simulated IO board. Teleop and navigation work as before. The horn and the lights appear as text in the simulation terminal. To see the messages, run `candump vcan0`.

### Drive to a goal

1. **Launch: Simulation (room world)**
2. **Launch: Navigation with a new map (simulation)**
3. **Launch: RViz navigation view (simulation)**
4. In RViz, click **2D Goal Pose**, then click the target on the map and drag in the direction Comb should face

A new goal replaces the old one. To cancel the current goal:

```bash
ros2 service call /navigate_to_pose/_action/cancel_goal action_msgs/srv/CancelGoal
```

### Avoid obstacles

This is always active during navigation. Comb plans around everything that the lidar or the Kinects see, and slows down or stops when something gets too close.

To try it, set a goal and place a box from the Gazebo toolbar on the path. The path in RViz moves around it.

> Note: With the joystick or keyboard nothing stops Comb in front of an obstacle.

### Record a new map

1. **Launch: Simulation (room world)**
2. **Launch: Record a map while driving yourself (simulation)**
3. **Launch: RViz navigation view (simulation)**, to watch the map grow
4. **Teleop: Joystick (simulation)**, hold button 4 and drive slowly through the whole area
5. **Map: Save**, while the recording still runs. The map is saved in `comb_navigation/maps`

**Launch: Navigation with a new map** records a map too, so you can also explore with goals and save it with **Map: Save**.

### Use a saved map

1. **Launch: Simulation (room world)**
2. **Launch: Navigation with a saved map (simulation)** and enter the map name
3. **Launch: RViz navigation view (simulation)**

Comb assumes that it starts where the recording started. If the lidar points do not match the walls, click **2D Pose Estimate** and show the real position and direction.

> Note: Stop recording before you use a saved map. Only one of them can run at a time.

## VS Code tasks

Below is a list of tasks configured for this project:

- **Workspace: Bootstrap**: Clones missing repositories, installs dependencies and builds
- **Workspace: Build**: Builds the workspace (Ctrl+Shift+B)
- **Workspace: Build package**: Builds one selected package and its dependencies
- **Workspace: Test**: Runs the tests
- **Workspace: Clean build**: Removes build, install and log
- **Static Analysis**: Runs clang-format, cppcheck and shellcheck
- **Launch: Simulation**: Starts Gazebo with the robot (simple, room or empty world)
- **CAN: Create vcan0**: Creates the virtual CAN bus
- **Launch: Simulation over CAN**: Same as the room world, through the simulated IO board
- **Launch: Robot hardware**: Starts the robot software. The motors do not move until the IO board has its new firmware
- **Launch: Navigation**: Drives to goals in the simulation, with a new or a saved map
- **Launch: Record a map while driving yourself**: Builds a map without navigation
- **Map: Save**: Saves the current map
- **Launch: RViz**: Opens the model, robot or navigation view
- **Teleop**: Keyboard or joystick control, for the simulation or the robot

## Robot computer

> Note: The automatic setup of the robot PC is planned in [docs/ROBOT_PC_TODO.md](docs/ROBOT_PC_TODO.md).

```bash
vcs import --input comb_robot/comb.repos src
colcon build --base-paths src --packages-up-to comb_robot
```
