#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
from cv_bridge import CvBridge
import cv2
import os
from ament_index_python.packages import get_package_share_directory

class DummyUSBCam(Node):
    def __init__(self):
        super().__init__('dummy_usb_cam_node')

        # Get the package share directory
        pkg_dir = get_package_share_directory('dummy_usb_cam')
        self.input_path = os.path.join(pkg_dir, 'test_image.png')

        self.pub = self.create_publisher(Image, '/image_raw', 10)
        self.bridge = CvBridge()

        if os.path.isfile(self.input_path):
            self.frame = cv2.imread(self.input_path)
            if self.frame is None:
                self.get_logger().error(f"Failed to read image: {self.input_path}")
            else:
                # Publish at 30 Hz
                self.timer = self.create_timer(1/30, self.publish_frame)
                self.get_logger().info(f"Publishing image: {self.input_path}")
        else:
            self.get_logger().error(f"File not found: {self.input_path}")

    def publish_frame(self):
        msg = self.bridge.cv2_to_imgmsg(self.frame, encoding='bgr8')
        self.pub.publish(msg)

def main(args=None):
    rclpy.init(args=args)
    node = DummyUSBCam()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
