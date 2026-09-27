# 需求：订阅学生消息，并在终端输出
# 流程：
#    1.导包;
#    2.初始化ROS2客户端;
#    3.自定义节点类;
#        3-1.创建消息订阅方;
#        3-2.解析并输出数据。
#    4.调用spin函数,传入节点对象;
#    5.资源释放

#    1.导包;
import rclpy
from rclpy.node import Node
from base_interfaces_demo.msg import Student
#    3.自定义节点类;
class ListenerStu(Node):
        def __init__(self):
            super().__init__("listenerstu_node_py")
            # 3-1.创建消息订阅方;
            self.subscription = self.create_subscription(Student, "chatter_stu", self.do_cb, 10)

        def do_cb(self,stu):
            # 3-2.解析并输出数据。
            self.get_logger().info("订阅到的学生信息:name = %s, age = %d, height = %.2f"% (stu.name, stu.age, stu.height))
              
def main():
       #    2.初始化ROS2客户端;
       rclpy.init()
       #    4.调用spin函数,传入节点对象;
       rclpy.spin(ListenerStu())
       #    5.资源释放
       rclpy.shutdown()
if __name__ == '__main__':
       main()