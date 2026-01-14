#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from std_msgs.msg import Float64

class Pinger(Node):
    def __init__(self):
        super().__init__('pinger')
        self.pub = self.create_publisher(Float64, 'ping_send', 10)
        self.sub = self.create_subscription(Float64, 'ping_return', self.callback, 10)

        timer_period = 0.1
        self.timer = self.create_timer(timer_period, self._on_timer)

    def _on_timer(self):
        ping_time = self.get_clock().now().nanoseconds * 1e-9
        self.get_logger().info(f"ping send: {ping_time}")
        self.pub.publish(Float64(data=ping_time))

    def callback(self, msg: Float64):
        self.get_logger().info(f"ping returned: {msg.data}")

def main(args=None):
    rclpy.init(args=args)
    node = Pinger()
    try: 
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()