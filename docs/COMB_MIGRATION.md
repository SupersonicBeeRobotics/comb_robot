# Comb migration

> Final record of the December 2026 migration to the current repository layout. Kept for reference and no longer updated.

## Executive summary

Comb Rover V1 retains ROS 2 Kilted and the existing port. Eight default branches named kilted actually contain ROS 1 catkin packages. Their feature/ugrade-to-ros2 tips descend from the checked-out commits and contain the ROS 2 work. The eight package repositories start local main branches from those tips. The integration checkout comb_robot adds a ninth ament package that owns the original physical bringup, parameters, host rules and media. Its source was jimmbot_hardware at 6e2ca27. The transferred assets carry their original license in LICENSE.bringup. The original commits and remote-tracking branches provide the recovery points.

## Repository inventory, package names and disposition

The following mapping was established before editing. Each original ROS checkout had one same-named package on the selected feature tip. The hardware default branch instead packaged jimmbot_bringup. Paths remain separate until a later consolidation preserves history and passes integration tests.

| Original checkout | Local checkout / package | Disposition and reason |
|---|---|---|
| jimmbot_robot | comb_robot (workspace tooling and ROS bringup) | RENAME. Robot composition, physical bringup, environment and dependency lock. |
| jimmbot_controller | comb_controllers | MIGRATE. Existing controller YAML, wheel lists and joystick settings belong to this robot. No custom controller library here. |
| jimmbot_description | comb_description | MERGE later into robot repo. Xacro, inertias, mesh dimensions and sensor placement describe one chassis. |
| jimmbot_gazebo | comb_simulation | RENAME. Retain reusable SDF worlds. Existing spawn, bridge and launch settings bind to V1 and should move into the robot repo later. |
| jimmbot_hardware | sbrobotics_control | SIMPLIFY later. Existing CAN wrapper, standalone hardware node, joystick, sensor and audio sources share a checkout. Keep their history. Physical launch and parameters now belong to comb_robot. Legacy auxiliary C++ still needs review. |
| jimmbot_middleware | comb_legacy_bridge | ARCHIVE candidate. ESP32 firmware, board, rosserial library generator and transport remain available for legacy validation. |
| jimmbot_msgs | sbrobotics_interfaces | REPLACE later. Six custom CAN/extension messages remain dependencies of the old bridge and host hardware node. No services. |
| jimmbot_navigation | comb_navigation | MIGRATE. ROS 1 navigation parameters, maps and launch files in an ament wrapper. No reusable Nav2 component yet. |
| jimmbot_model | comb_cad (no package) | MERGE later. Native Fusion 360 and 3ds Max source assets; keep tagged history. |
| jimmbot_viz | comb_viz | MERGE later. Robot-specific RViz views and Python launch. |
| can_motor_controller | sbrobotics_firmware (CubeIDE project, no ROS package) | RENAME. Preserve the single-axis STM32 firmware as a reference for a future measured port. |
| .github | .github | KEEP. Organization profile and repository links. |
| supersonicbeerobotics.github.io | supersonicbeerobotics.github.io | KEEP. Public project site, graphics and links. |

SB Robotics means SupersonicBee Robotics. Shared code uses sbrobotics_ and each robot uses its own name prefix. Comb Rover V1 is the physical model designation. A differently named robot will supply its own description, controllers and navigation settings.

Shared destinations sbrobotics_navigation, sbrobotics_simulation and sbrobotics_deploy are deferred until reusable implementation exists. The simulator is currently robot-specific. The SB Robotics control library retains legacy wheel assumptions.

## Existing architecture and functionality

The original defaults used catkin, XML roslaunch, Gazebo Classic, RViz, move_base and rosserial. The feature tips used for main replace the packaging with ament, generate the six message types with rosidl, and port portions of launch, host C++ and simulation. Packaging alone does not establish runtime compatibility.

```mermaid
flowchart LR
  Joy[Joy and extended_joy] --> Host[Standalone hardware_interface node]
  Host -->|custom command frame| Serial[ROS 1 rosserial host]
  Serial --> ESP[ESP32 UART or Wi-Fi and TWAI]
  ESP -->|proprietary CAN| MCU[One STM32 per wheel]
  MCU -->|PWM, direction, stop, brake| Motor[BLDC driver]
  Motor -->|speed pulses| MCU
  MCU -->|wheel feedback| ESP
  ESP -. legacy feedback bridge .-> Host
  URDF[V1 Xacro] --> GZ[Gazebo Ionic]
  GZ --> GZcontrol[gz_ros2_control]
  GZcontrol --> Diff[diff_drive_controller]
  GZcontrol --> JS[joint_state_broadcaster]
  GZ --> Bridge[ros_gz_bridge sensors and joint states]
  JS --> RSP[robot_state_publisher and RViz2]
  Bridge --> RSP
```

