from launch import LaunchDescription
from launch.substitutions import PathJoinSubstitution
from launch_ros.actions import Node
from launch_ros.substitutions import FindPackageShare


def generate_launch_description():
    hardware_config = PathJoinSubstitution(
        [FindPackageShare('comb_bringup'), 'config', 'hardware_interface.yaml']
    )

    return LaunchDescription([
        Node(
            package='sbrobotics_control',
            executable='hardware_interface',
            name='hardware_interface_node',
            parameters=[hardware_config],
            remappings=[
                ('command/can_msg', 'esp32/command/can_msg'),
                ('feedback/can_msg', 'esp32/feedback/can_msg'),
            ],
        ),
    ])