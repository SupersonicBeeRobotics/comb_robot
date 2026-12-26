from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import PathJoinSubstitution
from launch_ros.actions import Node
from launch_ros.substitutions import FindPackageShare


def generate_launch_description():
    teleop_launch = PathJoinSubstitution(
        [FindPackageShare('comb_controllers'), 'launch', 'teleop_joy.launch.py']
    )

    teleop_config = PathJoinSubstitution(
        [FindPackageShare('comb_controllers'), 'config', 'teleop_razer_serval.yaml']
    )

    return LaunchDescription([
        # extended_joy sits between the joystick and the wheels, to reverse driving on request.
        IncludeLaunchDescription(
            PythonLaunchDescriptionSource(teleop_launch),
            launch_arguments={'cmd_vel_topic': 'joy/cmd_vel'}.items(),
        ),
        Node(
            package='sbrobotics_joy',
            executable='extended_joy',
            name='extended_joy_node',
            parameters=[teleop_config],
            remappings=[
                ('camera_tilt_front', 'comb_controllers/kinect_front_position_controller/command'),
                ('camera_tilt_back', 'comb_controllers/kinect_back_position_controller/command'),
                ('cmd_vel_in', 'joy/cmd_vel'),
                ('cmd_vel', '/comb_velocity_controller/cmd_vel'),
            ],
        ),
        Node(
            package='sbrobotics_joy',
            executable='camera_switch',
            name='camera_switch',
            remappings=[
                ('camera_front/image_raw', '/kinect_front/rgb/image_raw'),
                ('camera_front/camera_info', '/kinect_front/rgb/camera_info'),
                ('camera_back/image_raw', '/kinect_back/rgb/image_raw'),
                ('camera_back/camera_info', '/kinect_back/rgb/camera_info'),
            ],
        ),
    ])