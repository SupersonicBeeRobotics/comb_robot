"""Spawn the Comb controllers into a running controller manager (hardware or simulation)."""
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, OpaqueFunction
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node
from launch_ros.substitutions import FindPackageShare


def _spawner(context):
    controllers = FindPackageShare('comb_controllers').perform(context) + '/config/controllers.yaml'
    overrides = LaunchConfiguration('overrides').perform(context)
    return [Node(
        package='controller_manager',
        executable='spawner',
        output='screen',
        arguments=['joint_state_broadcaster', 'comb_velocity_controller', '-p', controllers,
                   *(['-p', overrides] if overrides else [])],
    )]


def generate_launch_description():
    return LaunchDescription([
        DeclareLaunchArgument('overrides', default_value='',
                              description='Extra controller parameter file, loaded last'),
        OpaqueFunction(function=_spawner),
    ])
