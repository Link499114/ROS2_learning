from demo_python_pkg.person_node import PersonNode
import rclpy

class WriterNode(PersonNode):
    def __init__(self, node_name:str, name:str, age:int, book:str)->None:
        super().__init__(node_name, name, age)
        print('WriterNode的__init__方法被调用')
        self.book = book
    
def main():
    rclpy.init()
    node = WriterNode("writerNode", "张三", "18", "Python从入门到如土")
    node.eat('红烧肉')
    rclpy.spin(node)            
    rclpy.shutdown()