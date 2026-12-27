# comb_navigation

Maps, localization and navigation of the Comb Rover. Start the robot or the simulation first.

## Launch files

- **navigation.launch.py**: Drives to a goal with Nav2
  - `localization:=amcl`: On a saved map, set with `map:=/path/to/map.yaml` (default)
  - `localization:=slam`: Builds a new map from the lidar
  - `localization:=rtabmap`: Builds a new map from the lidar and both Kinects
- **amcl.launch.py**, **slam.launch.py**, **rtabmap.launch.py**: The same localization without navigation
- **gps.launch.py**: Outdoor position from GPS, wheels and IMU. Do not combine it with the ones above

## Try it in simulation

```bash
ros2 launch comb_simulation sim.launch.py world:=room
ros2 launch comb_navigation navigation.launch.py use_sim_time:=true localization:=slam
ros2 launch comb_viz view_navigation.launch.py use_sim_time:=true
```

Set a goal in RViz with **2D Goal Pose**. Save the finished map with:

```bash
ros2 run nav2_map_server map_saver_cli -f my_map
```

> Note: Do not drive with the joystick or keyboard while Comb drives to a goal. Both control the wheels directly.

> Note: `maps/map.yaml` is the map of the original Comb Rover. It does not match the simulated worlds.
