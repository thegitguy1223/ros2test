import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
from cv_bridge import CvBridge
from image_conversion_pkg.srv import SetMode
import cv2

class ImageConversionNode(Node):
    def __init__(self):
        super().__init__('image_conversion_node')

        self.declare_parameter('input_topic', '/image_raw')
        self.declare_parameter('output_topic', '/image_converted')

        self.input_topic = self.get_parameter('input_topic').value
        self.output_topic = self.get_parameter('output_topic').value

        self.mode = 2  # default: color
        self.bridge = CvBridge()

        self.sub = self.create_subscription(Image, self.input_topic, self.image_callback, 10)
        self.pub = self.create_publisher(Image, self.output_topic, 10)
        self.srv = self.create_service(SetMode, 'set_mode', self.set_mode_callback)

        self.get_logger().info(f"Subscribed to {self.input_topic}, publishing to {self.output_topic}")

    def image_callback(self, msg):
        frame = self.bridge.imgmsg_to_cv2(msg, desired_encoding='bgr8')
        if self.mode == 1:
            frame = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            frame = cv2.cvtColor(frame, cv2.COLOR_GRAY2BGR)
        out_msg = self.bridge.cv2_to_imgmsg(frame, encoding='bgr8')
        self.pub.publish(out_msg)

    def set_mode_callback(self, request, response):
        if request.mode in [1, 2]:
            self.mode = request.mode
            response.success = True
            self.get_logger().info(f"Mode changed to: {self.mode}")
        else:
            response.success = False
            self.get_logger().warn(f"Invalid mode: {request.mode}")
        return response

def main(args=None):
    rclpy.init(args=args)
    node = ImageConversionNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
