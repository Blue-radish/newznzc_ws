from detect import yolo

import rospy
import time
from geometry_msgs.msg import PoseStamped
from move_base_msgs.msg import MoveBaseActionResult
from geometry_msgs.msg import Quaternion
import argparse
from pathlib import Path
import math
import cv2
import torch
import torch.backends.cudnn as cudnn
from numpy import random

from models.experimental import attempt_load
from utils.datasets import LoadStreams, LoadImages
from utils.general import check_img_size, check_requirements, check_imshow, non_max_suppression, apply_classifier, \
    scale_coords, xyxy2xywh, strip_optimizer, set_logging, increment_path
from utils.plots import plot_one_box
from utils.torch_utils import select_device, load_classifier, time_synchronized

def calculate_orientation(current_x, current_y, target_x, target_y):
    dx = target_x - current_x
    dy = target_y - current_y
    
    yaw = math.atan2(dy, dx)
    
    orientation = Quaternion()
    orientation.x = 0
    orientation.y = 0
    orientation.z = math.sin(yaw / 2)
    orientation.w = math.cos(yaw / 2)
    
    return orientation

n=31

myposek=PoseStamped()
mypose = PoseStamped()
mypose.header.frame_id = 'map'
mypose.pose.position.x = 1.46476614475
mypose.pose.position.y = 0.00105792284012
mypose.pose.position.z = 0.0
mypose.pose.orientation = calculate_orientation(0, 0, mypose.pose.position.x, mypose.pose.position.y)

mypose1 = PoseStamped()
mypose1.header.frame_id = 'map'
mypose1.pose.position.x = 2.23585128784
mypose1.pose.position.y = -0.011735200882
mypose1.pose.position.z = 0.0
mypose1.pose.orientation = calculate_orientation(mypose.pose.position.x, mypose.pose.position.y, 
mypose1.pose.position.x, 
mypose1.pose.position.y)

ori1 = PoseStamped()
ori1.header.frame_id = "map"
ori1.pose.position = mypose.pose.position
ori1.pose.orientation = mypose1.pose.orientation

mypose2 = PoseStamped()
mypose2.header.frame_id = 'map'
mypose2.pose.position.x = 2.97853088379
mypose2.pose.position.y = 0.00407862663269
mypose2.pose.position.z = 0.0
mypose2.pose.orientation = calculate_orientation(mypose1.pose.position.x, mypose1.pose.position.y, 
mypose2.pose.position.x, 
mypose2.pose.position.y)

ori2 = PoseStamped()
ori2.header.frame_id = "map"
ori2.pose.position = mypose1.pose.position
ori2.pose.orientation = mypose2.pose.orientation

mypose3 = PoseStamped()
mypose3.header.frame_id = 'map'
mypose3.pose.position.x = 2.85
mypose3.pose.position.y = 0.56
mypose3.pose.position.z = 0.0
mypose3.pose.orientation = calculate_orientation(mypose2.pose.position.x, mypose2.pose.position.y, 
mypose3.pose.position.x, 
mypose3.pose.position.y)

ori3 = PoseStamped()
ori3.header.frame_id = "map"
ori3.pose.position = mypose2.pose.position
ori3.pose.orientation = mypose3.pose.orientation

mypose4 = PoseStamped()
mypose4.header.frame_id = 'map'
mypose4.pose.position.x = 2.1
mypose4.pose.position.y = 0.606418967247
mypose4.pose.position.z = 0.0
mypose4.pose.orientation = calculate_orientation(mypose3.pose.position.x, mypose3.pose.position.y, 
mypose4.pose.position.x, 
mypose4.pose.position.y)

ori4 = PoseStamped()
ori4.header.frame_id = "map"
ori4.pose.position = mypose3.pose.position
ori4.pose.orientation = mypose4.pose.orientation

Z = PoseStamped()
Z.header.frame_id = 'map'
Z.pose.position.x = 2.1
Z.pose.position.y = 0.67
Z.pose.position.z = 0.0
Z.pose.orientation = calculate_orientation(mypose3.pose.position.x, mypose3.pose.position.y, 
Z.pose.position.x, 
Z.pose.position.y)

