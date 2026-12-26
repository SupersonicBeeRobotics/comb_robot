comb_viz
===========

RViz configurations for Comb Rover V1. Available launch files:

- comb_view_model.launch.py : Standalone model visualization in RViz2.
- comb_view_robot.launch.py : RViz2 visualization for a running robot or simulation.
- comb_view_gz.launch.py : Start Gazebo Sim and RViz2 together.

Instructions:

Model visualization can be launched standalone. It starts robot_state_publisher from comb_description and opens RViz2.

```bash
ros2 launch comb_viz comb_view_model.launch.py
```

Robot visualization should be launched after the simulation is started or the real robot is brought up.

Real robot
```bash
1. Start the robot bringup.
2. ros2 launch comb_viz comb_view_robot.launch.py
```

Simulation
```bash
ros2 launch comb_viz comb_view_gz.launch.py
```