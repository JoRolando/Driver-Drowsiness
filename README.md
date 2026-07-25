# Driver Drowsiness Detection System

A real-time **Driver Drowsiness Detection System** that uses computer vision and deep learning to monitor a driver through a webcam, detect signs of drowsiness, and trigger a sound alarm when drowsiness is detected.

The goal of the project is to demonstrate how AI-based monitoring can be used to identify driver fatigue and provide an immediate warning that may help reduce accidents caused by drowsy driving.

## Features

* Real-time monitoring using a webcam
* Detects driver drowsiness from the camera feed
* Uses a trained **ResNet18** deep learning model for detection
* Provides a sound alarm when drowsiness is detected
* Displays the webcam feed for real-time monitoring
* Supports local execution using Python
* Includes Docker configuration for containerized deployment

## Technologies Used

* **Python**
* **OpenCV** – Webcam capture and image processing
* **PyTorch** – Deep learning model inference
* **ResNet18** – Neural network architecture used for drowsiness detection
* **Docker** – Containerization
* **Webcam** – Real-time video input

## Project Structure

```text
Driver-Drowsiness/
│
├── Dockerfile
├── README.md
├── driver_sleep_resnet18.pth
├── requirements.txt
└── test_webcam.py
```

### File Description

* `test_webcam.py` – Main Python program used for real-time webcam-based drowsiness detection.
* `driver_sleep_resnet18.pth` – Trained ResNet18 model weights used for classification.
* `requirements.txt` – Python dependencies required to run the project.
* `Dockerfile` – Configuration for running the application inside a Docker container.

## How It Works

1. The webcam continuously captures video frames of the driver.
2. The captured frames are processed and provided to the trained ResNet18 model.
3. The model analyzes the input to determine whether the driver is showing signs of drowsiness.
4. When drowsiness is detected, the system triggers a **sound alarm** to alert the driver.
5. Monitoring continues in real time through the webcam feed.

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/JoRolando/Driver-Drowsiness.git
cd Driver-Drowsiness
```

### 2. Install Dependencies

Make sure Python is installed, then run:

```bash
pip install -r requirements.txt
```

### 3. Run the Application

Connect or enable your webcam and run:

```bash
python test_webcam.py
```

## Requirements

* Python
* Webcam
* OpenCV
* PyTorch
* Required Python packages listed in `requirements.txt`

## Model

The system uses a trained **ResNet18** model. The model weights are stored in:

```text
driver_sleep_resnet18.pth
```

The trained model is loaded by the application and used to perform drowsiness detection on frames captured from the webcam.

## Future Improvements

* Improve detection accuracy under different lighting conditions
* Add more robust face and eye tracking
* Reduce false drowsiness detections
* Add configurable alarm settings
* Store drowsiness events for later analysis
* Optimize the system for deployment on edge devices
* Develop a dashboard for monitoring detection statistics

## Team Project

This project was developed collaboratively as a team project.

## Disclaimer

This project is intended for educational and experimental purposes. It should not be considered a replacement for certified driver-monitoring or automotive safety systems.