mypose5 = PoseStamped()
mypose5.header.frame_id = 'map'
mypose5.pose.position.x = 1.05
mypose5.pose.position.y = 0.606418967247
mypose5.pose.position.z = 0.0
mypose5.pose.orientation = calculate_orientation(mypose4.pose.position.x, mypose4.pose.position.y, 
mypose5.pose.position.x, 
mypose5.pose.position.y)

ori5 = PoseStamped()
ori5.header.frame_id = "map"
ori5.pose.position = mypose4.pose.position
ori5.pose.orientation = mypose5.pose.orientation

myposeA = PoseStamped()
myposeA.header.frame_id = 'map'
myposeA.pose.position.x = 2.1
myposeA.pose.position.y = 0.7
myposeA.pose.position.z = 0.0
myposeA.pose.orientation = calculate_orientation(mypose4.pose.position.x, mypose4.pose.position.y, 
myposeA.pose.position.x, 
myposeA.pose.position.y)

oriz = PoseStamped()
oriz.header.frame_id = "map"
oriz.pose.position = mypose3.pose.position
oriz.pose.orientation = Z.pose.orientation

oriA = PoseStamped()
oriA.header.frame_id = "map"
oriA.pose.position = mypose4.pose.position
oriA.pose.orientation = myposeA.pose.orientation

mypose6 = PoseStamped()
mypose6.header.frame_id = 'map'
mypose6.pose.position.x = 0.011330316066
mypose6.pose.position.y = 0.511503040791
mypose6.pose.position.z = 0.0
mypose6.pose.orientation = calculate_orientation(mypose5.pose.position.x, mypose5.pose.position.y, 
mypose6.pose.position.x, 
mypose6.pose.position.y)

ori6 = PoseStamped()
ori6.header.frame_id = "map"
ori6.pose.position = mypose5.pose.position
ori6.pose.orientation = mypose6.pose.orientation

myposeB =PoseStamped()
myposeB.header.frame_id = 'map'
myposeB.pose.position.x = 1.05
myposeB.pose.position.y =0.7
myposeB.pose.position.z = 0.0
myposeB.pose.orientation = calculate_orientation(mypose5.pose.position.x, mypose5.pose.position.y, 
myposeB.pose.position.x, 
myposeB.pose.position.y)

oriB = PoseStamped()
oriB.header.frame_id = "map"
oriB.pose.position = mypose5.pose.position
oriB.pose.orientation = myposeB.pose.orientation

mypose7 = PoseStamped()
mypose7.header.frame_id = 'map'
mypose7.pose.position.x = 0.251249313354
mypose7.pose.position.y = 1.80992937088
mypose7.pose.position.z = 0.0
mypose7.pose.orientation = calculate_orientation(mypose6.pose.position.x, mypose6.pose.position.y, 
mypose7.pose.position.x, 
mypose7.pose.position.y)

ori7 = PoseStamped()
ori7.header.frame_id = "map"
ori7.pose.position = mypose6.pose.position
ori7.pose.orientation = mypose7.pose.orientation

M = PoseStamped()
M.header.frame_id = 'map'
M.pose.position.x = 0.2
M.pose.position.y = 1.80992937088
M.pose.position.z = 0.0
M.pose.orientation = calculate_orientation(mypose6.pose.position.x, mypose6.pose.position.y, 
M.pose.position.x, 
M.pose.position.y)

orim = PoseStamped()
orim.header.frame_id = "map"
orim.pose.position = mypose6.pose.position
orim.pose.orientation = M.pose.orientation

mypose8 = PoseStamped()
mypose8.header.frame_id = 'map'
mypose8.pose.position.x = 1.0581157589
mypose8.pose.position.y = 1.98267364502
mypose8.pose.position.z = 0.0
mypose8.pose.orientation = calculate_orientation(mypose7.pose.position.x, mypose7.pose.position.y, 
mypose8.pose.position.x, 
mypose8.pose.position.y)

