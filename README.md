Traffic Sign Object Detection

Project Overview

This project demonstrates a computer vision model that detects and classifies traffic signs. The model is trained to distinguish between normal (undamaged) and damaged signs, which is a crucial first step for automated road infrastructure monitoring.

Features
Custom Object Detection: Trained on a custom-created dataset of 84 images.

Efficient Model: Utilizes the state-of-the-art YOLOv8n model for fast and accurate predictions.

Classifies Signs: Identifies signs as either normal or damaged.

Real-time Prediction: Capable of running live predictions on a webcam or video feed.

Getting Started
Prerequisites
To run this project, you need the following software installed:

Python 3.8+

Git

pip (Python package installer)

Installation
Clone the repository to your local machine:

git clone https://github.com/abhijeetmiskin/Traffic_Sign_Classification
.git

Navigate into the project directory:

cd signsclassification

Install the required Python libraries:

pip install ultralytics torch

Usage
1. Training the Model
To re-train the model on the provided dataset, ensure all data preparation steps have been completed (splitting, annotation conversion). Then, run the following command from the project's root directory:

yolo detect train model=yolov8n.pt data=data.yaml epochs=100 imgsz=640 batch=8

The trained model (best.pt) will be saved in the runs/detect/train/weights/ folder.

2. Making Predictions
To make predictions on a new image (e.g., test_image.jpeg), use the predict command:

yolo detect predict model=runs/detect/train/weights/best.pt source=test_image.jpeg conf=0.5

The resulting image with detections will be saved in the runs/detect/predict/ folder.

To make predictions on a live webcam feed, use source=0:

yolo detect predict model=runs/detect/train/weights/best.pt source=0 conf=0.5

Project Structure
signsclassification/
├── annotations/
├── images/
├── runs/
├── test/
├── train/
├── validation/
├── data.yaml
├── split_dataset.py
└── README.md

Contributing
We welcome contributions! Please feel free to open issues or submit pull requests.

License
This project is licensed under the MIT License - see the LICENSE file for details.

Contact
Abhijeet Raj - abhijeetraj@example.com