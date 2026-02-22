# kuruma 模块文档

[根目录](../../../CLAUDE.md) > newznzc_ws > src > **kuruma**

---

## 变更日志 (Changelog)

### 2026-02-22 15:30:35
- 初始化模块文档

---

## 模块职责

`kuruma` 是机器人视觉感知与任务调度的核心功能包，负责：

1. **YOLO目标检测** - 集成YOLOv5模型，检测兵人目标
2. **视觉处理** - USB摄像头图像采集与处理
3. **目标跟踪** - 检测结果的后处理与目标定位
4. **导航任务调度** - 向导航系统发送目标点（sendgoal）
5. **主系统启动** - 提供完整系统的启动入口

---

## 入口与启动

### 主要节点

**1. CaseSoldier.py（YOLO检测）**
- **源文件**: `src/yolo/CaseSoldier.py`
- **功能**:
  - 加载训练好的兵人识别模型
  - 对图像进行目标检测
  - 输出检测结果（边界框、类别、置信度）
- **模型路径**:
  ```python
  model_path = "/home/mowen/1majiaqi_dir/src/send_yolo_pkg/src/yolo/yolov5/runs/train/soldier/weights/best.pt"
  ```

**2. sendgoal.py（导航目标发布）**
- **源文件**: `src/yolo/sendgoal.py`
- **功能**: 向 move_base 发送导航目标点

**3. point.py（目标点管理）**
- **源文件**: `scripts/point.py`
- **功能**: 管理和发布导航路径点

### 启动方式

```bash
# 启动完整系统（推荐）
roslaunch kuruma start.launch

# 单独启动摄像头
roslaunch kuruma usb_cam.launch
```

**start.launch 启动流程**：
1. 启动 roscore
2. 启动底盘控制节点（newt.py）
3. 启动USB摄像头
4. 启动导航系统（nav777.launch）
5. （可选）启动目标发送节点（sendgoal.py）

---

## 外部接口

### 订阅的话题

| 话题名 | 消息类型 | 作用 |
|--------|---------|------|
| `/usb_cam/image_raw` | `sensor_msgs/Image` | 接收摄像头原始图像 |
| `/move_base/status` | `actionlib_msgs/GoalStatusArray` | 监听导航任务状态 |

### 发布的话题

| 话题名 | 消息类型 | 作用 |
|--------|---------|------|
| `/move_base_simple/goal` | `geometry_msgs/PoseStamped` | 发布导航目标点 |

### Action接口

| Action服务器 | Action类型 | 作用 |
|-------------|-----------|------|
| `/move_base` | `move_base_msgs/MoveBaseAction` | 发送导航目标并监控执行状态 |

---

## 关键依赖和配置

### 依赖的ROS包

```xml
<build_depend>roscpp</build_depend>
<build_depend>rospy</build_depend>
<build_depend>geometry_msgs</build_depend>
<build_depend>move_base_msgs</build_depend>
<build_depend>std_msgs</build_depend>
```

### Python依赖

**YOLOv5依赖** (`src/yolo/yolov5-5.0/requirements.txt`):
```
torch>=1.7.0
opencv-python
numpy
matplotlib
PyYAML
tqdm
```

### 配置文件

**1. YOLO数据集配置**
- 文件: `src/yolo/data.yaml`
- 用途: 定义检测类别、数据集路径

**2. USB摄像头配置**
- Launch文件: `launch/usb_cam.launch`
- 参数: 分辨率、帧率、设备路径

**3. YOLO模型配置**
- 模型架构: `src/yolo/yolov5-5.0/models/yolov5s.yaml`
- 训练超参数: `src/yolo/yolov5-5.0/data/hyp.scratch.yaml`

---

## 数据模型

### 兵人检测结果格式

**CSV输出** (`predictions.csv`):
```
类别, 置信度, xmin, ymin, xmax, ymax
black_soldier, 0.85, 120, 80, 180, 200
red_soldier, 0.92, 300, 150, 360, 280
```

**检测类别**:
- `black_soldier` - 黑色兵人
- `red_soldier` - 红色兵人
- `blue_soldier` - 蓝色兵人

### 图像处理流程

