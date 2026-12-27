"""Build a map from the lidar and both Kinects while driving. Starts with an empty map every time."""
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node


def generate_launch_description():
    use_sim_time = {'use_sim_time': LaunchConfiguration('use_sim_time')}

    return LaunchDescription([
        DeclareLaunchArgument('use_sim_time', default_value='false'),
        *(Node(
            package='rtabmap_sync',
            executable='rgbd_sync',
            namespace=camera,
            output='screen',
            parameters=[use_sim_time, {'approx_sync': True}],
            remappings=[
                ('rgb/image', 'rgb/image_raw'),
                ('depth/image', 'depth/image_raw'),
            ],
        ) for camera in ('kinect_front', 'kinect_back')),
        Node(
            package='rtabmap_sync',
            executable='rgbdx_sync',
            namespace='rtabmap',
            output='screen',
            parameters=[use_sim_time, {'rgbd_cameras': 2, 'approx_sync': True}],
            remappings=[
                ('rgbd_image0', '/kinect_front/rgbd_image'),
                ('rgbd_image1', '/kinect_back/rgbd_image'),
            ],
        ),
        Node(
            package='rtabmap_slam',
            executable='rtabmap',
            namespace='rtabmap',
            output='screen',
            arguments=['--delete_db_on_start'],
            parameters=[use_sim_time, {
                'frame_id': 'base_link',
                'odom_frame_id': 'odom',
                'rgbd_cameras': 0,  # Both cameras arrive in one message, from rgbdx_sync
                'subscribe_depth': False,
                'subscribe_rgb': False,
                'subscribe_rgbd': True,
                'subscribe_scan': True,
                'approx_sync': True,
                'sync_queue_size': 100,
                'RGBD/NeighborLinkRefining': 'true',
                'RGBD/ProximityBySpace': 'true',
                'RGBD/ProximityPathMaxNeighbors': '10',
                'RGBD/AngularUpdate': '0.01',
                'RGBD/LinearUpdate': '0.01',
                'RGBD/OptimizeFromGraphEnd': 'false',
                'Grid/Sensor': '0',
                'Grid/3D': 'false',
                'Reg/Force3DoF': 'true',
                'Reg/Strategy': '1',
                'Icp/VoxelSize': '0.05',
                'Icp/MaxCorrespondenceDistance': '0.1',
                'Vis/EstimationType': '0',
            }],
            remappings=[
                ('scan', '/laserscan'),
                ('map', '/map'),
            ],
        ),
    ])
