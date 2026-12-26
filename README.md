# Comb Rover

Robot-specific ROS 2 packages of the Comb Rover V1 (SupersonicBee Robotics), and its development
workspace. ROS 2 **Lyrical**; the `lyrical` branch is the default.

| Package | Role | In the `comb_robot` install |
|---|---|---|
| `comb_robot` | Metapackage for the robot computer | — |
| `comb_bringup` | Physical bringup, hardware parameters, udev rules | yes |
| `comb_controllers` | Controller parameters and teleoperation | yes |
| `comb_navigation` | Navigation parameters and maps (ROS 1 assets, awaiting a Nav2 port) | yes |
| `comb_viz` | RViz views for an operator machine | no |

## Repositories

| Repository | Content | Robot computer | Development |
|---|---|---|---|
| [comb_robot](https://github.com/SupersonicBeeRobotics/comb_robot) | this repository | ✓ | ✓ |
| [comb_description](https://github.com/SupersonicBeeRobotics/comb_description) | URDF, meshes; separate so variants can reuse everything else | ✓ | ✓ |
| [sbrobotics_interfaces](https://github.com/SupersonicBeeRobotics/sbrobotics_interfaces), [sbrobotics_control](https://github.com/SupersonicBeeRobotics/sbrobotics_control) | shared SB Robotics packages | ✓ | ✓ |
| [comb_simulation](https://github.com/SupersonicBeeRobotics/comb_simulation) | Gazebo; never installed on the robot | | ✓ |

`comb.repos` lists the robot computer set, `comb_dev.repos` the development set.
Shared code uses the `sbrobotics_` prefix; each robot uses its own name prefix.

## Develop

```bash
mkdir -p comb_ws && cd comb_ws
git clone https://github.com/SupersonicBeeRobotics/comb_robot.git
code comb_robot
```

Select **Dev Containers: Reopen in Container**. On first start the container imports the other
repositories next to `comb_robot`, installs their dependencies and builds them
(`scripts/setup.sh bootstrap`). Then use the VS Code tasks (**Terminal → Run Task**):
Build (Ctrl+Shift+B), Build package, Test, Launch simulation, Launch RViz, Teleop, Clean.

Build products live in the container under `/workspaces/{build,install,log}`; new terminals source
the workspace automatically. The container is set up for Windows 11 with WSL2 (WSLg display and
GPU); see the comment in `.devcontainer/devcontainer.json` for a Linux desktop.

Without the container, on a native Lyrical install: `COMB_BUILD_ROOT=~/comb_ws bash scripts/setup.sh bootstrap`.

## Robot computer

```bash
vcs import --input comb_robot/comb.repos src
colcon build --base-paths src --packages-up-to comb_robot
```

The physical launch still depends on ROS 1 packages listed in `scripts/setup.sh` (`skip_keys`)
until they are ported. History of the migration: [docs/COMB_MIGRATION.md](docs/COMB_MIGRATION.md).
