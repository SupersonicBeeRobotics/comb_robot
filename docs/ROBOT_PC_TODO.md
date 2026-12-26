# Robot PC TODO

Turn a fresh Ubuntu PC into a working Comb with one script. Not implemented yet. Everything will live in `comb_robot/deploy`, without a separate repository.

## Decided

- PC: Intel Core i7, 16 GB RAM, two RS-232 ports, six USB ports, one Wi-Fi adapter, one Ethernet port
- Ubuntu 26.04 LTS Desktop. Boots without the desktop; start it by hand when needed
- ROS 2 Lyrical in Docker Compose, started by systemd
- Works fully offline after the installation
- Robot name: `comb-<serial>` in lowercase, for example `comb-3fa2`. The serial is short and found automatically: the last four characters of the built-in Ethernet address. It stays the same after a reinstall
- The hostname, the hotspot name and the local address (`comb-3fa2.local`) all use the robot name
- Ethernet has priority. When it is connected, it provides the internet and the setup continues over it; Wi-Fi is secondary
- Without Ethernet, Wi-Fi either joins a network or runs the hotspot, not both
- No custom OS image, Snap, OTA framework or cloud service

## Install script

One Bash script that is safe to run again.

- [ ] Set the robot name
- [ ] Docker, SSH and Avahi
- [ ] udev rules for the lidar, IMU, Kinects and joystick
- [ ] CAN interface `can0` for the Kvaser Leaf Light v2
- [ ] NetworkManager: Ethernet first, password-protected hotspot when no known Wi-Fi network is available
- [ ] Boot without the desktop, no sleep, no automatic updates
- [ ] Build the Docker image once and keep it on the PC
- [ ] systemd service that starts the robot at boot
- [ ] Test on a fresh Ubuntu 26.04 virtual machine, then on the robot PC

## Later: connection page

A page that opens when someone connects to the robot's hotspot, with two choices:

- [ ] **Connect to Wi-Fi**: pick a network and enter its password. The robot leaves the hotspot and joins that network
- [ ] **Use locally**: stay on the hotspot, without internet
- [ ] Return to the hotspot if joining fails, so the robot is never unreachable

## Documentation

- [ ] Installation, update and starting the desktop
- [ ] Changing the hotspot password
- [ ] Clonezilla backup and restore of the whole SSD

## Open

- [ ] What the RS-232 ports are used for, if anything
