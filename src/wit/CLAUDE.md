# wit 模块文档

[根目录](../../../CLAUDE.md) > newznzc_ws > src > **wit**

---

## 变更日志 (Changelog)

### 2026-02-22 15:30:35
- 初始化模块文档

---

## 模块职责

`wit` 是维特智能（WitMotion）IMU惯性测量单元的ROS驱动功能包，负责：

1. **IMU数据采集** - 通过串口/CAN总线读取IMU传感器数据
2. **数据发布** - 发布 `/imu` 话题（加速度、角速度、姿态角）
3. **3D可视化** - 提供IMU姿态的3D可视化界面
4. **传感器校准** - 提供IMU校准工具和脚本

---

## 入口与启动

### 主要节点

**1. wit_normal_ros.py（标准串口模式）**
- **源文件**: `scripts/wit_normal_ros.py`
- **通信方式**: 标准串口（UART）
- **波特率**: 通常为9600或115200
- **功能**: 读取IMU数据并发布ROS话题

**2. wit_modbus_ros.py（Modbus协议模式）**
- **源文件**: `scripts/wit_modbus_ros.py`
- **通信方式**: Modbus RTU协议
- **用途**: 适用于支持Modbus的IMU传感器

**3. wit_can_ros.py（CAN总线模式）**
- **源文件**: `scripts/wit_can_ros.py`
- **通信方式**: CAN总线
- **用途**: 高速实时数据传输

**4. display_3D_visualization.py（3D可视化）**
- **源文件**: `scripts/display_3D_visualization.py`
- **功能**: 实时显示IMU的三维姿态
- **依赖**: PyOpenGL、pygame

### 启动方式

```bash
# 启动标准IMU节点
roslaunch wit wit_imu.launch

# 启动带RViz可视化的IMU
roslaunch wit rviz_and_imu.launch

# 启动3D姿态显示
roslaunch wit display_and_imu.launch
```

---

## 外部接口

### 发布的话题

| 话题名 | 消息类型 | 作用 |
|--------|---------|------|
| `/imu` | `sensor_msgs/Imu` | IMU原始数据（加速度、角速度、姿态四元数） |
| `/imu/rpy` | `geometry_msgs/Vector3` | 欧拉角（Roll-Pitch-Yaw） |
| `/imu/mag` | `sensor_msgs/MagneticField` | 磁力计数据 |

### 消息格式

**Imu消息结构**:
```python
header:
  stamp: 时间戳
  frame_id: "imu_link"
orientation:          # 姿态四元数
  x, y, z, w
angular_velocity:     # 角速度（rad/s）
  x, y, z
linear_acceleration:  # 线加速度（m/s²）
  x, y, z
```

---

## 关键依赖和配置

### 依赖的ROS包

```xml
<build_depend>roscpp</build_depend>
<build_depend>rospy</build_depend>
<build_depend>std_msgs</build_depend>
<build_depend>sensor_msgs</build_depend>
```

### Python依赖

**串口通信**:
```bash
pip install pyserial
```

**3D可视化**:
```bash
pip install pyopengl pygame
```

### 配置参数

**串口配置**（在launch文件或脚本中设置）:
- 设备路径: `/dev/ttyUSB0` 或 `/dev/ttyUSB1`
- 波特率: 9600 / 115200 / 230400
- 数据位: 8
- 停止位: 1
- 校验位: None

**坐标系配置**:
- IMU坐标系通常为 ENU（东-北-天）
- 需要确认与机器人坐标系的对齐关系

---

## 数据模型

### IMU数据流

```
IMU传感器 -> 串口/CAN -> wit_*_ros.py -> /imu话题 ->
    ├─> robot_localization（融合定位）
    ├─> AMCL（姿态校正）
    └─> 显示/记录
```

### 姿态表示

**欧拉角（RPY）**:
- Roll（横滚）: 绕X轴旋转
- Pitch（俯仰）: 绕Y轴旋转
- Yaw（偏航）: 绕Z轴旋转