U = PoseStamped()
U.header.frame_id = 'map'
U.pose.position.x = 1.3
U.pose.position.y = 2.74564886093
U.pose.position.z = 0.0
U.pose.orientation = calculate_orientation(mypose7.pose.position.x, mypose7.pose.position.y, 
U.pose.position.x, 
U.pose.position.y)

mypose8_9 = PoseStamped()
mypose8_9.header.frame_id = 'map'
mypose8_9.pose.position.x = 1.17
mypose8_9.pose.position.y = 2.74564886093
mypose8_9.pose.position.z = 0.0
mypose8_9.pose.orientation = calculate_orientation(mypose8.pose.position.x, mypose8.pose.position.y, 
mypose8_9.pose.position.x, 
mypose8_9.pose.position.y)

ori8_9 = PoseStamped()
ori8_9.header.frame_id = "map"
ori8_9.pose.position = mypose8.pose.position
ori8_9.pose.orientation = U.pose.orientation

ori8 = PoseStamped()
ori8.header.frame_id = "map"
ori8.pose.position = mypose7.pose.position
ori8.pose.orientation = mypose8.pose.orientation

oriu = PoseStamped()
oriu.header.frame_id = "map"
oriu.pose.position = mypose8.pose.position
oriu.pose.orientation = U.pose.orientation

mypose9 = PoseStamped()
mypose9.header.frame_id = 'map'
mypose9.pose.position.x = 2.28978965759
mypose9.pose.position.y = 2.15279211044
mypose9.pose.position.z = 0.0
mypose9.pose.orientation = calculate_orientation(mypose8.pose.position.x, mypose8.pose.position.y, 
mypose9.pose.position.x, 
mypose9.pose.position.y)

ori9 = PoseStamped()
ori9.header.frame_id = "map"
ori9.pose.position = mypose8.pose.position
ori9.pose.orientation = mypose9.pose.orientation

mypose10 = PoseStamped()
mypose10.header.frame_id = 'map'
mypose10.pose.position.x = 2.63483133316
mypose10.pose.position.y =  2       # 2.16157836914
mypose10.pose.position.z = 0.0
mypose10.pose.orientation = calculate_orientation(mypose9.pose.position.x, mypose9.pose.position.y, 
mypose10.pose.position.x,
mypose10.pose.position.y)

ori10 = PoseStamped()
ori10.header.frame_id = "map"
ori10.pose.position = mypose9.pose.position
ori10.pose.orientation = mypose10.pose.orientation

mypose11 = PoseStamped()
mypose11.header.frame_id = 'map'
mypose11.pose.position.x = 2.9504318428
mypose11.pose.position.y = 2.1904318428
mypose11.pose.position.z = 0.0
mypose11.pose.orientation = calculate_orientation(mypose10.pose.position.x, mypose10.pose.position.y, 
mypose11.pose.position.x, 
mypose11.pose.position.y)

ori11 = PoseStamped()
ori11.header.frame_id = "map"
ori11.pose.position = mypose10.pose.position
ori11.pose.orientation = mypose11.pose.orientation

Y = PoseStamped()
Y.header.frame_id = 'map'
Y.pose.position.x = 3.5
Y.pose.position.y = 3.1804318428
Y.pose.position.z = 0.0
Y.pose.orientation = calculate_orientation(mypose11.pose.position.x, mypose11.pose.position.y, 
Y.pose.position.x, 
Y.pose.position.y)

oriy = PoseStamped()
oriy.header.frame_id = "map"
oriy.pose.position = mypose11.pose.position
oriy.pose.orientation = Y.pose.orientation

mypose11_12 = PoseStamped()
mypose11_12.header.frame_id = 'map'
mypose11_12.pose.position.x =  2.96099233627
mypose11_12.pose.position.y = 3.1804318428
mypose11_12.pose.position.z = 0.0
mypose11_12.pose.orientation = calculate_orientation(mypose11.pose.position.x, mypose11.pose.position.y, 
mypose11_12.pose.position.x, 
mypose11_12.pose.position.y)

