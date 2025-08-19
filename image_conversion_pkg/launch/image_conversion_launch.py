from launch import LaunchDescription
from launch_ros.actions import Node
from launch.substitutions import LaunchConfiguration
from launch.actions import DeclareLaunchArgument

def generate_launch_description():
    return LaunchDescription([
        DeclareLaunchArgument('input_topic', default_value='/image_raw', description='Input topic'),
        DeclareLaunchArgument('output_topic', default_value='/image_converted', description='Output topic'),

        Node(
            package='dummy_usb_cam',  # replace with 'usb_cam' if installed
            executable='dummy_usb_cam_node',
            name='camera_node',
            output='screen'
        ),

        Node(
            package='image_conversion_pkg',
            executable='image_conversion_node',
            name='image_conversion_node',
            output='screen',
            parameters=[{
                'input_topic': LaunchConfiguration('input_topic'),
                'output_topic': LaunchConfiguration('output_topic')
            }]
        )
    ])
