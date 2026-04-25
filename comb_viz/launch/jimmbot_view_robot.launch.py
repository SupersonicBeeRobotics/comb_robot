from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription
from launch.conditions import IfCondition
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration, PathJoinSubstitution
from launch_ros.actions import Node
from launch_ros.substitutions import FindPackageShare


def generate_launch_description():
    """View real robot or robot from external source in RViz."""
    rviz_config = PathJoinSubstitution(
        [FindPackageShare('jimmbot_viz'), 'rviz', 'jimmbot_robot.rviz']
    )
    description_launch = PathJoinSubstitution(
        [FindPackageShare('jimmbot_description'), 'launch', 'description.launch.py']
    )

    return LaunchDescription([
        DeclareLaunchArgument(
            'use_sim_time',
            default_value='false',
            description='Use simulation time if true (e.g., when using gazebo).',
        ),
        DeclareLaunchArgument(
            'start_description',
            default_value='false',
            description='Start robot_state_publisher from jimmbot_description if true.'
            ' Set to false if robot_state_publisher is running elsewhere (e.g., on real robot).',
        ),
        IncludeLaunchDescription(
            PythonLaunchDescriptionSource(description_launch),
            launch_arguments={
                'use_sim_time': LaunchConfiguration('use_sim_time'),
            }.items(),
            condition=IfCondition(LaunchConfiguration('start_description')),
        ),
        Node(
            package='rviz2',
            executable='rviz2',
            name='jimmbot_robot_rviz',
            output='screen',
            arguments=['-d', rviz_config],
            parameters=[{'use_sim_time': LaunchConfiguration('use_sim_time')}],
        ),
    ])