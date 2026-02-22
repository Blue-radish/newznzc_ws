import cv2
#name="A"
class photo:
    def save1(self, name):
        # 创建VideoCapture对象，参数为0表示使用本地摄像头
        cap = cv2.VideoCapture(0)
        # 从摄像头中读取一帧图像
        ret, frame = cap.read()

        if ret == True:
            #cv2.imshow('Local Camera', frame)
            #cv2.waitKey(1)
            cv2.imwrite('./detect/'+name+'.jpg',frame,[int(cv2.IMWRITE_JPEG_QUALITY),100])

            print("success")
        else:
            print("error")

# 显示图像
#cv2.imshow('Local Camera', frame)
'''
# 释放资源
cap.release()
cv2.destroyAllWindows()
'''


'''
cap = cv2.VideoCapture(0)

# 从摄像头中读取一帧图像
ret, frame = cap.read()
if ret == True:
    cv2.imshow('Local Camera', frame)
    cv2.waitKey(1)
    cv2.imwrite(name+'.jpg',frame,[int(cv2.IMWRITE_JPEG_QUALITY),100])
else:
            print("error")
'''