#!/usr/bin/env python
# -*- coding: utf-8 -*-

import rospy
import time
import math
from geometry_msgs.msg import PoseStamped
from move_base_msgs.msg import MoveBaseActionResult
from geometry_msgs.msg import Quaternion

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


n=0

myposek=PoseStamped()
mypose = PoseStamped()
mypose.header.frame_id = 'map'
mypose.pose.position.x = 0.9
mypose.pose.position.y = 0
mypose.pose.position.z = 0.0
mypose.pose.orientation = calculate_orientation(0, 0, mypose.pose.position.x, mypose.pose.position.y)

mypose1 = PoseStamped()
mypose1.header.frame_id = 'map'
mypose1.pose.position.x = 1.8
mypose1.pose.position.y = 0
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
mypose2.pose.position.x = 2.95
mypose2.pose.position.y = 0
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
mypose3.pose.position.x = 2.9
mypose3.pose.position.y = 0.58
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
mypose4.pose.position.y = 0.56
mypose4.pose.position.z = 0.0
mypose4.pose.orientation = calculate_orientation(mypose3.pose.position.x, mypose3.pose.position.y, 
mypose4.pose.position.x, 
mypose4.pose.position.y)

ori4 = PoseStamped()
ori4.header.frame_id = "map"
ori4.pose.position = mypose3.pose.position
ori4.pose.orientation = mypose4.pose.orientation

mypose5 = PoseStamped()
mypose5.header.frame_id = 'map'
mypose5.pose.position.x = 1.05
mypose5.pose.position.y = 0.54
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
myposeA.pose.position.y = 0.6
myposeA.pose.position.z = 0.0
myposeA.pose.orientation = calculate_orientation(mypose4.pose.position.x, mypose4.pose.position.y, 
myposeA.pose.position.x, 
myposeA.pose.position.y)

oriA = PoseStamped()
oriA.header.frame_id = "map"
oriA.pose.position = mypose4.pose.position
oriA.pose.orientation = myposeA.pose.orientation

mypose6 = PoseStamped()
mypose6.header.frame_id = 'map'
mypose6.pose.position.x = 0.03
mypose6.pose.position.y = 0.54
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
mypose7.pose.position.x = 0.3
mypose7.pose.position.y = 1.9
mypose7.pose.position.z = 0.0
mypose7.pose.orientation = calculate_orientation(mypose6.pose.position.x, mypose6.pose.position.y, 
mypose7.pose.position.x, 
mypose7.pose.position.y)

ori7 = PoseStamped()
ori7.header.frame_id = "map"
ori7.pose.position = mypose6.pose.position
ori7.pose.orientation = mypose7.pose.orientation

mypose8 = PoseStamped()
mypose8.header.frame_id = 'map'
mypose8.pose.position.x = 0.401192426682
mypose8.pose.position.y = 1.91270887852
mypose8.pose.position.z = 0.0
mypose8.pose.orientation = calculate_orientation(mypose7.pose.position.x, mypose7.pose.position.y, 
mypose8.pose.position.x, 
mypose8.pose.position.y)

ori8 = PoseStamped()
ori8.header.frame_id = "map"
ori8.pose.position = mypose7.pose.position
ori8.pose.orientation = mypose8.pose.orientation

mypose9 = PoseStamped()
mypose9.header.frame_id = 'map'
mypose9.pose.position.x = 0.924369513988
mypose9.pose.position.y = 2.00447511673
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
mypose10.pose.position.x = 0.989107728004
mypose10.pose.position.y = 2.35411763191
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
mypose11.pose.position.x = 1.06069850922
mypose11.pose.position.y = 2.85851144791
mypose11.pose.position.z = 0.0
mypose11.pose.orientation = calculate_orientation(mypose10.pose.position.x, mypose10.pose.position.y, 
mypose11.pose.position.x, 
mypose11.pose.position.y)

ori11 = PoseStamped()
ori11.header.frame_id = "map"
ori11.pose.position = mypose10.pose.position
ori11.pose.orientation = mypose11.pose.orientation

