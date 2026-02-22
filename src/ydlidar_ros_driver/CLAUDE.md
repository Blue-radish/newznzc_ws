# ydlidar_ros_driver 模块文档

[根目录](../../../CLAUDE.md) > newznzc_ws > src > **ydlidar_ros_driver**

---

## 变更日志 (Changelog)

### 2026-02-22 15:30:35
- 初始化模块文档

---

## 模块职责

`ydlidar_ros_driver` 是YDLIDAR激光雷达的ROS驱动功能包，负责：

1. **激光雷达数据采集** - 从YDLIDAR设备读取扫描数据
2. **数据发布** - 发布 `/scan` 话题（LaserScan消息）
3. **设备管理** - 管理雷达设备的启停和参数配置
4. **坐标系发布** - 发布激光雷达坐标系TF

---

## 入口与启动

### 主要节点

**ydlidar_ros_driver_node（C++节点）**
- **源文件**: `src/ydlidar_ros_driver.cpp`
- **功能**:
  - 初始化YDLIDAR设备
  - 读取激光扫描数据
  - 发布 `/scan` 话题
  - 发布TF变换（可选）

### 启动方式

```bash
# 启动YDLIDAR X2激光雷达
roslaunch ydlidar_ros_driver X2.launch
```

### 支持的型号

本驱动支持多种YDLIDAR型号：
- **X2/X2L** - 360°, 5m, 3000Hz
- **X4** - 360°, 10m, 5000Hz
- **G2/G4** - 360°, 12m/16m
- **G6** - 360°, 25m
- **TG系列** - 三角测距雷达

当前项目使用：**YDLIDAR X2**

---

## 外部接口

### 发布的话题

| 话题名 | 消息类型 | 作用 |
|--------|---------|------|
| `/scan` | `sensor_msgs/LaserScan` | 激光扫描数据 |

### LaserScan消息结构

```python
header:
  stamp: 时间戳
  frame_id: "laser"        # 激光坐标系
angle_min: -3.14159        # 最小扫描角度（rad）
angle_max: 3.14159         # 最大扫描角度（rad）
angle_increment: 0.0087    # 角度增量（rad）
time_increment: 0.0001     # 时间增量（s）
scan_time: 0.1             # 扫描周期（s）
range_min: 0.12            # 最小测量距离（m）
range_max: 10.0            # 最大测量距离（m）
ranges: [...]              # 距离数组（m）
intensities: [...]         # 强度数组（可选）
```

### TF发布

可选发布坐标变换：
```
base_link -> laser
```

---

## 关键依赖和配置

### 依赖的ROS包

```xml
<build_depend>roscpp</build_depend>
<build_depend>rospy</build_depend>
<build_depend>sensor_msgs</build_depend>
<build_depend>message_generation</build_depend>
<exec_depend>message_runtime</exec_depend>
```

### 系统依赖

**串口驱动**:
- Linux串口驱动（ttyUSB）
- 需要USB转串口驱动（通常自带）

**权限配置**:
```bash
# 添加用户到dialout组
sudo usermod -a -G dialout $USER
# 或直接修改权限
sudo chmod 666 /dev/ttyUSB0
```

### 配置参数（在launch文件中）

**X2.launch 参数示例**:
```xml
<param name="port" type="string" value="/dev/ttyUSB0"/>
<param name="baudrate" type="int" value="115200"/>
<param name="frame_id" type="string" value="laser"/>
<param name="low_exposure" type="bool" value="false"/>
<param name="resolution_fixed" type="bool" value="true"/>
<param name="auto_reconnect" type="bool" value="true"/>
<param name="reversion" type="bool" value="false"/>
<param name="angle_min" type="double" value="-180.0"/>
<param name="angle_max" type="double" value="180.0"/>
<param name="range_min" type="double" value="0.12"/>
<param name="range_max" type="double" value="10.0"/>
<param name="ignore_array" type="string" value=""/>
<param name="frequency" type="double" value="10.0"/>
```

