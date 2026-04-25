from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription, OpaqueFunction
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration, PathJoinSubstitution
from launch_ros.substitutions import FindPackageShare


def _include_gazebo_launch(context, gazebo_launch):
    gazebo_launch_name = LaunchConfiguration('gazebo_launch').perform(context)
    launch_arguments = {
        'robot_namespace': LaunchConfiguration('robot_namespace'),
        'x': LaunchConfiguration('x'),
        'y': LaunchConfiguration('y'),
        'z': LaunchConfiguration('z'),
        'yaw': LaunchConfiguration('yaw'),
        'headless': LaunchConfiguration('headless'),
        'bridge_sensors': LaunchConfiguration('bridge_sensors'),
        'enable_control': LaunchConfiguration('enable_control'),
    }

    world_name = LaunchConfiguration('world_name').perform(context)
    if not world_name:
        inferred_world_names = {
            'jimmbot_empty_world.launch.py': 'empty',
            'jimmbot_simple_world.launch.py': 'default',
        }
        world_name = inferred_world_names.get(gazebo_launch_name, '')

    if world_name:
        launch_arguments['world_name'] = world_name

    return [
        IncludeLaunchDescription(
            PythonLaunchDescriptionSource(gazebo_launch),
            launch_arguments=launch_arguments.items(),
        )
    ]


def generate_launch_description():
    gazebo_launch = PathJoinSubstitution(
        [FindPackageShare('jimmbot_gazebo'), 'launch', LaunchConfiguration('gazebo_launch')]
    )
    view_robot_launch = PathJoinSubstitution(
        [FindPackageShare('jimmbot_viz'), 'launch', 'jimmbot_view_robot.launch.py']
    )

    return LaunchDescription([
        DeclareLaunchArgument(
            'gazebo_launch',
            default_value='jimmbot_empty_world.launch.py',
            description='Gazebo launch file from jimmbot_gazebo to include.',
        ),
        DeclareLaunchArgument('robot_namespace', default_value='jimmbot'),
        DeclareLaunchArgument('x', default_value='0.0'),
        DeclareLaunchArgument('y', default_value='0.0'),
        DeclareLaunchArgument('z', default_value='1.0'),
        DeclareLaunchArgument('yaw', default_value='0.0'),
        DeclareLaunchArgument('headless', default_value='false'),
        DeclareLaunchArgument('bridge_sensors', default_value='true'),
        DeclareLaunchArgument('enable_control', default_value='false'),
        DeclareLaunchArgument(
            'world_name',
            default_value='',
            description='Optional override for the Gazebo world name. Leave empty to use the included launch default.',
        ),
        OpaqueFunction(function=_include_gazebo_launch, args=[gazebo_launch]),
        IncludeLaunchDescription(
            PythonLaunchDescriptionSource(view_robot_launch),
            launch_arguments={
                'use_sim_time': 'true',
                'start_description': 'false',
            }.items(),
        ),
    ])