mypose12 = PoseStamped()
mypose12.header.frame_id = 'map'
mypose12.pose.position.x = 1.61408305168
mypose12.pose.position.y = 3.21149420738
mypose12.pose.position.z = 0.0
mypose12.pose.orientation = calculate_orientation(mypose11.pose.position.x, mypose11.pose.position.y, 
mypose12.pose.position.x, 
mypose12.pose.position.y)

ori12 = PoseStamped()
ori12.header.frame_id = "map"
ori12.pose.position = mypose11.pose.position
ori12.pose.orientation = mypose12.pose.orientation


mypose13 = PoseStamped()
mypose13.header.frame_id = 'map'
mypose13.pose.position.x = 2.00785446167
mypose13.pose.position.y = 3.01274704933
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
mypose14.pose.position.x = 2.25936174393
mypose14.pose.position.y = 2.72374129295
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
mypose15.pose.position.x = 2.28363823891
mypose15.pose.position.y = 2
mypose15.pose.position.z = 0.0
mypose15.pose.orientation = calculate_orientation(mypose14.pose.position.x, mypose14.pose.position.y, 
mypose15.pose.position.x, 
mypose15.pose.position.y)

ori15 = PoseStamped()
ori15.header.frame_id = "map"
ori15.pose.position = mypose14.pose.position
ori15.pose.orientation = mypose15.pose.orientation

mypose16 = PoseStamped()
mypose16.header.frame_id = 'map'
mypose16.pose.position.x = 3
mypose16.pose.position.y = 2
mypose16.pose.position.z = 0.0
mypose16.pose.orientation = calculate_orientation(mypose15.pose.position.x, mypose15.pose.position.y, 
mypose16.pose.position.x, 
mypose16.pose.position.y)

ori16 = PoseStamped()
ori16.header.frame_id = "map"
ori16.pose.position = mypose15.pose.position
ori16.pose.orientation = mypose16.pose.orientation

mypose17 = PoseStamped()
mypose17.header.frame_id = 'map'
mypose17.pose.position.x = 3
mypose17.pose.position.y = 3.40904521942
mypose17.pose.position.z = 0.0
mypose17.pose.orientation = calculate_orientation(mypose16.pose.position.x, mypose16.pose.position.y, 
mypose17.pose.position.x, 
mypose17.pose.position.y)

ori17 = PoseStamped()
ori17.header.frame_id = "map"
ori17.pose.position = mypose16.pose.position
ori17.pose.orientation = mypose17.pose.orientation

mypose18 = PoseStamped()
mypose18.header.frame_id = 'map'
mypose18.pose.position.x = 3
mypose18.pose.position.y = 4.36014986038
mypose18.pose.position.z = 0.0
mypose18.pose.orientation = calculate_orientation(mypose17.pose.position.x, mypose17.pose.position.y, 
mypose18.pose.position.x, 
mypose18.pose.position.y)

ori18 = PoseStamped()
ori18.header.frame_id = "map"
ori18.pose.position = mypose17.pose.position
ori18.pose.orientation = mypose18.pose.orientation

myposeC = PoseStamped()
myposeC.header.frame_id = 'map'
myposeC.pose.position.x = 2
myposeC.pose.position.y = 4
myposeC.pose.position.z = 0.0
myposeC.pose.orientation = calculate_orientation(mypose18.pose.position.x, mypose18.pose.position.y, 
myposeC.pose.position.x, 
myposeC.pose.position.y)

oriC = PoseStamped()
oriC.header.frame_id = "map"
oriC.pose.position = mypose18.pose.position
oriC.pose.orientation = myposeC.pose.orientation

mypose19 = PoseStamped()
mypose19.header.frame_id = 'map'
mypose19.pose.position.x = 2
mypose19.pose.position.y = 4.30717372894
mypose19.pose.position.z = 0.0
mypose19.pose.orientation = calculate_orientation(mypose18.pose.position.x, mypose18.pose.position.y, 
mypose19.pose.position.x, 
mypose19.pose.position.y)

