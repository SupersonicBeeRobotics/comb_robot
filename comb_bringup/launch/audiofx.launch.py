from launch import LaunchDescription
from launch.substitutions import PathJoinSubstitution
from launch_ros.actions import Node
from launch_ros.substitutions import FindPackageShare


def generate_launch_description():
    audiofx_config = PathJoinSubstitution(
        [FindPackageShare('comb_bringup'), 'config', 'audiofx.yaml']
    )

    return LaunchDescription([
        Node(
            package='sound_play',
            executable='soundplay_node.py',
            name='soundplay_node',
            parameters=[audiofx_config],
        ),
        Node(
            package='audio_play',
            executable='audio_play',
            name='audio_play_fx',
            parameters=[audiofx_config],
            remappings=[('/audio', '/comb_audiofx/buffer_play')],
        ),
        Node(
            package='sbrobotics_control',
            executable='audiofx_loader',
            name='audiofx_loader_node',
            parameters=[audiofx_config],
            remappings=[
                ('/audio', '/comb_audiofx/buffer_play'),
                ('/extn_data', '/comb_controllers/comb_extn_data_controller/extn_data'),
            ],
        ),
    ])