ori11_12 = PoseStamped()
ori11_12.header.frame_id = "map"
ori11_12.pose.position = mypose11.pose.position
ori11_12.pose.orientation = mypose11_12.pose.orientation

mypose12 = PoseStamped()
mypose12.header.frame_id = 'map'
mypose12.pose.position.x = 2.89854550362
mypose12.pose.position.y = 4.3452482605
mypose12.pose.position.z = 0.0
mypose12.pose.orientation = calculate_orientation(mypose11.pose.position.x, mypose11.pose.position.y, 
mypose12.pose.position.x, 
mypose12.pose.position.y)

X = PoseStamped()
X.header.frame_id = 'map'
X.pose.position.x = 2.12685632706
X.pose.position.y = 4.7
X.pose.position.z = 0.0
X.pose.orientation = calculate_orientation(mypose12.pose.position.x, mypose12.pose.position.y, 
X.pose.position.x, 
X.pose.position.y)

orix = PoseStamped()
orix.header.frame_id = "map"
orix.pose.position = mypose12.pose.position
orix.pose.orientation = X.pose.orientation

ori12 = PoseStamped()
ori12.header.frame_id = "map"
ori12.pose.position = mypose11_12.pose.position
ori12.pose.orientation = mypose12.pose.orientation


mypose13 = PoseStamped()
mypose13.header.frame_id = 'map'
mypose13.pose.position.x = 2.10685632706
mypose13.pose.position.y = 4.2472281456
mypose13.pose.position.z = 0.0
mypose13.pose.orientation = calculate_orientation(mypose12.pose.position.x, mypose12.pose.position.y, 
mypose13.pose.position.x, 
mypose13.pose.position.y)

ori13 = PoseStamped()
ori13.header.frame_id = "map"
ori13.pose.position = mypose12.pose.position
ori13.pose.orientation = mypose13.pose.orientation

mypose14 = PoseStamped()
mypose14.header.frame_id = 'map'
mypose14.pose.position.x = 1.0316690731
mypose14.pose.position.y = 4.26460216522
mypose14.pose.position.z = 0.0
mypose14.pose.orientation = calculate_orientation(mypose13.pose.position.x, mypose13.pose.position.y, 
mypose14.pose.position.x, 
mypose14.pose.position.y)

ori14 = PoseStamped()
ori14.header.frame_id = "map"
ori14.pose.position = mypose13.pose.position
ori14.pose.orientation = mypose14.pose.orientation

mypose15 = PoseStamped()
mypose15.header.frame_id = 'map'
mypose15.pose.position.x = 0.3
mypose15.pose.position.y = 4.30314826965
mypose15.pose.position.z = 0.0
mypose15.pose.orientation = calculate_orientation(mypose14.pose.position.x, mypose14.pose.position.y, 
mypose15.pose.position.x, 
mypose15.pose.position.y)

ori15 = PoseStamped()
ori15.header.frame_id = "map"
ori15.pose.position = mypose14.pose.position
ori15.pose.orientation = mypose15.pose.orientation

mypose15_16 = PoseStamped()
mypose15_16.header.frame_id = 'map'
mypose15_16.pose.position.x =-0.323239505291
mypose15_16.pose.position.y =  2.18801522255
mypose15_16.pose.position.z = 0.0
mypose15_16.pose.orientation = calculate_orientation(mypose15.pose.position.x, mypose15.pose.position.y, 
mypose15_16.pose.position.x, 
mypose15_16.pose.position.y)

mypose16 = PoseStamped()
mypose16.header.frame_id = 'map'
mypose16.pose.position.x = -0.333146870136
mypose16.pose.position.y = 0.173790097237
mypose16.pose.position.z = 0.0
mypose16.pose.orientation = calculate_orientation(mypose15.pose.position.x, mypose15.pose.position.y, 
mypose16.pose.position.x, 
mypose16.pose.position.y)