ori19 = PoseStamped()
ori19.header.frame_id = "map"
ori19.pose.position = mypose18.pose.position
ori19.pose.orientation = mypose19.pose.orientation

myposeD = PoseStamped()
myposeD.header.frame_id = 'map'
myposeD.pose.position.x = 1.22449052334
myposeD.pose.position.y = 4
myposeD.pose.position.z = 0.0
myposeD.pose.orientation = calculate_orientation(mypose19.pose.position.x, mypose19.pose.position.y, 
myposeD.pose.position.x, 
myposeD.pose.position.y)

oriD = PoseStamped()
oriD.header.frame_id = "map"
oriD.pose.position = mypose19.pose.position
oriD.pose.orientation = myposeD.pose.orientation

mypose20 = PoseStamped()
mypose20.header.frame_id = 'map'
mypose20.pose.position.x = 1.22449052334
mypose20.pose.position.y = 4.32432222366
mypose20.pose.position.z = 0.0
mypose20.pose.orientation = calculate_orientation(mypose19.pose.position.x, mypose19.pose.position.y, 
mypose20.pose.position.x, 
mypose20.pose.position.y)

ori20 = PoseStamped()
ori20.header.frame_id = "map"
ori20.pose.position = mypose19.pose.position
ori20.pose.orientation = mypose20.pose.orientation

mypose21 = PoseStamped()
mypose21.header.frame_id = 'map'
mypose21.pose.position.x = 0.227013096213
mypose21.pose.position.y = 4.27915477753
mypose21.pose.position.z = 0.0
mypose21.pose.orientation = calculate_orientation(mypose20.pose.position.x, mypose20.pose.position.y, 
mypose21.pose.position.x, 
mypose21.pose.position.y)

ori21 = PoseStamped()
ori21.header.frame_id = "map"
ori21.pose.position = mypose20.pose.position
ori21.pose.orientation = mypose21.pose.orientation

mypose22 = PoseStamped()
mypose22.header.frame_id = 'map'
mypose22.pose.position.x = -0.400979042053
mypose22.pose.position.y = 4.22153663635
mypose22.pose.position.z = 0.0
mypose22.pose.orientation = calculate_orientation(mypose21.pose.position.x, mypose21.pose.position.y, 
mypose22.pose.position.x, 
mypose22.pose.position.y)

ori22 = PoseStamped()
ori22.header.frame_id = "map"
ori22.pose.position = mypose21.pose.position
ori22.pose.orientation = mypose22.pose.orientation

mypose23 = PoseStamped()
mypose23.header.frame_id = 'map'
mypose23.pose.position.x = -0.359797090292
mypose23.pose.position.y = 2.17337560654
mypose23.pose.position.z = 0.0
mypose23.pose.orientation = calculate_orientation(mypose22.pose.position.x, mypose22.pose.position.y, 
mypose23.pose.position.x, 
mypose23.pose.position.y)

ori23 = PoseStamped()
ori23.header.frame_id = "map"
ori23.pose.position = mypose22.pose.position
ori23.pose.orientation = mypose23.pose.orientation

mypose24 = PoseStamped()
mypose24.header.frame_id = 'map'
mypose24.pose.position.x = -0.438764929771
mypose24.pose.position.y = 1.03334927559
mypose24.pose.position.z = 0.0
mypose24.pose.orientation = calculate_orientation(mypose23.pose.position.x, mypose23.pose.position.y, 
mypose24.pose.position.x, 
mypose24.pose.position.y)

ori24 = PoseStamped()
ori24.header.frame_id = "map"
ori24.pose.position = mypose23.pose.position
ori24.pose.orientation = mypose24.pose.orientation