The dotted path needs a compatible ROS 1 host or an explicit bridge. Renaming a message changes its ROS type identity. Deployed endpoints using historical message names require coordinated migration.

| Component | Source evidence and current limits |
|---|---|
| Simulation control | V1 gz_control.yaml configures two joints per side, 0.08255 m radius and 0.54 m separation with a 1.20 separation multiplier. The GazeboSimSystem plugin supplies wheel velocity commands and position/velocity states. The YAML sets enable_odom_tf false. Gazebo also bridges joint states while the joint-state broadcaster can publish the same topic. |
| Physical control | sbrobotics_control/src/hardware_interface.cpp runs read/write on a wall timer and sleeps between CAN publishes. Wheel command slots lack a registered controller-manager hardware interface. Physical parity with simulation is pending. Wrapper commands in include/sbrobotics_control/can_msg_wrapper.hpp contain lambdas capturing the constructing object and default copy/move operations. Review lifetime when commands are copied into vectors before hardware use. |
| Sensors and operator I/O | extended_joy publishes extension data; kinect_aux uses libusb for tilt, LED and accelerometer. YDLIDAR is optional at configure time. GPS/IMU source stubs, legacy sensor dependencies, and ROS 1 audio sources without a built audiofx_loader prevent complete physical bringup. |
| Legacy protocol | CanFrame, CanFrameStamped, CanFrameArray, CanFrameArrayStamped, ExtnData and ExtnDataStamped are the entire custom interface package. ESP-IDF code configures TWAI at 500 kbit/s on GPIO21/22, controls lights on GPIO32/33 and uses rosserial headers; host topics carry wheel commands/feedback and light commands. Ament installs the generator and library sources, without generating ESP32 firmware. |
| Embedded motor control | CubeIDE/CubeMX STM32F103C8 project includes HAL, startup, linker script, board design, wheel selection by GPIO, proprietary frame packing, TIM1 PWM and EXTI pulse counting. Constants assume 90 pulses/revolution, 0.085 m radius and 150 ms timeout. These are legacy inputs requiring measurement. |
| Model and simulation | Meshes, chassis and wheel joints, inertias, camera tilt, GPS, IMU and lidar placement live in the description. The simulator supplies empty/simple-world launch, SDF, server and sensor bridge configuration. CAD source includes a SAT assembly and Fusion archive. |
| Navigation and visualization | Historical maps, AMCL, DWA/move_base, gmapping, RTAB-Map and map saver remain as ROS 1 assets. ROS 2 visualization includes model, running robot and Gazebo launch; historical RViz views also remain. |
| Developer tooling, CI and tests | Robot repo owns the only devcontainer. No tracked GitHub Actions workflows were found in these checkouts. The feature tip had two unregistered hardware test sources containing unconditional false assertions. One imports ROS 1. The existing ROS 2 port had no effective automated regression suite. Profile and website have no ROS build targets. |

## Target architecture and responsibility boundaries (proposed)

```mermaid
flowchart LR
  Cmd[Teleop or future Nav2] -->|TwistStamped| Drive[diff_drive_controller]
  Drive -->|four wheel velocities| CM[ros2_control interfaces]
  CM <--> Sim[gz_ros2_control]
  CM <--> CAN[ros2_canopen integration]
  CAN <--> SK[Linux SocketCAN and Kvaser Leaf Light v2]
  SK <--> STM[Central STM32 CANopenNode]
  STM <--> Drives[Four drives and pulse inputs]
  CM -->|measured wheel states| Drive
  CM --> JS[joint_state_broadcaster]
  JS --> RSP[robot_state_publisher]
  Drive --> Odom[Odometry and odom to base_link]
  V1[comb_robot geometry, joint names and tuning] --> CM
  V1 --> Drive
```

