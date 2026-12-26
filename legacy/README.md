# Legacy

Files of the original Comb Rover on ROS 1 Noetic and Ubuntu 20.04. Kept for reference: nothing here is built, installed or tested.

| Folder | Contents | Replaced by |
|---|---|---|
| **bringup/** | ESP32 serial bridge, CAN node and sensor launch files | `comb_bringup/launch/bringup.launch.py`. The CAN driver for the IO board and the sensors are still to come |
| **controllers/** | ROS 1 controller and localization settings | `comb_controllers/config/controllers.yaml`. Localization is still to come |
| **navigation/** | move_base, AMCL, gmapping and RTAB-Map | Nav2, still to come |
| **viz/** | ROS 1 RViz views and the Webviz launch file | `comb_viz` |
| **audio/** | Horn sound and audio launch file | The horn moves to the IO board |
| **host/** | Ubuntu 20.04 setup scripts and the ESP32 udev rule | A new setup for Ubuntu 26.04 with Docker, still to come |

> Note: The values in here are still useful when porting, for example the lidar settings, camera serial numbers and sensor offsets in `bringup/comb_sensors.launch.py`.
