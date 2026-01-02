rem YOLOv5_Train.bat
rem This trains the YOLO v5 AI.  Remove the rems to set up the environment the first time.

rem git clone https://github.com/ultralytics/yolov5
rem git clone https://github.com/ultralytics/yolov5.git
rem yolov5
rem pip install -r requirements.txt

rem git init
rem git config --global --add safe.directory D:\AI\YOLOv5\yolov5
rem git add .
rem git config --global user.email "Patrick Stingley"
rem git commit -m "Initial commit"

rem replace ./data/ImageNet.yaml with whatever yaml file you want
python ./yolov5/train.py --img 640 --batch 16 --epochs 50 --data ./data/ImageNet.yaml --weights yolov5s.pt
