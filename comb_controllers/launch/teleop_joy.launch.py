"""Joystick teleop: driving, inverse driving, camera switch, horn and lights."""
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration, PathJoinSubstitution
from launch_ros.actions import Node
from launch_ros.substitutions import FindPackageShare


def generate_launch_description():
    config = PathJoinSubstitution([FindPackageShare('comb_controllers'), 'config', 'teleop_joy.yaml'])

    return LaunchDescription([
        DeclareLaunchArgument('use_sim_time', default_value='false'),
        Node(package='joy', executable='joy_node', name='joy_node', parameters=[config]),
        Node(
            package='teleop_twist_joy',
            executable='teleop_node',
            name='teleop_twist_joy',
            parameters=[config, {
                'publish_stamped_twist': True,
                'frame': 'base_link',
                'use_sim_time': LaunchConfiguration('use_sim_time'),
            }],
            remappings=[('cmd_vel', 'joy/cmd_vel')],
        ),
        # Sits between the joystick and the wheels, to reverse driving on request.
        Node(
            package='sbrobotics_joy',
            executable='extended_joy',
            name='extended_joy_node',
            parameters=[config],
            remappings=[
                ('cmd_vel_in', 'joy/cmd_vel'),
                ('cmd_vel', '/comb_velocity_controller/cmd_vel'),
            ],
        ),
        Node(
            package='sbrobotics_joy',
            executable='camera_switch',
            name='camera_switch',
            remappings=[
                ('camera_front/image_raw', '/kinect_front/rgb/image_raw'),
                ('camera_front/camera_info', '/kinect_front/rgb/camera_info'),
                ('camera_back/image_raw', '/kinect_back/rgb/image_raw'),
                ('camera_back/camera_info', '/kinect_back/rgb/camera_info'),
            ],
        ),
    ])