mypose25 = PoseStamped()
mypose25.header.frame_id = 'map'
mypose25.pose.position.x = -0.364376991987
mypose25.pose.position.y = -0.120742321014
mypose25.pose.position.z = 0.0
mypose25.pose.orientation = calculate_orientation(mypose24.pose.position.x, mypose24.pose.position.y, 
mypose25.pose.position.x, 
mypose25.pose.position.y)

ori25 = PoseStamped()
ori25.header.frame_id = "map"
ori25.pose.position = mypose24.pose.position
ori25.pose.orientation = mypose25.pose.orientation

mypose26 = PoseStamped()
mypose26.header.frame_id = 'map'
mypose26.pose.position.x = 1.73943042755
mypose26.pose.position.y = -1.35336959362
mypose26.pose.position.z = 0.0
mypose26.pose.orientation = calculate_orientation(mypose25.pose.position.x, mypose25.pose.position.y, 
mypose26.pose.position.x, 
mypose26.pose.position.y)

ori26 = PoseStamped()
ori26.header.frame_id = "map"
ori26.pose.position = mypose25.pose.position
ori26.pose.orientation = mypose26.pose.orientation

mypose27 = PoseStamped()
mypose27.header.frame_id = 'map'
mypose27.pose.position.x = 1.73943042755
mypose27.pose.position.y = -1.35336959362
mypose27.pose.position.z = 0.0
mypose27.pose.orientation = calculate_orientation(mypose26.pose.position.x, mypose26.pose.position.y, 
mypose27.pose.position.x, 
mypose27.pose.position.y)

ori27 = PoseStamped()
ori27.header.frame_id = "map"
ori27.pose.position = mypose26.pose.position
ori27.pose.orientation = mypose27.pose.orientation

mypose28 = PoseStamped()
mypose28.header.frame_id = 'map'
mypose28.pose.position.x = 1.73943042755
mypose28.pose.position.y = -1.35336959362
mypose28.pose.position.z = 0.0
mypose28.pose.orientation = calculate_orientation(mypose27.pose.position.x, mypose27.pose.position.y, 
mypose28.pose.position.x, 
mypose28.pose.position.y)

ori28 = PoseStamped()
ori28.header.frame_id = "map"
ori28.pose.position = mypose27.pose.position
ori28.pose.orientation = mypose28.pose.orientation

