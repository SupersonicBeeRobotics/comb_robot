# comb_viz

RViz views of the Comb Rover. Not installed on the robot.

## Launch files

- **view_model.launch.py**: The model alone, without robot or simulation
- **view_robot.launch.py**: A running robot
- **view_navigation.launch.py**: Map, costmaps and goals. `view:=rtabmap` shows the RTAB-Map cloud
- **view_robot.launch.py use_sim_time:=true fixed_frame:=odom**: A running simulation
