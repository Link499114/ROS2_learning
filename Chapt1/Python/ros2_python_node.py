import rclpy
from rclpy.node import Node

def main():

    # 初始化ROS2
    rclpy.init()

    # 创建节点
    node=Node("python_node")

    # 打印日志
    node.get_logger().info("python节点已启动")

    # 循环监听
    rclpy.spin(node)

    # 关闭
    rclpy.shutdown(node)



if __name__=="__main__":
    main()


