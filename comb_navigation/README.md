# comb_navigation

Maps, localization and navigation of the Comb Rover. Start the robot or the simulation first.

## Launch files

- **navigation.launch.py**: Drives to a goal with Nav2
  - `localization:=amcl`: On a saved map, set with `map:=/path/to/map.yaml` (default)
  - `localization:=slam`: Builds a new map from the lidar
  - `localization:=rtabmap`: Builds a new map from the lidar and both Kinects
- **amcl.launch.py**, **slam.launch.py**, **rtabmap.launch.py**: The same localization without navigation
- **gps.launch.py**: Outdoor position from GPS, wheels and IMU. Do not combine it with the ones above

How to set goals, record maps and use them is described in the [main README](../README.md#drive-and-navigate-in-simulation).

Save the map of a running recording:

```bash
ros2 run nav2_map_server map_saver_cli -f my_map
```

> Note: Do not drive with the joystick or keyboard while Comb drives to a goal. Both control the wheels directly. A joystick with a released stick does not disturb.

> Note: `maps/map.yaml` is the map of the original Comb Rover. It does not match the simulated worlds.