**关键参数说明**:
- `port`: 串口设备路径
- `baudrate`: 波特率（X2默认115200）
- `frequency`: 扫描频率（Hz）
- `angle_min/max`: 有效扫描角度范围
- `range_min/max`: 有效测量距离范围
- `ignore_array`: 忽略的角度区间（用于遮挡物过滤）

---

## 数据模型

### 扫描数据流

```
YDLIDAR设备 -> USB串口 -> ydlidar_ros_driver.cpp ->
/scan话题 -> Gmapping/AMCL/障碍物检测
```

### 坐标系定义

```
        前方(0°)
           ↑
           |
  左(90°) ← + → 右(-90°)  [laser坐标系]
           |
           ↓
        后方(±180°)
```

**角度范围**:
- 逆时针为正
- 范围：-180° ~ +180°（-π ~ +π）

### 数据质量

**YDLIDAR X2技术参数**:
- 测距范围：0.12m - 10m
- 扫描频率：5-12 Hz（可调）
- 角分辨率：1° - 1.5°
- 测距精度：±2cm（典型值）
- 扫描速度：3000次/秒

---

## 测试和质量

### 测试方法

**1. 设备检测**
```bash
# 查看USB串口设备
ls /dev/ttyUSB*

# 查看设备信息
udevadm info /dev/ttyUSB0
```

**2. 数据查看**
```bash
# 查看激光数据
rostopic echo /scan

# 查看发布频率
rostopic hz /scan

# 查看数据点数
rostopic echo /scan | grep ranges
```

**3. RViz可视化**
```bash
rosrun rviz rviz
# 添加LaserScan显示，话题选择 /scan
```

### 性能监控

**检查项**:
- 扫描频率稳定性（应接近设定值）
- 数据点密度（360个点左右）
- 测距准确性（用已知距离物体验证）
- 延迟（time_increment应较小）

---

## 常见问题 (FAQ)

### Q1: 无法打开串口设备？
**错误信息**: `Failed to open /dev/ttyUSB0`

**解决方案**:
1. 检查设备是否连接：
   ```bash
   ls /dev/ttyUSB*
   ```
2. 检查权限：
   ```bash
   sudo chmod 666 /dev/ttyUSB0
   ```
3. 确认用户在dialout组：
   ```bash
   groups $USER
   # 如果没有，执行：
   sudo usermod -a -G dialout $USER
   # 重新登录生效
   ```

### Q2: 激光数据全是nan或inf？
**可能原因**:
- 雷达未正常旋转
- 电源供电不足
- 波特率设置错误

**排查步骤**:
1. 观察雷达是否旋转
2. 检查电源（5V，建议2A以上）
3. 确认波特率（X2为115200）

### Q3: 扫描频率不稳定？
**原因**:
- USB接口供电不足
- 系统负载过高
- 驱动参数配置问题

**解决方案**:
1. 使用有源USB Hub
2. 降低扫描频率参数
3. 关闭不必要的进程

### Q4: 如何过滤某个角度范围的数据？
使用 `ignore_array` 参数：
```xml
<!-- 忽略0°-30°和330°-360°的数据 -->
<param name="ignore_array" type="string" value="0,30,330,360"/>
```

### Q5: 如何调整扫描频率？
修改launch文件中的 `frequency` 参数：
```xml
<!-- 设置为8Hz -->
<param name="frequency" type="double" value="8.0"/>
```

---

## 相关文件列表

### 核心源码
- `src/ydlidar_ros_driver.cpp` - 驱动主程序

### Launch文件
- `launch/X2.launch` - YDLIDAR X2配置

### 文档
- `README.md` - 英文使用说明
- `details.md` - 详细技术文档
- `package.xml` - ROS包描述
- `CMakeLists.txt` - 构建脚本

---

## 技术支持

**官方网站**: https://www.ydlidar.com/
**GitHub**: https://github.com/YDLIDAR/ydlidar_ros_driver
**维护者**: EAIBOT Team (dev@eaibot.com)
**许可证**: MIT

---

**最后更新**: 2026-02-22 15:30:35
**状态**: 传感器驱动包（激光雷达）
