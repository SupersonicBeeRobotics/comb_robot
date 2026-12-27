"""Sensors of the real robot. Only the lidar so far, see docs/SENSORS_TODO.md."""
from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    return LaunchDescription([
        # Built only when the YDLIDAR SDK is installed.
        Node(
            package='sbrobotics_ydlidar',
            executable='ydlidar_g4_node',
            name='ydlidar_node',
            output='screen',
            parameters=[{
                'port': '/dev/ydlidar',
                'baudrate': 230400,
                'frame_id': 'lidar_frame',
                'resolution_fixed': True,
                'auto_reconnect': True,
                'reversion': True,
                'angle_min': -180.0,
                'angle_max': 180.0,
                'range_min': 0.3,  # The Wi-Fi antennas stand 0.2 m beside the lidar
                'range_max': 16.0,
                'frequency': 10.0,
                'isTOFLidar': False,
            }],
            remappings=[('scan', 'laserscan')],
        ),
    ])
