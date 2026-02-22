# car_bringup 模块文档

[根目录](../../../CLAUDE.md) > newznzc_ws > src > **car_bringup**

---

## 变更日志 (Changelog)

### 2026-02-22 15:30:35
- 初始化模块文档

---

## 模块职责

`car_bringup` 是机器人底盘控制的核心功能包，负责：

1. **底盘驱动控制** - 接收 `cmd_vel` 指令，通过串口发送给底层控制器
2. **里程计发布** - 计算并发布 `/odom` 话题，提供机器人位姿估计
3. **TF坐标变换** - 发布 `odom->base_link` 坐标变换
4. **串口通信** - 与底层STM32控制板通信，发送运动指令、接收编码器数据
5. **Gmapping建图启动** - 集成激光SLAM建图功能

---

## 入口与启动

### 主要节点

**1. base_node（C++节点）**
- **源文件**: `src/base_node.cpp`
- **主类**: `RobotBase`（定义在 `src/base.cpp`）
- **功能**:
  - 订阅 `/cmd_vel` 话题
  - 发布 `/odom` 里程计
  - 串口通信与底层控制板交互

**2. newt.py（Python节点）**
- **源文件**: `scripts/newt.py`
- **功能**:
  - 订阅 `/cmd_vel` 话题
  - 将速度指令转换为十六进制协议
  - 通过串口发送给底盘控制器

### 启动方式

```bash
# 启动建图模式（包含底盘+激光雷达+Gmapping）
roslaunch car_bringup gmapping.launch

# 或通过主程序启动（包含在 kuruma/launch/start.launch 中）
roslaunch kuruma start.launch
```

---

## 外部接口

### 订阅的话题

| 话题名 | 消息类型 | 作用 |
|--------|---------|------|
| `/cmd_vel` | `geometry_msgs/Twist` | 接收运动控制指令（线速度和角速度） |

### 发布的话题

| 话题名 | 消息类型 | 作用 |
|--------|---------|------|
| `/odom` | `nav_msgs/Odometry` | 发布机器人里程计信息 |
| `/tf` | `tf/tfMessage` | 发布 odom->base_link 坐标变换 |

### 服务
当前未提供服务接口

### TF树结构
```
odom
 └─ base_link
```

---

## 关键依赖和配置

### 依赖的ROS包

```xml
<build_depend>roscpp</build_depend>
<build_depend>rospy</build_depend>
<build_depend>geometry_msgs</build_depend>
<build_depend>nav_msgs</build_depend>
<build_depend>tf</build_depend>
<build_depend>dynamic_reconfigure</build_depend>
```

### 配置文件

**1. IMU校准参数**
- 文件: `param/imu_calib.yaml`
- 用途: IMU传感器的校准参数

**2. Launch配置**
- `launch/gmapping.launch` - 建图模式启动文件
  - 启动底盘节点（newt.py）
  - 启动激光雷达
  - 启动Gmapping SLAM节点
  - 可选：启动IMU节点

### 重要参数

**串口配置**（在 C++ 代码中硬编码）：
- 设备：通常为 `/dev/ttyUSB0` 或 `/dev/ttyUSB1`
- 波特率：需查看 `base.cpp` 确认（通常为115200）

**速度限制**（在代码中定义）：
- 最大线速度：待确认
- 最大角速度：待确认

---

## 数据模型

### 运动控制协议

`newt.py` 使用的串口通信协议格式：
```
帧头: 0xAA 0xBB
长度: 0x0A
命令: 0x12
类型: 0x02
数据: [X速度高字节][X速度低字节][Y速度高字节][Y速度低字节][角速度高字节][角速度低字节]
```

**数据编码**：
- 速度值 = 实际速度(m/s) × 1000
- 使用补码表示负数
- 16位有符号整数

### 里程计数据流

```
编码器读数 -> base.cpp解析 -> 位姿积分 -> /odom发布 -> TF变换
```

---

## 测试和质量

### 测试脚本

**校准脚本**:
- `scripts/.ipynb_checkpoints/calibrate_linear-checkpoint.py`
- 用途：校准底盘线性速度与编码器的对应关系

**测试节点**:
- `src/test.cpp` - 底盘功能测试程序

### 已知问题

1. **串口权限问题** - 需要将用户加入 dialout 组：
   ```bash
   sudo usermod -a -G dialout $USER
   ```

2. **速度响应延迟** - 串口通信有4ms延迟（time.sleep(0.0004)）

3. **编码版本冲突** - `newt.py` 使用 Python2 的 `.decode('hex')`，需确保运行环境

---

## 常见问题 (FAQ)

### Q1: 机器人不响应cmd_vel指令？
**排查步骤**：
1. 检查串口是否连接：`ls /dev/ttyUSB*`
2. 检查串口权限：`sudo chmod 666 /dev/ttyUSB0`
3. 查看节点是否运行：`rosnode list | grep base`
4. 监控cmd_vel话题：`rostopic echo /cmd_vel`

### Q2: 里程计漂移严重？
**可能原因**：
- 地面打滑导致编码器读数不准
- IMU未校准
- 积分算法累积误差

**解决方案**：
- 运行校准脚本
- 融合IMU数据（robot_pose_ekf）
- 使用激光里程计（rf2o_laser_odometry）

### Q3: 如何调整底盘速度限制？
修改 `base.cpp` 中的速度限制参数，重新编译：
```bash
cd ~/newznzc_ws
catkin_make
```

---

## 相关文件列表

### 核心源码
- `src/base.cpp` - RobotBase类实现
- `src/base_node.cpp` - ROS节点入口
- `src/base copy.cpp` - 备份文件
- `scripts/newt.py` - Python串口控制节点

### 配置文件
- `param/imu_calib.yaml` - IMU校准参数
- `launch/gmapping.launch` - 建图启动文件

### 辅助脚本
- `scripts/pubpoint.py` - 发布目标点测试
- `scripts/pubv.py` - 发布速度指令测试

### 编译配置
- `CMakeLists.txt` - CMake构建脚本
- `package.xml` - ROS包描述文件

---

**最后更新**: 2026-02-22 15:30:35
**维护者**: ny@todo.todo
**状态**: 核心功能包
