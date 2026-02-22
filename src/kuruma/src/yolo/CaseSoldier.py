import os
import cv2
import random
from yolov5.detect import detect_api, run_api
import faulthandler
faulthandler.enable()

"""
----- default param -----
weights=ROOT / "yolov5s.pt",  # model path or triton URL
source=ROOT / "data/images",  # file/dir/URL/glob/screen/0(webcam)
data=ROOT / "data/coco128.yaml",  # dataset.yaml path
imgsz=(640, 640),  # inference size (height, width)
conf_thres=0.25,  # confidence threshold
iou_thres=0.45,  # NMS IOU threshold
max_det=1000,  # maximum detections per image
device="",  # cuda device, i.e. 0 or 0,1,2,3 or cpu
view_img=False,  # show results
save_txt=False,  # save results to *.txt
save_csv=False,  # save results in CSV format
save_conf=False,  # save confidences in --save-txt labels
save_crop=False,  # save cropped prediction boxes
nosave=False,  # do not save images/videos
classes=None,  # filter by class: --class 0, or --class 0 2 3
agnostic_nms=False,  # class-agnostic NMS
augment=False,  # augmented inference
visualize=False,  # visualize features
update=False,  # update all models
project=ROOT / "runs/detect",  # save results to project/name
name="exp",  # save results to project/name
exist_ok=False,  # existing project/name ok, do not increment
line_thickness=3,  # bounding box thickness (pixels)
hide_labels=False,  # hide labels
hide_conf=False,  # hide confidences
half=False,  # use FP16 half-precision inference
dnn=False,  # use OpenCV DNN for ONNX inference
vid_stride=1,  # video frame-rate stride

"""
test_path = "/home/mowen/1majiaqi_dir/src/send_yolo_pkg/src/result"
model_path = "/home/mowen/1majiaqi_dir/src/send_yolo_pkg/src/yolo/yolov5/runs/train/soldier/weights/best.pt"
image_path = "/home/mowen/1majiaqi_dir/src/send_yolo_pkg/src/result"
yaml_path = "/home/mowen/1majiaqi_dir/src/send_yolo_pkg/src/yolo/data.yaml"

# 
imgsize = (640, 640)
conf_thres = 0.8
project ="/home/mowen/1majiaqi_dir/src/send_yolo_pkg/src/result" # 
name = "exp"  # 
view_img = False
save_txt = True
save_csv = True
save_conf = False
save_crop = False
line_thickness = 2
device = "cpu"


def main(image_name_list, img = image_path, model = model_path, yaml = yaml_path):
    if not os.path.exists(test_path):
        os.makedirs(test_path)

    for image_name in image_name_list:

        image = cv2.imread(os.path.join(img, image_name))
        image_size = image.shape[1::-1]

        image = cv2.resize(image, imgsize)
        cv2.imwrite(os.path.join(test_path, image_name), image)

        # 
        detect_api(weights=model, source=os.path.join(test_path, image_name), data=yaml, imgsz=imgsize, project=project, name=image_name.split('.')[0],
                device=device,
                view_img=view_img, save_txt=save_txt, save_csv=save_csv, save_conf=save_conf, save_crop=save_crop,
                line_thickness=line_thickness,
                conf_thres=conf_thres
                )

        # 
        result = cv2.imread(os.path.join(test_path, image_name.split('.')[0], image_name))
        result = cv2.resize(result, image_size)
        cv2.imwrite(os.path.join(test_path, image_name), result)

        # # count soldier num
        # black, red, blue = 0, 0, 0
        # with open(os.path.join(test_path, image_name.split('.')[0], 'predictions.csv')) as file:
        #     for line in file:
        #         color = line.split(',')[1]
        #         if color == 'black_soldier':
        #             black += 1
        #         elif color == 'red_soldier':
        #             red += 1
        #         elif color == 'blue_soldier':
        #             blue += 1
        # return("image{}  all{}  red{}   blue{}  black{}".format(image_name.split('.')[0], (blue+black+red), red, blue, black))
        return 1
def predict(img_path):
    return main([img_path])

if __name__ == "__main__":
    image_list = os.listdir(image_path)
    # 
    image_list = random.sample(image_list, 20)
    main(image_list)