myposeC = PoseStamped()
myposeC.header.frame_id = 'map'
myposeC.pose.position.x =2.10685632706
myposeC.pose.position.y = 4.1
myposeC.pose.position.z = 0.0
myposeC.pose.orientation = calculate_orientation(mypose13.pose.position.x, mypose13.pose.position.y, 
myposeC.pose.position.x, 
myposeC.pose.position.y)

oriC = PoseStamped()
oriC.header.frame_id = "map"
oriC.pose.position = mypose13.pose.position
oriC.pose.orientation = myposeC.pose.orientation

myposeD = PoseStamped()
myposeD.header.frame_id = 'map'
myposeD.pose.position.x = 1.0316690731
myposeD.pose.position.y = 4.1
myposeD.pose.position.z = 0.0
myposeD.pose.orientation = calculate_orientation(mypose14.pose.position.x, mypose14.pose.position.y, 
myposeD.pose.position.x, 
myposeD.pose.position.y)

oriD = PoseStamped()
oriD.header.frame_id = "map"
oriD.pose.position = mypose14.pose.position
oriD.pose.orientation = myposeD.pose.orientation


def pose_callback(msg):
    global turtle_vel_pub
    global n
    if msg.status.status == 3: 
        print(n)
        n=n+1
        if n==1:
            turtle_vel_pub.publish(mypose1)
            # time.sleep(1)
        if n==2:
            turtle_vel_pub.publish(mypose2) 
            # time.sleep(1)
        if n==3:
            turtle_vel_pub.publish(mypose3) 
            # time.sleep(1)
        if n==4:
            turtle_vel_pub.publish(oriz)
            time.sleep(1)
        if n==5:
            turtle_vel_pub.publish(mypose4) 
            time.sleep(1)
        if n==6:
            turtle_vel_pub.publish(oriA) 
            time.sleep(1)
        if n==7:
            yolo.detect(name='A', opt=opt)
            # time.sleep(1)
            turtle_vel_pub.publish(ori5) 
            time.sleep(1)
        if n==8:
            turtle_vel_pub.publish(mypose5) 
            time.sleep(1)
        if n==9:
            turtle_vel_pub.publish(oriB) 
            time.sleep(1)
        if n==10:
            yolo.detect(name='B', opt=opt)
            # time.sleep(1)
            turtle_vel_pub.publish(ori6) 
            time.sleep(1)
        if n==11:
            turtle_vel_pub.publish(mypose6) 
            time.sleep(1)
        if n==12:
            turtle_vel_pub.publish(ori7) 
            time.sleep(1)
        if n==13:
            turtle_vel_pub.publish(mypose7) 
            time.sleep(1)
        if n==14:
            turtle_vel_pub.publish(mypose8) 
            time.sleep(1)
        if n==15:
            turtle_vel_pub.publish(oriu)
            time.sleep(1)
        if n==16:
            turtle_vel_pub.publish(mypose8_9)
            time.sleep(1)
        if n==17:
            turtle_vel_pub.publish(mypose9) 
            time.sleep(1)
        if n==18:
            turtle_vel_pub.publish(ori10) 
            time.sleep(1)
        if n==19:
            turtle_vel_pub.publish(mypose11) 
            time.sleep(1)
        if n==20:
            turtle_vel_pub.publish(oriy) 
            # time.sleep(1)
        if n==21:
            turtle_vel_pub.publish(mypose11_12) 
            time.sleep(1)
        if n==22:
            turtle_vel_pub.publish(ori12) 
            time.sleep(1)
        if n==23:
            turtle_vel_pub.publish(mypose12) 
            time.sleep(1)
        if n==24:
            turtle_vel_pub.publish(orix) 
            # time.sleep(1)
        if n==25:
            turtle_vel_pub.publish(mypose13) 
            time.sleep(1)
        if n==26:
            turtle_vel_pub.publish(oriC) 
            time.sleep(1)
        if n==27:
            yolo.detect(name='C', opt=opt)
            # time.sleep(1)
            turtle_vel_pub.publish(ori14) 
            time.sleep(1)
        if n==28:
            turtle_vel_pub.publish(mypose14) 
            time.sleep(1)
        if n==29:
            turtle_vel_pub.publish(oriD) 
            time.sleep(1)
        if n==30:
            yolo.detect(name='D', opt=opt)
            time.sleep(1)
            turtle_vel_pub.publish(ori15) 
            time.sleep(1)
        if n==31:
            turtle_vel_pub.publish(mypose15) 
            time.sleep(1)
        if n==32:
            turtle_vel_pub.publish(mypose15_16) 
            time.sleep(1)
        if n==33:
            turtle_vel_pub.publish(mypose16) 
            time.sleep(1)
            imA = cv2.imread("/home/mowen/newznzc_ws/src/kuruma/src/yolo/yolov5-5.0/res/A.jpg")
            imB = cv2.imread("/home/mowen/newznzc_ws/src/kuruma/src/yolo/yolov5-5.0/res/B.jpg")
            imC = cv2.imread("/home/mowen/newznzc_ws/src/kuruma/src/yolo/yolov5-5.0/res/C.jpg")
            imD = cv2.imread("/home/mowen/newznzc_ws/src/kuruma/src/yolo/yolov5-5.0/res/D.jpg")
            cv2.imshow("A",imA)
            cv2.imshow("B",imB)
            cv2.imshow("C",imC)
            cv2.imshow("D",imD)
            while True:
                if cv2.waitKey(1) & 0xFF == ord('q'):
                    break

            cv2.destroyAllWindows()
       




