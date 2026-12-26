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
        IncludeLaunchDescription(PythonLaunchDescriptionSource(teleop_launch)),
        Node(
            package='sbrobotics_joy',
            executable='extended_joy',
            name='extended_joy_node',
            parameters=[teleop_config],
            remappings=[
                ('camera_tilt_front', 'comb_controllers/kinect_front_position_controller/command'),
                ('camera_tilt_back', 'comb_controllers/kinect_back_position_controller/command'),
                ('extn_data', '/comb_controllers/comb_extn_data_controller/extn_data'),
            ],
        ),
    ])