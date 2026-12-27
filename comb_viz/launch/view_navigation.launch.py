"""Map, costmaps and goals in RViz. Set a goal with "2D Goal Pose"."""
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration, PathJoinSubstitution
from launch_ros.actions import Node
from launch_ros.substitutions import FindPackageShare


def generate_launch_description():
    return LaunchDescription([
        DeclareLaunchArgument('use_sim_time', default_value='false'),
        DeclareLaunchArgument('view', default_value='navigation', choices=['navigation', 'rtabmap']),
        Node(
            package='rviz2',
            executable='rviz2',
            name='comb_navigation_rviz',
            output='screen',
            arguments=['-d', PathJoinSubstitution(
                [FindPackageShare('comb_viz'), 'rviz', ['comb_', LaunchConfiguration('view'), '.rviz']])],
            parameters=[{'use_sim_time': LaunchConfiguration('use_sim_time')}],
        ),
    ])
