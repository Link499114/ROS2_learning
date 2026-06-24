import rclpy
from rclpy.node import Node
from example_interfaces.msg import String
import threading
import time
from queue import Queue
import espeakng


class NovelSubNode(Node):
    def __init__(self, node_name):
        super().__init__(node_name)
        self.novels_queue_ = Queue()
        self.novel_subscriber_ = self.create_subscription(String, 'novel', self.novel_callback, 10)
        # 设置守护线程，节点关闭时自动结束朗读线程
        self.speech_thread_ = threading.Thread(target=self.speak_thread, daemon=True)
        self.speech_thread_.start()


    def novel_callback(self, msg):
        self.novels_queue_.put(msg.data)


    def speak_thread(self):
        speaker = espeakng.Speaker()
        speaker.voice = 'zh-cmn'  # 中文语音
        while rclpy.ok():
            if self.novels_queue_.qsize() > 0:
                text = self.novels_queue_.get()
                self.get_logger().info(f'正在朗读：{text}')
                speaker.say(text)
                speaker.wait()
            else:
                time.sleep(1)
        
def main(args = None):
    rclpy.init(args=args)
    node = NovelSubNode("novel_read")
    rclpy.spin(node)
    rclpy.shutdown()