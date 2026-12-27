"""Outdoor position from the front GPS, wheel odometry and IMU."""
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration, PathJoinSubstitution
from launch_ros.actions import LifecycleNode
from launch_ros.parameter_descriptions import ParameterValue
from launch_ros.substitutions import FindPackageShare


def generate_launch_description():
    params = [
        PathJoinSubstitution([FindPackageShare('comb_navigation'), 'config', 'gps.yaml']),
        {'use_sim_time': LaunchConfiguration('use_sim_time')},
    ]
    return LaunchDescription([
        DeclareLaunchArgument('use_sim_time', default_value='false'),
        DeclareLaunchArgument('yaw_offset', default_value='1.570796327',
                              description='IMU heading when facing east. Use 0.0 in simulation'),
        LifecycleNode(
            package='robot_localization',
            executable='navsat_transform_node',
            name='navsat_transform',
            namespace='',
            autostart=True,
            output='screen',
            parameters=[*params, {
                'yaw_offset': ParameterValue(LaunchConfiguration('yaw_offset'), value_type=float)}],
            remappings=[
                ('imu', '/imu'),
                ('gps/fix', '/gps/fix_front'),
                ('odometry/filtered', '/odometry/map'),
            ],
        ),
        LifecycleNode(
            package='robot_localization',
            executable='ekf_node',
            name='ekf_map',
            namespace='',
            autostart=True,
            output='screen',
            parameters=params,
            remappings=[('odometry/filtered', '/odometry/map')],
        ),
    ])
