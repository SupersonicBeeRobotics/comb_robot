jimmbot_viz
===========

jimmBOT visualization package for the mhRobotics jimmBOT. Available launch files:

- jimmbot_view_model.launch.py : Standalone model visualization in RViz2.
- jimmbot_view_robot.launch.py : RViz2 visualization for a running robot or simulation.
- jimmbot_view_gz.launch.py : Start Gazebo Sim and RViz2 together.

Instructions:

Model visualization can be launched standalone. It starts robot_state_publisher from jimmbot_description and opens RViz2.

```bash
ros2 launch jimmbot_viz jimmbot_view_model.launch.py
```

Robot visualization should be launched after the simulation is started or the real robot is brought up.

Real robot
```bash
1. Start the robot bringup.
2. ros2 launch jimmbot_viz jimmbot_view_robot.launch.py
```

Simulation
```bash
ros2 launch jimmbot_viz jimmbot_view_gz.launch.py
```