def pose_callback(msg):
    global turtle_vel_pub
    global n
    if msg.status.status == 3: 
        print("Y")
        n=n+1
        if n==1:
            turtle_vel_pub.publish(ori1) 
            time.sleep(1)
        if n==2:
            turtle_vel_pub.publish(mypose1) 
            time.sleep(1)
        if n==3:
            turtle_vel_pub.publish(ori2) 
            time.sleep(1)
        if n==4:
            turtle_vel_pub.publish(mypose2) 
            time.sleep(1)
        if n==5:
            turtle_vel_pub.publish(ori3) 
            time.sleep(1)
        if n==6:
            turtle_vel_pub.publish(mypose3) 
            time.sleep(1)
        if n==7:
            turtle_vel_pub.publish(ori4) 
            time.sleep(1)
        if n==8:
            turtle_vel_pub.publish(mypose4) 
            time.sleep(1)
        if n==9:
            turtle_vel_pub.publish(oriA) 
            time.sleep(1)
        if n==10:
            turtle_vel_pub.publish(ori5) 
            time.sleep(1)
        if n==11:
            turtle_vel_pub.publish(mypose5) 
            time.sleep(1)
        if n==12:
            turtle_vel_pub.publish(oriB) 
            time.sleep(1)
        if n==13:
            turtle_vel_pub.publish(ori6) 
            time.sleep(1)
        if n==14:
            turtle_vel_pub.publish(mypose6) 
            time.sleep(1)
        if n==15:
            turtle_vel_pub.publish(ori7) 
            time.sleep(1)
        if n==16:
            turtle_vel_pub.publish(mypose7) 
            time.sleep(1)
        if n==17:
            turtle_vel_pub.publish(ori8) 
            time.sleep(1)
        if n==18:
            turtle_vel_pub.publish(mypose8) 
            time.sleep(1)
        if n==19:
            turtle_vel_pub.publish(ori9) 
            time.sleep(1)
        if n==20:
            turtle_vel_pub.publish(mypose9) 
            time.sleep(1)
        if n==21:
            turtle_vel_pub.publish(ori10) 
            time.sleep(1)
        if n==22:
            turtle_vel_pub.publish(mypose10) 
            time.sleep(1)
        if n==23:
            turtle_vel_pub.publish(ori11) 
            time.sleep(1)
        if n==24:
            turtle_vel_pub.publish(mypose11) 
            time.sleep(1)
        if n==25:
            turtle_vel_pub.publish(ori12) 
            time.sleep(1)
        if n==26:
            turtle_vel_pub.publish(mypose12) 
            time.sleep(1)
        if n==27:
            turtle_vel_pub.publish(ori13) 
            time.sleep(1)
        if n==28:
            turtle_vel_pub.publish(mypose13) 
            time.sleep(1)
        if n==29:
            turtle_vel_pub.publish(ori14) 
            time.sleep(1)
        if n==30:
            turtle_vel_pub.publish(mypose14) 
            time.sleep(1)
        if n==31:
            turtle_vel_pub.publish(ori15) 
            time.sleep(1)
        if n==32:
            turtle_vel_pub.publish(mypose15) 
            time.sleep(1)
        if n==33:
            turtle_vel_pub.publish(ori16) 
            time.sleep(1)
        if n==34:
            turtle_vel_pub.publish(mypose16) 
            time.sleep(1)
        if n==35:
            turtle_vel_pub.publish(ori17) 
            time.sleep(1)
        if n==36:
            turtle_vel_pub.publish(mypose17) 
            time.sleep(1)
        if n==37:
            turtle_vel_pub.publish(ori18) 
            time.sleep(1)
        if n==38:
            turtle_vel_pub.publish(mypose18) 
            time.sleep(1)
        if n==39:
            turtle_vel_pub.publish(oriC) 
            time.sleep(1)
        if n==40:
            turtle_vel_pub.publish(ori19) 
            time.sleep(1)
        if n==41:
            turtle_vel_pub.publish(mypose19) 
            time.sleep(1)
        if n==42:
            turtle_vel_pub.publish(oriD) 
            time.sleep(1)
        if n==43:
            turtle_vel_pub.publish(ori20) 
            time.sleep(1)
        if n==44:
            turtle_vel_pub.publish(mypose20) 
            time.sleep(1)
        if n==45:
            turtle_vel_pub.publish(ori21) 
            time.sleep(1)
        if n==46:
            turtle_vel_pub.publish(mypose21) 
            time.sleep(1)
        if n==47:
            turtle_vel_pub.publish(ori22) 
            time.sleep(1)
        if n==48:
            turtle_vel_pub.publish(mypose22) 
            time.sleep(1)
        if n==49:
            turtle_vel_pub.publish(ori23) 
            time.sleep(1)
        if n==50:
            turtle_vel_pub.publish(mypose23) 
            time.sleep(1)
        if n==51:
            turtle_vel_pub.publish(ori24) 
            time.sleep(1)
        if n==52:
            turtle_vel_pub.publish(mypose24) 
            time.sleep(1)
        if n==53:
            turtle_vel_pub.publish(ori25) 
            time.sleep(1) 
        if n==54:
            turtle_vel_pub.publish(mypose25) 
            time.sleep(1)
       
if __name__ == '__main__':
    rospy.init_node('pubpose')
    global turtle_vel_pub
    turtle_vel_pub = rospy.Publisher('move_base_simple/goal', PoseStamped, queue_size=1)
    turtle_vel_pub.publish(myposek) 
    time.sleep(1)
    goal_status_sub = rospy.Subscriber('/move_base/result', MoveBaseActionResult, pose_callback)
    turtle_vel_pub.publish(mypose) 
    time.sleep(1)
    rospy.spin()

