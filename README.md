# Driver Drowsiness Detection System

This project implements a real-time driver drowsiness detection system using a webcam and a Deep Learning model (ResNet18). It captures video frames from the webcam, processes them, and predicts whether the driver is "Alert" or "Drowsy".

## Prerequisites

*   **Python:** 3.10 or higher recommended.
*   **Hardware:** A computer with a webcam.
*   **Model Weights:** Ensure `driver_sleep_resnet18.pth` is present in the project directory.

## Installation

1.  **Clone or Download the repository** to your local machine.

2.  **Install Dependencies:**
    Open a terminal in the project folder and run:
    ```bash
    pip install -r requirements.txt
    ```
    This will install `torch`, `torchvision`, `opencv-python`, and `numpy`.

## Usage / Step-by-Step Procedure

1.  **Connect your Webcam:** Ensure your webcam is connected and accessible.

2.  **Run the script:**
    Execute the Python script to start the detection:
    ```bash
    python test_webcam.py
    ```

3.  **Operation:**
    *   A window titled "Driver Drowsiness Detection" will appear.
    *   The system will display the live video feed.
    *   A text label at the top-left will show the status:
        *   **Alert 🙂**
        *   **Drowsy 😴**

4.  **Stop the functionality:**
    *   Focus on the video window.
    *   Press the **`q`** key on your keyboard to close the window and stop the script.

## Outcomes

*   **Real-time Feedback:** The system analyzes the driver's face (or whatever the camera is pointing at) and updates the status label instantaneously.
*   **Visual Alert:** The text overlay serves as a visual indicator of the predicted state.

## Docker (Optional)

You can also run this application in a Docker container, but you need to configure it to access the host's X server (for display) and the webcam device.

1.  **Build the image:**
    ```bash
    docker build -t drowsy-detector .
    ```

2.  **Run the container:**
    *   *Note: This command varies by OS locally due to webcam and display access. The following is a general example for Linux systems.*
    ```bash
    docker run --device=/dev/video0 -e DISPLAY=$DISPLAY -v /tmp/.X11-unix:/tmp/.X11-unix drowsy-detector
    ```
