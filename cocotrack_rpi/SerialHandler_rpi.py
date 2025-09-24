#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
import serial
from std_msgs.msg import String


class SerialBridge(Node):
    def __init__(self):
        super().__init__('serial_bridge')

        # -------------------
        # Declare parameters
        # -------------------
        self.declare_parameter('port', '/dev/ttyUSB0')
        self.declare_parameter('baudrate', 115200)

        port = self.get_parameter('port').get_parameter_value().string_value
        baud = self.get_parameter('baudrate').get_parameter_value().integer_value

        # -------------------
        # Open serial port
        # -------------------
        try:
            self.ser = serial.Serial(port, baud, timeout=1)
            self.get_logger().info(f"Opened serial port {port} at {baud}")
        except Exception as e:
            self.get_logger().error(f"Could not open serial port {port}: {e}")
            raise e

        # -------------------
        # Publisher: serial → ROS
        # -------------------
        self.pub = self.create_publisher(String, '/serial_data', 10)
        self.timer = self.create_timer(0.01, self.read_serial)  # 100 Hz

        # -------------------
        # Subscriber: ROS → serial
        # -------------------
        self.sub_motordata = self.create_subscription(
            String,
            '/motordata_cocotrack',
            self.motordata_callback,
            10
        )

    def read_serial(self):
        """Read data from serial and publish to /serial_data"""
        try:
            if self.ser.in_waiting > 0:
                line = self.ser.readline().decode('utf-8', errors='ignore').strip()
                if line:
                    msg = String()
                    msg.data = line
                    self.pub.publish(msg)
        except Exception as e:
            self.get_logger().warn(f"Serial read error: {e}")

    def motordata_callback(self, msg: String):
        """Forward /serialdata_coctrack string directly to serial"""
        try:
            data_str = msg.data.strip() + "\n"
            self.ser.write(data_str.encode('utf-8'))
            self.get_logger().info(f"Sent to serial: {data_str.strip()}")
        except Exception as e:
            self.get_logger().error(f"Serial write error: {e}")


def main(args=None):
    rclpy.init(args=args)
    node = SerialBridge()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        if hasattr(node, "ser") and node.ser.is_open:
            node.ser.close()
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