**四元数（Quaternion）**:
- 避免万向锁问题
- ROS标准姿态表示方式

### 数据转换

```python
# scripts/convert.py 提供转换工具
# 四元数 -> 欧拉角
rpy = quaternion_to_euler(q.x, q.y, q.z, q.w)

# 欧拉角 -> 四元数
q = euler_to_quaternion(roll, pitch, yaw)
```

---

## 测试和质量

### 测试工具

**1. IMU数据查看**
```bash
# 查看原始IMU数据
rostopic echo /imu

# 查看欧拉角
rostopic echo /imu/rpy
```

**2. 校准脚本**
```bash
# 运行校准程序
rosrun wit wit_imu_ctrl.py
```

**3. 频率检测**
```bash
# 检查IMU发布频率
rostopic hz /imu
# 预期：50-200 Hz
```

### Demo程序

**GUI调试工具**（无需ROS）:
- `demo/wit_normal_ui.py` - 标准串口模式GUI
- `demo/wit_modbus_ui.py` - Modbus模式GUI

**启动方式**:
```bash
cd demo
python wit_normal_ui.py
```

---

## 常见问题 (FAQ)

### Q1: IMU无数据输出？
**排查步骤**:
1. 检查串口连接：
   ```bash
   ls /dev/ttyUSB*
   dmesg | grep ttyUSB
   ```
2. 检查串口权限：
   ```bash
   sudo chmod 666 /dev/ttyUSB0
   # 或加入dialout组
   sudo usermod -a -G dialout $USER
   ```
3. 确认波特率与传感器匹配
4. 查看节点日志：
   ```bash
   rosrun wit wit_normal_ros.py
   ```

### Q2: IMU数据漂移严重？
**可能原因**:
- 温度变化导致的零点漂移
- 磁场干扰（磁力计漂移）
- 未进行校准

**解决方案**:
1. 运行校准程序（静止校准）
2. 避免靠近强磁场环境
3. 使用陀螺仪数据融合算法

### Q3: 姿态角跳变？
**原因**: 欧拉角在±180°附近跳变

**解决方案**: 使用四元数表示姿态，避免欧拉角的不连续性

### Q4: 如何调整IMU坐标系？
修改 `wit_normal_ros.py` 中的坐标转换部分：
```python
# 例如交换X和Y轴
imu_msg.linear_acceleration.x = raw_data.ay
imu_msg.linear_acceleration.y = raw_data.ax
```

---

## 相关文件列表

### 核心驱动脚本
- `scripts/wit_normal_ros.py` - 标准串口ROS节点
- `scripts/wit_modbus_ros.py` - Modbus协议ROS节点
- `scripts/wit_can_ros.py` - CAN总线ROS节点
- `scripts/wit_hcan_ros.py` - 高速CAN节点
- `scripts/wit_hmodbus_ros.py` - 高速Modbus节点

### 工具脚本
- `scripts/get_imu_rpy.py` - 获取并打印IMU欧拉角
- `scripts/convert.py` - 姿态表示转换工具
- `scripts/wit_imu_ctrl.py` - IMU控制与配置工具
- `scripts/display_3D_visualization.py` - 3D姿态可视化

### Demo程序
- `demo/wit_normal.py` - 标准模式命令行demo
- `demo/wit_normal_ui.py` - 标准模式GUI demo
- `demo/wit_modbus.py` - Modbus模式命令行demo
- `demo/wit_modbus_ui.py` - Modbus模式GUI demo

### Launch文件
- `launch/wit_imu.launch` - 基础IMU启动
- `launch/rviz_and_imu.launch` - IMU + RViz可视化
- `launch/display_and_imu.launch` - IMU + 3D显示

### 文档
- `使用说明.md` - 中文使用指南
- `package.xml` - ROS包描述
- `CMakeLists.txt` - 构建脚本

---

**最后更新**: 2026-02-22 15:30:35
**维护者**: kevin@wit-motion.com
**官网**: http://www.wit-motion.cn
**状态**: 传感器驱动包
