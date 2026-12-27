# Sensors TODO

Settings of the original Comb Rover, kept for the drivers that are still missing.

| Sensor | Status | Known settings |
|---|---|---|
| Lidar, YDLIDAR G4 | `ros2 launch comb_bringup sensors.launch.py`. Needs the YDLIDAR SDK, not tested on the robot yet | `/dev/ydlidar`, 230400 baud |
| Two Kinects, camera | No driver package in ROS 2 Lyrical | Front `B00367726232107B`, back `A00365927030043A` |
| Razor 9DOF IMU | Planned in `sbrobotics_imu`. `razor_imu_9dof` is not in ROS 2 Lyrical | `/dev/imu` |
| Two Linx GPS modules | Planned in `sbrobotics_gps`. Try the packaged `nmea_navsat_driver` first | Topics `/gps/fix_front`, `/gps/fix_back` |

## Check on the robot

- [ ] Lidar position. ROS 1 used 0.2245 m in front of the center, the robot model has it in the center
- [ ] Kinect camera position. ROS 1 shifted the depth image by -0.18 m forward and 0.1 m up from the Kinect frame
- [ ] IMU heading when facing east, for `yaw_offset` in `comb_navigation/launch/gps.launch.py`
- [ ] Topic names must match the simulation: `/laserscan`, `/imu`, `/kinect_front/...`, `/kinect_back/...`
- [ ] Start the robot with `ekf:=true` once the IMU works
