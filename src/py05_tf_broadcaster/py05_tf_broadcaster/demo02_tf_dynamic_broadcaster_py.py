"""
    需求：启动 turtlesim_node 节点，编写程序，发布乌龟(turtle1)相对于窗体(world)的位姿。
流程：
    流程：
        1.导包;
        2.初始化ROS2客户端;
        3.自定义节点类;
            3-1.创建一个动态广播器;
            3-2.创建一个乌龟位姿订阅方;
            3-3.回调函数中，获取乌龟位姿并生成相关关系然后发布。
        4.调用spin函数,传入节点对象指针;
        5.资源释放
"""

import math

import rclpy
from rclpy.node import Node
from tf2_ros import TransformBroadcaster
from turtlesim.msg import Pose
from geometry_msgs.msg import TransformStamped


# 欧拉角(roll, pitch, yaw) -> 四元数 x,y,z,w（ROS顺序）
def euler_to_quaternion(roll, pitch, yaw):
    qx = (
        math.sin(roll / 2) * math.cos(pitch / 2) * math.cos(yaw / 2)
        - math.cos(roll / 2) * math.sin(pitch / 2) * math.sin(yaw / 2)
    )
    qy = (
        math.cos(roll / 2) * math.sin(pitch / 2) * math.cos(yaw / 2)
        + math.sin(roll / 2) * math.cos(pitch / 2) * math.sin(yaw / 2)
    )
    qz = (
        math.cos(roll / 2) * math.cos(pitch / 2) * math.sin(yaw / 2)
        - math.sin(roll / 2) * math.sin(pitch / 2) * math.cos(yaw / 2)
    )
    qw = (
        math.cos(roll / 2) * math.cos(pitch / 2) * math.cos(yaw / 2)
        + math.sin(roll / 2) * math.sin(pitch / 2) * math.sin(yaw / 2)
    )
    return qx, qy, qz, qw


# 3. 自定义节点类
class TFDynaBroadcasterPy(Node):
    def __init__(self):
        super().__init__("tf_dyna_broadcaster_py_node_py")

        # 3-1. 创建动态坐标变换广播器
        self.broadcaster = TransformBroadcaster(self)

        # 3-2. 订阅乌龟位姿
        self.subscription = self.create_subscription(
            Pose,
            "/turtle1/pose",
            self.do_pose,
            10,
        )

    # 3-3. 在回调函数中生成并发布坐标变换
    def do_pose(self, pose):
        ts = TransformStamped()

        ts.header.stamp = self.get_clock().now().to_msg()
        ts.header.frame_id = "world"
        ts.child_frame_id = "turtle1"

        # 平移
        ts.transform.translation.x = pose.x
        ts.transform.translation.y = pose.y
        ts.transform.translation.z = 0.0

        # 将乌龟朝向 yaw 转换成四元数
        qx, qy, qz, qw = euler_to_quaternion(0.0, 0.0, pose.theta)

        ts.transform.rotation.x = qx
        ts.transform.rotation.y = qy
        ts.transform.rotation.z = qz
        ts.transform.rotation.w = qw

        # 发布动态坐标变换
        self.broadcaster.sendTransform(ts)


def main(args=None):
    # 2. 初始化 ROS2 客户端
    rclpy.init(args=args)

    node = TFDynaBroadcasterPy()

    try:
        # 4. 运行节点
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        # 5. 释放资源
        node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()


if __name__ == "__main__":
    main()

# 原因:用户目录下安装了较新的 NumPy，导致 transforms3d 中的旧代码访问了已被删除的 np.float。
# 直接用 math 将欧拉角转换成四元数，从而不再依赖 tf_transformations。
# 如果其他程序仍然依赖 tf_transformations，还需要单独修复系统中的 NumPy/`transforms3d` 版本冲突。

# #    1.导包;
# import rclpy
# from rclpy.node import Node
# from tf2_ros import TransformBroadcaster
# from turtlesim.msg import Pose
# from geometry_msgs.msg import TransformStamped
# import tf_transformations

# #    3.自定义节点类;
# class TFDynaBroadcasterPy(Node):
#     def __init__(self):
#         super().__init__("tf_dyna_broadcaster_py_node_py")
#         # 3-1.创建一个动态广播器;
#         self.broadcaster = TransformBroadcaster(self)
#         # 3-2.创建一个乌龟位姿订阅方;
#         self.sub = self.create_subscription(
#             Pose,
#             "/turtle1/pose", 
#             self.do_pose, 
#             10)
        
#     # 3-3.回调函数中，获取乌龟位姿并生成相关关系然后发布。
#     def do_pose(self, pose):
#         # 组织 transform
#         ts = TransformStamped()
#         ts.header.stamp = self.get_clock().now().to_msg()
#         ts.header.frame_id = "world"

#         ts.child_frame_id = "turtle1"
#         # 偏移量
#         ts.transform.translation.x = pose.x
#         ts.transform.translation.y = pose.y
#         ts.transform.translation.z = 0.0
#         # 四元数
#         qtn = tf_transformations.quaternion_from_euler(0.0, 0.0, pose.theta)
#         ts.transform.rotation.x = qtn[0]
#         ts.transform.rotation.y = qtn[1]
#         ts.transform.rotation.z = qtn[2]
#         ts.transform.rotation.w = qtn[3]

#         # 发布 transform
#         self.broadcaster.sendTransform(ts)
# def main():
#     #    2.初始化ROS2客户端;
#     rclpy.init()
#     #    4.调用spin函数,传入节点对象;
#     rclpy.spin(TFDynaBroadcasterPy())
#     #    5.资源释放
#     rclpy.shutdown()
# if __name__ == '__main__':
#     main()