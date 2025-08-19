#!/usr/bin/env python3
from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([
        # Dummy USB Camera Node
        Node(
            package='dummy_usb_cam',
            executable='dummy_usb_cam_node',
            name='camera_node',
            output='screen',
            parameters=[
                # Can optionally pass video_path/image_path here if needed
                # {'video_path': '/absolute/path/to/test_image.png'}
            ]
        ),

        # Image Conversion Node
        Node(
            package='image_conversion_pkg',
            executable='image_conversion_node',
            name='image_conversion_node',
            output='screen',
            parameters=[
                {'input_topic': '/image_raw'},
                {'output_topic': '/image_converted'}
            ]
        )
    ])