```
摄像头采集 -> 图像预处理(resize到640x640) -> YOLO推理 ->
后处理(NMS) -> 结果输出 -> 绘制边界框 -> 保存/显示
```

### YOLO推理参数

```python
imgsize = (640, 640)      # 输入分辨率
conf_thres = 0.8          # 置信度阈值（较高，保证精度）
iou_thres = 0.45          # NMS的IoU阈值
device = "cpu"            # 推理设备（可改为"cuda:0"使用GPU）
```

---

## 测试和质量

### 测试数据

**测试图像路径**:
- 工作空间内: `src/yolo/data/` 下的 `p3_N*.jpg` 文件
- 比赛数据集: 位于根目录 `要求/2024睿抗智能侦察省赛测试数据集及上传要求/比赛测试集/第二部分、识别与测距/兵人识别/`

### 测试脚本

**检测测试**:
```python
# 在 CaseSoldier.py 中
from CaseSoldier import predict
result = predict("test_image.jpg")
```

**导航测试**:
```bash
# 发布测试目标点
rosrun kuruma sendgoal.py
```

### 性能指标

**检测性能**（基于提交代码的配置）:
- 置信度阈值: 0.8（高精度模式）
- 推理设备: CPU（实时性受限）
- 输入分辨率: 640×640

**优化建议**:
- 使用GPU推理可提升5-10倍速度
- 降低置信度阈值可提高召回率
- 使用 yolov5s 模型平衡速度与精度

---

## 常见问题 (FAQ)

### Q1: YOLO检测速度慢？
**问题**: CPU推理速度约1-2秒/帧

**解决方案**:
1. 启用GPU推理：
   ```python
   device = "cuda:0"  # 在 CaseSoldier.py 中修改
   ```
2. 降低输入分辨率：
   ```python
   imgsize = (416, 416)  # 降低至416×416
   ```
3. 使用更轻量级模型：
   - yolov5n (nano) - 最快
   - yolov5s (small) - 平衡

### Q2: 检测不到目标或误检？
**排查步骤**:
1. 检查置信度阈值（当前0.8较高）
2. 查看原始检测结果：
   ```bash
   # 结果保存在
   src/yolo/result/exp/predictions.csv
   ```
3. 确认模型路径是否正确
4. 检查测试图像与训练数据分布是否一致

### Q3: 摄像头无法启动？
**检查项**:
1. 设备节点：`ls /dev/video*`
2. 权限：`sudo chmod 666 /dev/video0`
3. 查看usb_cam日志：
   ```bash
   roslaunch kuruma usb_cam.launch
   ```

### Q4: 如何重新训练模型？
**训练脚本**:
```bash
cd src/yolo/yolov5-5.0
python train.py --data data.yaml --cfg models/yolov5s.yaml --weights '' --batch-size 16 --epochs 100
```

**数据集准备**:
- 需准备YOLO格式标注（每张图对应一个.txt标签文件）
- 修改 `data.yaml` 指定训练/验证集路径

---

## 相关文件列表

### 核心源码
- `src/yolo/CaseSoldier.py` - YOLO检测主程序
- `src/yolo/sendgoal.py` - 导航目标发送
- `scripts/point.py` - 目标点管理

### YOLO框架
- `src/yolo/yolov5-5.0/detect.py` - YOLOv5推理脚本
- `src/yolo/yolov5-5.0/train.py` - 训练脚本
- `src/yolo/yolov5-5.0/models/` - 模型架构定义

### 配置文件
- `src/yolo/data.yaml` - 数据集配置
- `launch/usb_cam.launch` - 摄像头启动配置
- `launch/start.launch` - 主系统启动配置

### 测试数据
- `src/yolo/data/p3_N*.jpg` - 测试图像（50+张）

### 训练输出
- `src/yolo/yolov5-5.0/runs/train/exp*/` - 训练记录
  - `weights/best.pt` - 最佳权重
  - `hyp.yaml` - 超参数记录
  - `results.png` - 训练曲线

---

**最后更新**: 2026-02-22 15:30:35
**维护者**: mowen@todo.todo
**状态**: 核心功能包（视觉检测）
