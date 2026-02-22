# nav_demo 模块文档

[根目录](../../../CLAUDE.md) > newznzc_ws > src > **nav_demo**

---

## 变更日志 (Changelog)

### 2026-02-22 15:30:35
- 初始化模块文档

---

## 模块职责

`nav_demo` 是机器人导航系统的演示与配置功能包，负责：

1. **AMCL定位** - 基于粒子滤波的自适应蒙特卡洛定位
2. **路径规划** - 使用 move_base + DWA 进行全局和局部路径规划
3. **地图服务** - 加载和管理已保存的地图
4. **导航参数调优** - 提供导航相关的参数配置

---

## 入口与启动

### 主要Launch文件

**1. nav04_amcl.launch（AMCL定位）**
- **功能**: 启动AMCL定位节点
- **用途**: 在已知地图上进行机器人定位
- **启动方式**:
  ```bash
  roslaunch nav_demo nav04_amcl.launch
  ```

**2. nav05_path_dwa.launch（路径规划）**
- **功能**: 启动 move_base 进行路径规划
- **算法**: DWA（Dynamic Window Approach）局部规划器
- **启动方式**:
  ```bash
  roslaunch nav_demo nav05_path_dwa.launch
  ```

**3. nav02_map_save.launch（地图保存）**
- **功能**: 保存当前Gmapping构建的地图
- **输出**: 地图文件（.pgm + .yaml）
- **启动方式**:
  ```bash
  roslaunch nav_demo nav02_map_save.launch
  ```

**4. nav03_map_server.launch（地图加载）**
- **功能**: 启动 map_server，加载已保存的地图
- **地图路径**: `map/mymap20240813.yaml`

**5. nav777.launch（完整导航系统）**
- **功能**: 集成定位、规划、地图服务的完整导航系统
- **包含**: AMCL + move_base + map_server

---

## 外部接口

### 订阅的话题

| 话题名 | 消息类型 | 作用 |
|--------|---------|------|
| `/scan` | `sensor_msgs/LaserScan` | 激光雷达数据（用于AMCL定位） |
| `/odom` | `nav_msgs/Odometry` | 里程计数据（用于运动模型） |
| `/move_base_simple/goal` | `geometry_msgs/PoseStamped` | 简单导航目标 |

### 发布的话题

| 话题名 | 消息类型 | 作用 |
|--------|---------|------|
| `/cmd_vel` | `geometry_msgs/Twist` | 导航控制指令（发给底盘） |
| `/move_base/global_costmap/costmap` | `nav_msgs/OccupancyGrid` | 全局代价地图 |
| `/move_base/local_costmap/costmap` | `nav_msgs/OccupancyGrid` | 局部代价地图 |
| `/move_base/DWAPlannerROS/global_plan` | `nav_msgs/Path` | 全局路径 |
| `/move_base/DWAPlannerROS/local_plan` | `nav_msgs/Path` | 局部路径 |
| `/amcl_pose` | `geometry_msgs/PoseWithCovarianceStamped` | AMCL估计的机器人位姿 |

### Action服务器

| Action名称 | Action类型 | 作用 |
|-----------|-----------|------|
| `/move_base` | `move_base_msgs/MoveBaseAction` | 接收导航目标并执行 |

---

## 关键依赖和配置

### 依赖的ROS包

```xml
<build_depend>amcl</build_depend>
<build_depend>gmapping</build_depend>
<build_depend>map_server</build_depend>
<build_depend>move_base</build_depend>
```

### 配置文件

**1. 地图文件**
- `map/mymap20240813.yaml` - 地图元数据
- `map/mymap20240813.pgm` - 地图栅格图像
- 分辨率、原点位置等参数在yaml中定义

**2. IMU测试配置**
- `config/imu_ceshi.yaml` - IMU相关的测试参数

### 重要参数

**AMCL参数**（通常在launch文件中配置）:
- `min_particles`: 最小粒子数（建议500）
- `max_particles`: 最大粒子数（建议5000）
- `update_min_d`: 最小平移触发更新（0.1m）
- `update_min_a`: 最小旋转触发更新（0.2rad）

**DWA规划器参数**:
- `max_vel_x`: 最大线速度
- `min_vel_x`: 最小线速度
- `max_rot_vel`: 最大角速度
- `acc_lim_x`: 线加速度限制
- `acc_lim_theta`: 角加速度限制

