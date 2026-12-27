# comb_controllers

Controller settings and teleop, shared by the robot and the simulation.

## Launch files

- **controllers.launch.py**: Starts the controllers. Used by `comb_bringup` and `comb_simulation`. `ekf:=true` combines wheel odometry and IMU
- **teleop_keyboard.launch.py**: Keyboard control
- **teleop_joy.launch.py**: Joystick control with horn, lights, camera tilt and inverse driving

> Note: Add `use_sim_time:=true` to the teleop launch files when driving in simulation.
