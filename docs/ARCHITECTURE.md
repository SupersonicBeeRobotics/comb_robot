# Architecture

How the parts of Comb work together, on the robot and in simulation.

## Overview

```mermaid
flowchart TB
  subgraph input["Commands"]
    joy["Joystick<br/>comb_controllers, sbrobotics_joy"]
    nav["Navigation: map, planner, obstacle avoidance<br/>comb_navigation"]
  end

  subgraph pc["Robot computer, ROS 2"]
    drive["Drive controller: robot speed to wheel speeds, odometry<br/>comb_controllers"]
    plugin["IoBoardSystem: ros2_control plugin<br/>sbrobotics_control"]
    model["Robot model, TF<br/>comb_description"]
  end

  subgraph board["IO board, sbrobotics_io_board"]
    canopen["CANopen messages<br/>canopen"]
    logic["Speed control, safety, horn, lights<br/>board_logic"]
  end

  sensors["Lidar, Kinects, IMU, GPS<br/>sbrobotics_drivers or Gazebo"]
  motors["Four motors, horn, lights"]

  joy -->|cmd_vel| drive
  nav -->|cmd_vel| drive
  joy -->|horn, lights| plugin
  drive <-->|wheel speeds in rad/s| plugin
  plugin <-->|CAN| canopen
  canopen <--> logic
  logic <-->|PWM, speed pulses| motors
  sensors -->|laserscan, depth images| nav
  drive -->|odom| nav
  model -->|TF| nav
```

## Three ways to run

Everything above the ros2_control plugin is the same in all three.

```mermaid
flowchart LR
  c["Drive controller"]
  c --> g["GazeboSimSystem"] --> gw["Gazebo wheels"]
  c --> v["IoBoardSystem"] --> vb["vcan0"] --> sb["Simulated IO board"] --> gw
  c --> r["IoBoardSystem"] --> rb["can0"] --> bp["Blue Pill"] --> rw["Real wheels"]
```

| Way | Start | State |
|---|---|---|
| Simulation | `sim.launch.py` | Works |
| Simulation over CAN | `sim.launch.py can_interface:=vcan0` | Works |
| Robot | `bringup.launch.py hardware_plugin:=sbrobotics_control/IoBoardSystem` | Needs the Blue Pill firmware |

The simulated board and the Blue Pill share `board_logic` and `canopen`. Only the CAN driver, the pins and the timers differ.

## Who decides what

| Part | Knows | Does not know |
|---|---|---|
| Navigation | Map, obstacles, goal | Wheels |
| Drive controller | Wheel radius, track width, speed limits | CAN |
| IoBoardSystem | CAN messages, when motors may be enabled | Wheel radius |
| IO board | Wheel speed in rad/s, pulses, timeouts | Robot size, ROS |

## When something fails

| Failure | What happens |
|---|---|
| No new `cmd_vel` for 1 s | The drive controller stops the robot |
| Robot computer or CAN stops | The board stops all motors after 150 ms |
| IO board stops answering | ROS reports it after 200 ms, wheel speeds read zero |
| A wheel is blocked for 2 s | The board stops all motors |

Afterwards the robot never starts by itself: the commanded speed must be zero once before the motors are enabled again.

> Note: This does not replace a hardware emergency stop.

## Repositories

```mermaid
flowchart TB
  comb_robot --> comb_description
  comb_robot --> sbrobotics_control
  comb_robot --> sbrobotics_drivers
  comb_simulation --> comb_robot
  comb_simulation --> sbrobotics_simulation
  comb_simulation --> sbrobotics_io_board
  sbrobotics_control -.->|CAN| sbrobotics_io_board
```

Repositories named `comb_` belong to this robot, those named `sbrobotics_` can be used by other robots.

## Frames

`map` → `odom` → `base_link` → `chassis` → wheels, lidar, Kinects, IMU and GPS.

- `map` → `odom` comes from localization.
- `odom` → `base_link` comes from the drive controller, or from the EKF with `ekf:=true`.
- `base_link` is the centre of the chassis, about 17 cm above the ground.
