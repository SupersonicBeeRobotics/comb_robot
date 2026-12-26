# Robot PC TODO

Turn a fresh Ubuntu PC into a working Comb with one script. Not implemented yet. Everything will live in `comb_robot/deploy`, without a separate repository.

## Decided

- PC: Intel Core i7, 16 GB RAM, two RS-232 ports, six USB ports
- Ubuntu 26.04 LTS Desktop. Boots without the desktop; start it by hand when needed
- ROS 2 Lyrical in Docker Compose, started by systemd
- Works fully offline after the installation
- Robot name: `comb-<serial>` in lowercase, for example `comb-3fa2`. The serial is short and found automatically: the last four characters of the built-in Ethernet address. It stays the same after a reinstall
- The hostname, the hotspot name and the local address (`comb-3fa2.local`) all use the robot name
- No custom OS image, Snap, OTA framework or cloud service

## Install script

One Bash script that is safe to run again.

- [ ] Set the robot name
- [ ] Docker, SSH and Avahi
- [ ] udev rules for the lidar, IMU, Kinects and joystick
- [ ] CAN interface `can0` for the Kvaser Leaf Light v2
- [ ] Password-protected hotspot with NetworkManager, plus Ethernet
- [ ] Boot without the desktop, no sleep, no automatic updates
- [ ] Build the Docker image once and keep it on the PC
- [ ] systemd service that starts the robot at boot
- [ ] Test on a fresh Ubuntu 26.04 virtual machine, then on the robot PC

## Documentation

- [ ] Installation, update and starting the desktop
- [ ] Changing the hotspot password
- [ ] Clonezilla backup and restore of the whole SSD

## Open

- [ ] One or two Wi-Fi adapters? With one, use the hotspot and Ethernet
- [ ] What the RS-232 ports are used for, if anything