| Shared owner | V1 owner | Acceptance criterion before retiring legacy path |
|---|---|---|
| sbrobotics_control or standard ros2_canopen driver | Four joint names, signs, geometry, bus and drive mapping | Same ROS velocity/state interfaces under simulation and physical hardware. Prefer an existing driver if it maps the axes correctly. |
| sbrobotics_firmware motor and feedback logic | Board pinout, pulse calibration, driver wiring and limits | Measure each wheel independently; loss of command and bus fault leave outputs in a verified stopped state. |
| Future sbrobotics_simulation common worlds and tools | V1 model, sensors, physics and spawn configuration | One joint-state source and one odometry/TF owner. |
| Future shared navigation utilities | Maps, footprints, sensor and Nav2 parameters | Add shared code only after a second concrete use exists. |
| Future sbrobotics_deploy runtime image and update procedure | Per-robot Compose settings and persistent configuration | Demonstrate update and rollback on the robot host. |

The Kilted differential drive controller accepts stamped body velocity commands and computes odometry from wheel position or velocity. Use velocity feedback when its sign is reliable; calibrate effective wheel separation for skid steering. Give either the controller or a future state estimator authority for the odometry transform. [Kilted controller interfaces](https://control.ros.org/kilted/doc/ros2_controllers/diff_drive_controller/doc/userdoc.html)

## CAN and embedded migration proposal

1. Inventory the actual Blue Pill MCU, transceiver, pin and timer availability, regulator, driver revision and electrical interface. Allocate four independent PWM outputs and four pulse inputs plus direction, enable/brake, CAN and debug pins. Check interrupt load, timer conflicts, voltage levels, termination, bus wiring and available flash/RAM before selecting a single-board design. Confirm Linux enumerates the Kvaser as a CAN network interface and verify actual bitrate and error counters. [Linux SocketCAN](https://www.kernel.org/doc/html/latest/networking/can.html)
2. Count pulses against measured wheel turns across speed, load, coast and reversal. For P pulses/revolution, relative wheel angle magnitude is 2π times cumulative pulses divided by P. Window velocity magnitude is 2π times pulse delta divided by P and elapsed seconds. A single pulse train cannot identify reverse rotation, external motion or slip. The existing sign follows the command. Mark direction uncertain during reversals/coast or add directional sensing if required.
3. Timestamp edges and compare reciprocal-period and count-window estimators at low speed. Select update period from measured minimum speed, latency and jitter. Define stale pulse timeout, zero-speed behavior and overflow-safe snapshots. Existing wheel_controller.cpp divides by elapsed ticks without a zero guard and reads an interrupt-updated wide counter. Validate signs, units and rollover against a reference. Publish relative wheel states only.
4. Prototype CiA 301 NMT, heartbeat, PDOs, SDO commissioning and error reporting with CANopenNode. Define EDS/DCF, per-axis units/scaling, target and actual velocity, status/control words, mode selection and fault/reset behavior for the required CiA 402 velocity subset. Check whether the chosen ros2_canopen version exposes four axes on a single node; compare independent logical nodes only if necessary. Record object indices, PDO sizes, bus load and cycle jitter in the tested device contract. Full CiA 402 conformance is unverified. [CANopenNode object dictionary and communication services](https://github.com/CANopenNode/CANopenNode)
5. Verify stale-command stop independently of host heartbeat, bus-off, process loss, MCU reset, e-stop assertion and manual restart policy. Measure stopping time under load and verify the driver's brake, coast and power-removal behavior. An independent hardware emergency stop requires an electrical design and bench validation. Retire the ESP32 motor bridge only once the direct path passes the same command, feedback and failure tests; account separately for its light outputs.

## Development environment and bootstrap

The new container mounts sibling checkouts as /workspaces/src, runs as a development user, and writes build products under /workspaces. The old bootstrap used nested hidden clones, startup symlinks, recursive ownership changes and mandatory host credential, graphics and memory-device mounts. The replacement targets the nine known packages explicitly, so firmware and unrelated repositories do not enter colcon discovery. Open comb_robot in Dev Containers. Run scripts/setup.sh deps, build and test as described in the robot README.

Kilted matches the existing image and the feature-port APIs. Gazebo's corresponding release is Ionic. Kilted has reached end of life; evaluate a supported distribution after the baseline, with a separate compatibility and hardware test plan. [Gazebo release pairing](https://gazebosim.org/docs/ionic/ros_installation/) · [Kilted support status](https://control.ros.org/kilted/doc/ros2_controllers/diff_drive_controller/doc/userdoc.html)

## GitHub publication

The eleven robotics repositories were renamed in place under SupersonicBeeRobotics. The ten dependency commits were pushed first, followed by comb_robot at 0919b34 and the organization profile and website link updates. All thirteen repositories use main as their default branch. GitHub repository IDs were checked across the renames. Original branch and tag tips were verified, including CAD tag 1.0. Local origins now use the published HTTPS URLs.

Start at [comb_robot](https://github.com/SupersonicBeeRobotics/comb_robot). For a future update, publish reviewed dependency commits first, then update their exact SHAs in comb.repos and verify a fresh import before publishing the integration change.

## Prioritized backlog and decisions

| Phase | Deliverable and gate |
|---|---|
| 3 | Address legacy C++ command lifetime, replace the disconnected physical node with a validated standard interface, then retire redundant custom protocol and ROS 1 assets. Review wheel constants and remove robot tuning from shared control. Audit sensor and audio replacements before removal. |
| 4 | Run headless and GUI simulation; test straight, turning and timeout commands, actual joint states, sensor frames, odometry direction, TF uniqueness and restart. Compare simulated joints to the physical interface contract. |
| 5 | Bench inventory, four-axis resource budget, pulse calibration, fault matrix and direct CAN interoperability as above. Decide if single-channel direction is adequate and whether the selected CANopen master supports the multi-axis mapping. |
| 6 | Build minimal ROS runtime images with versioned GHCR tags and digests. Compose selects per-robot config and host networking when DDS/SocketCAN require it. Configure CAN on the host, grant only required runtime access, mount persistent calibration/config and retain previous image/config pair for rollback. Validate health and rollback on hardware. |
| 7 | Integrate measured sensor transforms, localization and Nav2 using robot-specific tuning; validate mapping, localization drift, stopping and recovery before enabling autonomous motion. |

## Git inventory and baseline refs

All thirteen starting worktrees were clean. All origin URLs were SSH URLs under SupersonicBeeRobotics with the original checkout name. The table reports locally observed refs. Hosted releases were outside this local inspection. No checkout contains CI workflows.

| Original origin repository | Checked-out tip | Other observed remote branches and tags |
|---|---|---|
| jimmbot_robot | f166f8364 | enhancement/add-missing-packages 55306ce, kilted f166f83 |
| jimmbot_controller | aa336e840 | feature/ugrade-to-ros2 863cf9f, kilted aa336e8 |
| jimmbot_description | f8ec7159c | feature/ugrade-to-ros2 3a45199, kilted f8ec715 |
| jimmbot_gazebo | ea8a29680 | feature/ugrade-to-ros2 b7138ca, kilted ea8a296, noetic-devel ea8a296 |
| jimmbot_hardware | 78b5cdf2a | feature/ugrade-to-ros2 6e2ca27, kilted 78b5cdf, noetic-devel 78b5cdf |
| jimmbot_middleware | c783904ba | feature/ugrade-to-ros2 b605868, kilted c783904, noetic-devel c783904 |
| jimmbot_msgs | 9c12ed4dd | feature/ugrade-to-ros2 b0f4547, kilted 9c12ed4 |
| jimmbot_navigation | 6aa69c362 | feature/ugrade-to-ros2 275260e, kilted 6aa69c3 |
| jimmbot_model | 8e7fe3b9c | master 8e7fe3b, 1.0 640c8df |
| jimmbot_viz | 0f87d7315 | feature/ugrade-to-ros2 98011c2, kilted 0f87d73 |
| can_motor_controller | 6c9a8dad1 | master 6c9a8da |
| .github | 19367ab | main |
| supersonicbeerobotics.github.io | 131c7a7 | main |

The robot enhancement branch adds development tools, a shortened branch-based manifest and GPU support. It was reviewed but not integrated wholesale. The three noetic-devel tips equal their corresponding original kilted tips. The feature branches retain their historical spelling. No commits were rebased or tags moved.

## Dependency graph by package

The table lists package.xml edges after local rebranding. An arrow from a package to a dependency means that the former consumes the latter. All nine packages use ament_cmake. Legacy runtime edges describe historical requirements and may be unavailable on Kilted.

| Package | Direct declared dependencies (excluding ament_cmake) |
|---|---|
| comb_robot | ament_cmake_pytest, ament_index_python, python3-yaml, xacro, audio_play, comb_controllers, comb_description, controller_manager, diff_drive_controller, joint_state_broadcaster, launch, launch_ros, openni_launch, razor_imu_9dof, robot_state_publisher, rosserial_python, sbrobotics_control, sound_play, tf2_ros, ydlidar_ros |
| sbrobotics_control | ament_cmake_gtest, libusb-1.0, pkg-config, rclcpp, sbrobotics_interfaces, sensor_msgs, std_msgs |
| sbrobotics_interfaces | rosidl_default_generators, rosidl_default_runtime, std_msgs |
| comb_legacy_bridge | sbrobotics_interfaces, python3 |
| comb_controllers | comb_description, controller_manager, diff_drive_controller, gz_ros2_control, joint_state_broadcaster, joy, launch, launch_ros, robot_state_publisher, teleop_twist_joy, teleop_twist_keyboard |
| comb_description | launch, launch_ros, robot_state_publisher, urdf, xacro |
| comb_navigation | amcl, dwa_local_planner, gmapping, launch, launch_ros |
| comb_viz | comb_description, comb_simulation, joint_state_publisher, launch, launch_ros, rviz2, rviz_imu_plugin |
| comb_simulation | comb_controllers, comb_description, gz_ros2_control, launch, launch_ros, ros_gz_bridge, ros_gz_sim |

Additional source-level edges: legacy navigation → map_server, move_base, nodelet, rtabmap_ros, RViz and V1 visualization files; legacy web visualization → rosbridge/web tooling; optional lidar executable → ydlidar_sdk; ESP32 → ESP-IDF TWAI, ROS 1 generated headers and rosserial_client; STM32 → STM32F1 HAL/CMSIS, CubeIDE and its linker/startup files. Robot tooling → vcstool, rosdep, colcon and all nine packages. CAD is an offline source of geometry. No ROS package links against the embedded projects. There are no Git submodule edges.

comb.repos pins the ten published dependency commits. The initial local-only migration was committed and published after approval. The base image is digest-pinned; apt packages and the rosdep database use distro repositories and can drift. Preserve the built image digest and package inventory when promoting a release.

## Build and test results

| Check | Observed result |
|---|---|
| Original baseline | Configuring the original controller checkout at aa336e8 with CMake in Kilted failed at find_package(catkin). This reproduces the mismatch between the default branch content and the original devcontainer. |
| Final devcontainer Dockerfile | Built locally as sbr-comb-dev:migration from the pinned Kilted base. The linux/amd64 image manifest was sha256:7abc6f5a35b655960e1a2eb91d3baa28a47d2fac642dd1a02d9c92ae1d3c7481. Used its dev user for builds. VS Code's interactive attach and desktop forwarding were outside the checks. |
| Dependency installation | Ran scripts/setup.sh deps against the nine package manifests in a disposable container. rosdep refreshed the Kilted cache and reported all required build, build-tool and test dependencies installed. |
| Clean colcon build | All nine packages compiled or installed in 19.6 seconds with networking disabled and read-only source mounts. sbrobotics_control emitted inherited member-order, signed comparison and unused parameter warnings. The optional YDLIDAR SDK target was absent. |
| Registered tests | scripts/setup.sh test passed. colcon test-result reported 4 test records, 0 errors, 0 failures and 0 skipped. Two authored test cases cover the SB Robotics CAN light-frame layout and installed Xacro/mesh/controller consistency across four wheel joints. The ROS 1 hardware-interface placeholder remains unregistered. |
| Installed interfaces | Enumerated hardware_interface, extended_joy and kinect_aux from sbrobotics_control. Loaded the generated CanFrameStamped interface and the installed simulation launch arguments. Dynamic Gazebo motion and TF behavior remain Phase 4 work. |
| Dependency pins | A clean container cloned the public comb_robot default branch, ran vcs import against comb.repos, verified all ten checked-out SHAs, built all nine packages in 21.6 seconds and completed four test records with zero failures. |
| Source and Git checks | Parsed 23 XML, launch, SDF and Xacro files, 22 Python files and 21 YAML/manifest files. Verified nine matching CMake/package names. Verified original ancestry, recorded remote refs and tag, unchanged root licenses, and byte identity of the renamed CAD and board files. All thirteen checkouts are on local main with empty staging areas. |
| Embedded and physical runtime | STM32CubeIDE and ESP-IDF were unavailable. The ament build installs ESP bridge assets only. Firmware binaries, Kvaser enumeration, motor operation, driver feedback, safety behavior and complete physical launch were not validated. No robot devices were attached to the test containers. |

The current launch configuration for the physical robot still requires legacy ROS packages and an audio executable missing from the build. The ROS build and installed-resource tests establish a developer baseline. They do not establish readiness to drive the robot.

The migration preserves the existing Git histories. Firmware, CAN integration, dynamic simulation, deployment and navigation modernization remain separate work.
