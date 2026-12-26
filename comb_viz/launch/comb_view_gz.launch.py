from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription, OpaqueFunction
from launch.conditions import IfCondition
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration, PathJoinSubstitution
from launch_ros.substitutions import FindPackageShare


def _include_gazebo_launch(context, gazebo_launch):
    """Include gazebo launch file with appropriate arguments."""
    launch_arguments = {
        'robot_namespace': LaunchConfiguration('robot_namespace'),
        'x': LaunchConfiguration('x'),
        'y': LaunchConfiguration('y'),
        'z': LaunchConfiguration('z'),
        'yaw': LaunchConfiguration('yaw'),
        'headless': LaunchConfiguration('headless'),
        'bridge_sensors': LaunchConfiguration('bridge_sensors'),
    }

    return [
        IncludeLaunchDescription(
            PythonLaunchDescriptionSource(gazebo_launch),
            launch_arguments=launch_arguments.items(),
        )
    ]


def generate_launch_description():
    """Launch Gazebo simulator with robot visualization in RViz."""
    gazebo_launch = PathJoinSubstitution(
        [FindPackageShare('comb_simulation'), 'launch', LaunchConfiguration('gazebo_launch')]
    )
    view_robot_launch = PathJoinSubstitution(
        [FindPackageShare('comb_viz'), 'launch', 'comb_view_robot.launch.py']
    )

    return LaunchDescription([
        DeclareLaunchArgument(
            'gazebo_launch',
            default_value='comb_empty_world.launch.py',
            description='Gazebo launch file from comb_simulation to include.'
            ' Options: comb_empty_world.launch.py, comb_simple_world.launch.py',
        ),
        DeclareLaunchArgument('robot_namespace', default_value='comb_robot'),
        DeclareLaunchArgument('x', default_value='0.0'),
        DeclareLaunchArgument('y', default_value='0.0'),
        DeclareLaunchArgument('z', default_value='0.25'),
        DeclareLaunchArgument('yaw', default_value='0.0'),
        DeclareLaunchArgument(
            'headless',
            default_value='false',
            description='Run Gazebo headless (no GUI).',
        ),
        DeclareLaunchArgument(
            'bridge_sensors',
            default_value='true',
            description='Bridge sensor topics from Gazebo to ROS 2.',
        ),
        DeclareLaunchArgument(
            'start_rviz',
            default_value='true',
            description='Start RViz when true.',
        ),
        OpaqueFunction(function=_include_gazebo_launch, args=[gazebo_launch]),
        IncludeLaunchDescription(
            PythonLaunchDescriptionSource(view_robot_launch),
            launch_arguments={
                'use_sim_time': 'true',
                'fixed_frame': 'odom',
                'start_description': 'false',
            }.items(),
            condition=IfCondition(LaunchConfiguration('start_rviz')),
        ),
    ])