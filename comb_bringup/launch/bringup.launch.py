"""Comb on its own computer.

Until the CAN driver for the IO board exists, the default plugin is ros2_control's mock:
everything starts, but the motors do not move.
"""
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription
from launch.substitutions import LaunchConfiguration, PathJoinSubstitution
from launch_ros.actions import Node
from launch_ros.substitutions import FindPackageShare


def generate_launch_description():
    return LaunchDescription([
        DeclareLaunchArgument('hardware_plugin', default_value='mock_components/GenericSystem',
                              description='ros2_control system plugin of the physical drive'),
        DeclareLaunchArgument('ekf', default_value='false',
                              description='Combine wheel odometry and IMU. Needs /imu'),
        IncludeLaunchDescription(
            PathJoinSubstitution([FindPackageShare('comb_description'), 'launch', 'description.launch.py']),
            launch_arguments={'hardware_plugin': LaunchConfiguration('hardware_plugin')}.items(),
        ),
        Node(
            package='controller_manager',
            executable='ros2_control_node',
            parameters=[PathJoinSubstitution(
                [FindPackageShare('comb_bringup'), 'config', 'controller_manager.yaml'])],
            remappings=[('~/robot_description', '/robot_description')],
            output='screen',
        ),
        IncludeLaunchDescription(
            PathJoinSubstitution([FindPackageShare('comb_controllers'), 'launch', 'controllers.launch.py']),
            launch_arguments={'ekf': LaunchConfiguration('ekf')}.items(),
        ),
    ])
