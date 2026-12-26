from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration, PathJoinSubstitution
from launch_ros.actions import Node
from launch_ros.substitutions import FindPackageShare


def generate_launch_description():
    teleop_config = PathJoinSubstitution(
        [FindPackageShare('comb_controllers'), 'config', 'teleop_razer_serval.yaml']
    )

    return LaunchDescription([
        DeclareLaunchArgument(
            'cmd_vel_topic', default_value='/comb_velocity_controller/cmd_vel'
        ),
        Node(
            package='joy',
            executable='joy_node',
            name='joy_node',
            parameters=[teleop_config],
        ),
        Node(
            package='teleop_twist_joy',
            executable='teleop_node',
            name='teleop_twist_joy',
            parameters=[
                teleop_config,
                {
                    'publish_stamped_twist': True,
                    'frame': 'base_link',
                    'use_sim_time': True,
                },
            ],
            remappings=[('cmd_vel', LaunchConfiguration('cmd_vel_topic'))],
        ),
    ])