if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--weights', nargs='+', type=str, default='/home/mowen/newznzc_ws/src/kuruma/src/yolo/yolov5-5.0/weights/best.pt', help='model.pt path(s)')  # 加载初始化参数
    parser.add_argument('--source', type=str, default='/home/mowen/newznzc_ws/src/kuruma/src/yolo/yolov5-5.0/detect/', help='source')  # 验证集位置
    parser.add_argument('--img-size', type=int, default=640, help='inference size (pixels)') # 图片大小
    parser.add_argument('--conf-thres', type=float, default=0.75, help='object confidence threshold') # 设置置信度大于多少算有效
    parser.add_argument('--iou-thres', type=float, default=0.75, help='IOU threshold for NMS')
    parser.add_argument('--device', default='cpu', help='cuda device, i.e. 0 or 0,1,2,3 or cpu')
    parser.add_argument('--view-img', action='store_true', help='display results', default=True)
    parser.add_argument('--save-txt', action='store_true', help='save results to *.txt')
    parser.add_argument('--save-conf', action='store_true', help='save confidences in --save-txt labels')
    parser.add_argument('--nosave', action='store_true', help='do not save images/videos')
    parser.add_argument('--classes', nargs='+', type=int, help='filter by class: --class 0, or --class 0 2 3')
    parser.add_argument('--agnostic-nms', action='store_true', help='class-agnostic NMS')
    parser.add_argument('--augment', action='store_true', help='augmented inference')
    parser.add_argument('--update', action='store_true', help='update all models',default=False)
    parser.add_argument('--project', default='runs/detect', help='save results to project/name')
    parser.add_argument('--name', default='exp', help='save results to project/name')
    parser.add_argument('--exist-ok', action='store_true', help='existing project/name ok, do not increment')
    opt = parser.parse_args()
    #print(11111111111111111111111)
    print(opt)
    check_requirements(exclude=('pycocotools', 'thop'))
    rospy.init_node('pubpose')
    global turtle_vel_pub
    turtle_vel_pub = rospy.Publisher('move_base_simple/goal', PoseStamped, queue_size=1)
    turtle_vel_pub.publish(myposek) 
    time.sleep(1)
    goal_status_sub = rospy.Subscriber('/move_base/result', MoveBaseActionResult, pose_callback)
    turtle_vel_pub.publish(mypose15_16) 
    time.sleep(1)



    rospy.spin()
