"""Spawn the Comb controllers into a running controller manager (hardware or simulation)."""
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, OpaqueFunction
from launch.conditions import IfCondition
from launch.substitutions import LaunchConfiguration, PathJoinSubstitution
from launch_ros.actions import LifecycleNode, Node
from launch_ros.substitutions import FindPackageShare


def _spawner(context):
    config = FindPackageShare('comb_controllers').perform(context) + '/config/'
    files = [config + 'controllers.yaml']
    overrides = LaunchConfiguration('overrides').perform(context)
    if overrides:
        files.append(overrides)
    if IfCondition(LaunchConfiguration('ekf')).evaluate(context):
        files.append(config + 'ekf_overrides.yaml')
    return [Node(
        package='controller_manager',
        executable='spawner',
        output='screen',
        arguments=['joint_state_broadcaster', 'comb_velocity_controller',
                   *(arg for file in files for arg in ('-p', file))],
    )]


def generate_launch_description():
    return LaunchDescription([
        DeclareLaunchArgument('overrides', default_value='',
                              description='Extra controller parameter file'),
        DeclareLaunchArgument('ekf', default_value='false',
                              description='Combine wheel odometry and IMU. Needs /imu'),
        DeclareLaunchArgument('use_sim_time', default_value='false'),
        OpaqueFunction(function=_spawner),
        LifecycleNode(
            package='robot_localization',
            executable='ekf_node',
            name='ekf_node',
            namespace='',
            autostart=True,
            output='screen',
            condition=IfCondition(LaunchConfiguration('ekf')),
            parameters=[
                PathJoinSubstitution([FindPackageShare('comb_controllers'), 'config', 'ekf.yaml']),
                {'use_sim_time': LaunchConfiguration('use_sim_time')},
            ],
        ),
    ])
