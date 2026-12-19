# ROS2 Plumbing 练习工作空间
基于 ROS2 Humble + Ubuntu 22.04 的基础通信与 TF 坐标变换练习代码，包含 C++ 与 Python 双版本实现。

## 环境依赖
- Ubuntu 22.04 / WSL2 Ubuntu 22.04
- ROS2 Humble Hawksbill
- colcon 构建工具

## 功能包列表
### C++ 系列
- `cpp01_topic`：话题通信发布订阅
- `cpp02_service`：服务通信
- `cpp03_action`：动作通信
- `cpp04_param`：参数服务
- `cpp05_tf_broadcaster`：TF 坐标广播（静态/动态/点坐标）
- `cpp06_tf_listener`：TF 坐标监听与消息过滤器
- `cpp07_exercise`：综合练习

### Python 系列
- `py01_topic`：话题通信发布订阅
- `py02_service`：服务通信
- `py03_action`：动作通信
- `py04_param`：参数服务
- `py05_tf_broadcaster`：TF 坐标广播（静态/动态/点坐标）
- `py06_tf_listener`：TF 坐标监听

## 编译运行
1. 进入工作空间根目录
2. 编译：`colcon build`
3. 刷新环境：`source install/setup.bash`
4. 运行示例：`ros2 run cpp05_tf_broadcaster demo02_dynamic_tf_broadcaster`