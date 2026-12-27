"""Drive Comb to a goal. Needs a running robot or simulation."""
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription
from launch.conditions import IfCondition
from launch.substitutions import EqualsSubstitution, LaunchConfiguration, PathJoinSubstitution
from launch_ros.actions import Node
from launch_ros.substitutions import FindPackageShare

SERVERS = {
    'controller_server': 'nav2_controller',
    'planner_server': 'nav2_planner',
    'behavior_server': 'nav2_behaviors',
    'bt_navigator': 'nav2_bt_navigator',
    'velocity_smoother': 'nav2_velocity_smoother',
    'collision_monitor': 'nav2_collision_monitor',
}


def generate_launch_description():
    share = FindPackageShare('comb_navigation')
    use_sim_time = {'use_sim_time': LaunchConfiguration('use_sim_time')}
    params = [PathJoinSubstitution([share, 'config', 'nav2.yaml']), use_sim_time]

    def localization(name, file, **arguments):
        return IncludeLaunchDescription(
            PathJoinSubstitution([share, 'launch', file]),
            condition=IfCondition(EqualsSubstitution(LaunchConfiguration('localization'), name)),
            launch_arguments={**use_sim_time, **arguments}.items(),
        )

    return LaunchDescription([
        DeclareLaunchArgument('use_sim_time', default_value='false'),
        DeclareLaunchArgument('localization', default_value='amcl', choices=['amcl', 'slam', 'rtabmap'],
                              description='amcl uses a saved map, slam and rtabmap build a new one'),
        DeclareLaunchArgument('map', default_value=PathJoinSubstitution([share, 'maps', 'map.yaml']),
                              description='Saved map for amcl'),
        localization('amcl', 'amcl.launch.py', map=LaunchConfiguration('map')),
        localization('slam', 'slam.launch.py'),
        localization('rtabmap', 'rtabmap.launch.py'),
        *(Node(
            package=package,
            executable=name,
            name=name,
            output='screen',
            parameters=params,
            # Raw commands go through velocity_smoother and collision_monitor to the wheels.
            remappings=[('cmd_vel', 'cmd_vel_nav')],
        ) for name, package in SERVERS.items()),
        Node(
            package='nav2_lifecycle_manager',
            executable='lifecycle_manager',
            name='lifecycle_manager_navigation',
            output='screen',
            parameters=[use_sim_time, {'autostart': True, 'node_names': list(SERVERS)}],
        ),
    ])