---

## 数据模型

### 地图数据格式

**YAML元数据**:
```yaml
image: mymap20240813.pgm
resolution: 0.05          # 地图分辨率（米/像素）
origin: [-10.0, -10.0, 0.0]  # 地图原点在世界坐标系中的位置
occupied_thresh: 0.65     # 占用阈值
free_thresh: 0.196        # 空闲阈值
negate: 0
```

### 坐标系关系

```
map -> odom -> base_link -> laser
  |      |
AMCL    底盘里程计
定位
```

- `map`: 全局静态坐标系
- `odom`: 里程计坐标系（连续但会漂移）
- `base_link`: 机器人本体坐标系
- `laser`: 激光雷达坐标系

---

## 测试和质量

### 导航测试流程

**1. 地图构建测试**
```bash
# 启动建图
roslaunch car_bringup gmapping.launch

# 手动控制机器人移动
roslaunch mbot_teleop mbot_teleop.launch

# 保存地图
roslaunch nav_demo nav02_map_save.launch
```

**2. 定位测试**
```bash
# 启动AMCL定位
roslaunch nav_demo nav04_amcl.launch

# 在RViz中设置初始位姿（2D Pose Estimate）
# 观察粒子云是否收敛
```

**3. 导航测试**
```bash
# 启动完整导航
roslaunch nav_demo nav777.launch

# 在RViz中发送目标点（2D Nav Goal）
# 观察机器人是否正确规划并执行路径
```

### 调试工具

**RViz可视化**:
- 显示地图：`/map`
- 显示激光：`/scan`
- 显示路径：`/move_base/global_plan`, `/move_base/local_plan`
- 显示代价地图：`/move_base/global_costmap/costmap`

**命令行工具**:
```bash
# 查看TF树
rosrun tf view_frames

# 查看导航状态
rostopic echo /move_base/status

# 手动发送目标点
rostopic pub /move_base_simple/goal geometry_msgs/PoseStamped ...
```

---

## 常见问题 (FAQ)

### Q1: AMCL定位不准确或粒子云不收敛？
**可能原因**:
- 初始位姿设置不准确
- 粒子数太少
- 激光雷达数据质量差

**解决方案**:
1. 在RViz中准确设置初始位姿（2D Pose Estimate）
2. 增加粒子数（修改 `max_particles`）
3. 检查激光雷达数据：`rostopic echo /scan`

### Q2: move_base规划失败或路径异常？
**排查步骤**:
1. 检查代价地图是否正确：
   ```bash
   rosrun map_server map_saver -f test_costmap map:=/move_base/global_costmap/costmap
   ```
2. 查看是否有动态障碍物干扰
3. 调整DWA参数（速度、加速度限制）
4. 确认目标点是否在可达区域

### Q3: 机器人导航时震荡或不稳定？
**调优建议**:
- 降低 `max_vel_x` 和 `max_rot_vel`
- 增加 `path_distance_bias`（偏向跟随全局路径）
- 减小 `occdist_scale`（降低对障碍物的敏感度）

### Q4: 如何更换地图？
修改 `nav03_map_server.launch` 中的地图路径：
```xml
<arg name="map_file" default="$(find nav_demo)/map/your_new_map.yaml"/>
```

---

## 相关文件列表

### Launch文件
- `launch/nav02_map_save.launch` - 地图保存
- `launch/nav03_map_server.launch` - 地图加载
- `launch/nav04_amcl.launch` - AMCL定位
- `launch/nav05_path_dwa.launch` - DWA路径规划
- `launch/nav06_test.launch` - 导航测试
- `launch/nav07_test_camera.launch` - 摄像头导航测试
- `launch/nav777.launch` - 完整导航系统

### 地图文件
- `map/mymap20240813.yaml` - 地图元数据
- `map/mymap20240813.pgm` - 地图图像

### 配置文件
- `config/imu_ceshi.yaml` - IMU测试配置
- `package.xml` - ROS包描述
- `CMakeLists.txt` - 构建脚本

---

**最后更新**: 2026-02-22 15:30:35
**维护者**: ha@todo.todo
**状态**: 核心功能包（导航系统）
