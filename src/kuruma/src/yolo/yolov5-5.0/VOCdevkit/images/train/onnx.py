import numpy as np
import cv2
import os
train_dataset_folder = 'D:/yolov5-5.0/yolov5-5.0/VOCdevkit/images/train'

# 存储训练数据集中所有图像的像素值
images = []

# 读取训练数据集中的图像
for filename in os.listdir(train_dataset_folder):
    image_path = os.path.join(train_dataset_folder, filename)
    img = cv2.imread(image_path)
    img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    images.append(img)

# 计算每个通道的均值和标准差
images = np.array(images, dtype=np.float32) / 255.0
mean = np.mean(images, axis=(0, 1, 2))
std = np.std(images, axis=(0, 1, 2))

print("均值：", mean)
print("标准差：", std)
