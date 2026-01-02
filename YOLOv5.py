YOLOv5.py

# pip install torch torchvision ultralytics

import torch
from PIL import Image
import matplotlib.pyplot as plt
import cv2
import numpy as np

# Load the YOLOv5 pre-trained model
model = torch.hub.load('ultralytics/yolov5', 'yolov5s')  # 'yolov5s' is the small pre-trained model

# Load an image for detection
def load_image(image_path):
    image = Image.open(image_path)
    return image

def plot_results(image, results):
    # Convert image to numpy
    img_np = np.array(image)
    plt.figure(figsize=(12, 8))
    plt.imshow(cv2.cvtColor(img_np, cv2.COLOR_BGR2RGB))
    for *box, conf, cls in results.xyxy[0]:  # Each detection
        x1, y1, x2, y2 = map(int, box)
        plt.gca().add_patch(
            plt.Rectangle((x1, y1), x2 - x1, y2 - y1, fill=False, edgecolor='red', linewidth=2)
        )
        plt.text(x1, y1, f'{model.names[int(cls)]} {conf:.2f}', color='white', fontsize=12, 
                 bbox=dict(facecolor='red', alpha=0.5))
    plt.axis('off')
    plt.show()

# Path to your input image
image_path = "input_image.jpg"

# Run YOLOv5
image = load_image(image_path)
results = model(image)

# Plot the results
plot_results(image, results)
