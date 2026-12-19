/*
    需求：先发布 laser 到 base_link 的坐标相对关系，再发布 camera 到 base_link 的坐标系相对关系，
         求解 laser 到 camera 的坐标系相对关系。
    流程：
        1.包含头文件;
        2.初始化ROS2客户端;
        3.自定义节点类;
            3-1. 创建一个缓存对象，融合多个坐标系相对关系为一棵坐标树；
            3-2. 创建一个监听器，绑定缓存对象，会将所有广播器广播的数据写入缓存；
            3-3. 编写一个定时器，循环实现转换。
        4.调用spin函数,传入节点对象指针;
        5.资源释放
*/
// 1.包含头文件;
#include "rclcpp/rclcpp.hpp"
#include "tf2_ros/buffer.h"
#include "tf2_ros/transform_listener.h"

using namespace std::chrono_literals;

// 3.自定义节点类;
class TFListener: public rclcpp::Node {
public:
    TFListener():Node("tf_listener_node_cpp") {
        // 3-1. 创建一个缓存对象，融合多个坐标系相对关系为一棵坐标树；
        buffer_ = std::make_unique<tf2_ros::Buffer>(this->get_clock());
        // 3-2. 创建一个监听器，绑定缓存对象，会将所有广播器广播的数据写入缓存；
        listener_ = std::make_shared<tf2_ros::TransformListener>(*buffer_, this);
        // 3-3. 编写一个定时器，循环实现转换。
        timer_ = this->create_wall_timer(1s, std::bind(&TFListener::on_timer, this));
    }
private:
    void on_timer() {
        //实现坐标系转换
        //geometry_msgs::msg::TransformStamped //返回值，新的坐标帧
        //lookupTransform(const std::string &target_frame, //新坐标帧的父坐标系
        //const std::string &source_frame, //新坐标帧的子坐标系
        //const tf2::TimePoint &time) //转换的时间点，一般设置为 tf2::TimePointZero，表示转换最新时刻的坐标帧
        // 当转换失败，会抛出异常，可以用 try-catch 捕获异常，打印异常信息。此处属于正常现象
        geometry_msgs::msg::TransformStamped ts;
        try {
            auto ts = buffer_->lookupTransform("camera", "laser", tf2::TimePointZero);
            RCLCPP_INFO(this->get_logger(),"------------转换完成的坐标帧信息------------");
            RCLCPP_INFO(this->get_logger(), "新坐标帧：父坐标系：%s, 子坐标系：%s, 偏移量：(%.2f, %.2f, %.2f)",
                        ts.header.frame_id.c_str(),
                        ts.child_frame_id.c_str(),
                        ts.transform.translation.x,
                        ts.transform.translation.y,
                        ts.transform.translation.z);
        } catch (const tf2::TransformException & e) {
            RCLCPP_INFO(this->get_logger(), "异常提示: %s", e.what());
        }
    }
    std::unique_ptr<tf2_ros::Buffer> buffer_;
    std::shared_ptr<tf2_ros::TransformListener> listener_;
    rclcpp::TimerBase::SharedPtr timer_;
};
int main(int argc, char const *argv[]) {
    // 2.初始化ROS2客户端;
    rclcpp::init(argc, argv);
    // 4.调用spin函数,传入节点对象指针;
    rclcpp::spin(std::make_shared<TFListener>());
    // 5.资源释放
    rclcpp::shutdown();
    return 0;
}
