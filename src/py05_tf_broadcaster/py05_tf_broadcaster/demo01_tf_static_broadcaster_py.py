"""
    需求：自实现静态坐标变换广播器，执行该程序时需要传入参数
         ros2 run 包名 可执行程序 x y z roll pitch yaw frame child_frame
    流程：
        0.判断传入的参数是否合法;
        1.导包;
        2.初始化ROS2客户端;
        3.自定义节点类;
            3-1.创建广播对象;
            3-2.组织并发布数据;
        4.调用spin函数,传入节点对象;
        5.资源释放
"""

#    1.导包;
import rclpy
from rclpy.node import Node
import sys
from rclpy.logging import get_logger
from tf2_ros.static_transform_broadcaster import StaticTransformBroadcaster
from geometry_msgs.msg import TransformStamped
import math

# 欧拉角(roll,pitch,yaw) → 四元数 x,y,z,w （ROS顺序）
def euler_to_quaternion(roll, pitch, yaw):
    qx = math.sin(roll/2) * math.cos(pitch/2) * math.cos(yaw/2) - math.cos(roll/2) * math.sin(pitch/2) * math.sin(yaw/2)
    qy = math.cos(roll/2) * math.sin(pitch/2) * math.cos(yaw/2) + math.sin(roll/2) * math.cos(pitch/2) * math.sin(yaw/2)
    qz = math.cos(roll/2) * math.cos(pitch/2) * math.sin(yaw/2) - math.sin(roll/2) * math.sin(pitch/2) * math.cos(yaw/2)
    qw = math.cos(roll/2) * math.cos(pitch/2) * math.cos(yaw/2) + math.sin(roll/2) * math.sin(pitch/2) * math.sin(yaw/2)
    return [qx, qy, qz, qw]

#    3.自定义节点类;
class TFStaticBroadcasterPy(Node):
    def __init__(self, argv):
        super().__init__("tf_static_broadcaster_py_node_py")
        # 3-1.创建广播对象;
        self.broadcaster = StaticTransformBroadcaster(self)
        # 3-2.组织并发布数据;
        self.pub_static_tf(argv)
    def pub_static_tf(self, argv):
        ts = TransformStamped()
        # 设置参数
        ts.header.stamp = self.get_clock().now().to_msg() # 设置时间戳
        ts.header.frame_id = argv[7] # 设置父级坐标系
        ts.child_frame_id = argv[8] # 设置子坐标系
        # 设置平移
        ts.transform.translation.x = float(sys.argv[1])
        ts.transform.translation.y = float(sys.argv[2])
        ts.transform.translation.z = float(sys.argv[3])
        # 设置四元数
        # 将欧拉角转换成四元数
        roll  = float(sys.argv[4])
        pitch = float(sys.argv[5])
        yaw   = float(sys.argv[6])
        qtn = euler_to_quaternion(roll, pitch, yaw)
        ts.transform.rotation.x = qtn[0]
        ts.transform.rotation.y = qtn[1]
        ts.transform.rotation.z = qtn[2]
        ts.transform.rotation.w = qtn[3]

        self.broadcaster.sendTransform(ts)
def main():
    if len(sys.argv) != 9:
        get_logger("rclpy").error("传入的参数不合法!")
        return
    #    2.初始化ROS2客户端;
    rclpy.init()
    #    4.调用spin函数,传入节点对象;
    rclpy.spin(TFStaticBroadcasterPy(sys.argv))
    #    5.资源释放
    rclpy.shutdown()
if __name__ == '__main__':
    main()

# #    1.导包;
# import rclpy
# from rclpy.node import Node
# import sys
# from rclpy.logging import get_logger
# from tf2_ros.static_transform_broadcaster import StaticTransformBroadcaster
# from geometry_msgs.msg import TransformStamped
# import tf_transformations


# #    3.自定义节点类;
# class TFStaticBroadcasterPy(Node):
#     def __init__(self, argv):
#         super().__init__("tf_static_broadcaster_py_node_py")
#         # 3-1.创建广播对象;
#         self.broadcaster = StaticTransformBroadcaster(self)
#         # 3-2.组织并发布数据;
#         self.pub_static_tf(argv)
#     def pub_static_tf(self, argv):
#         ts = TransformStamped()
#         # 设置参数
#         ts.header.stamp = self.get_clock().now().to_msg() # 设置时间戳
#         ts.header.frame_id = argv[7] # 设置父级坐标系
#         ts.child_frame_id = argv[8] # 设置子坐标系
#         # 设置平移
#         ts.transform.translation.x = float(argv[1])
#         ts.transform.translation.y = float(argv[2])
#         ts.transform.translation.z = float(argv[3])
#         # 设置四元数
#         # 将欧拉角转换成四元数
#         qtn = tf_transformations.quaternion_from_euler(
#             float(argv[4]),
#             float(argv[5]),
#             float(argv[6])
#         )
#         ts.transform.rotation.x = qtn[0]
#         ts.transform.rotation.y = qtn[1]
#         ts.transform.rotation.z = qtn[2]
#         ts.transform.rotation.w = qtn[3]

#         self.broadcaster.sendTransform(ts)
# def main():
#     if len(sys.argv) != 9:
#         get_logger("rclpy").error("传入的参数不合法!")
#         return
#     #    2.初始化ROS2客户端;
#     rclpy.init()
#     #    4.调用spin函数,传入节点对象;
#     rclpy.spin(TFStaticBroadcasterPy(sys.argv))
#     #    5.资源释放
#     rclpy.shutdown()
# if __name__ == '__main__':
#     main()
