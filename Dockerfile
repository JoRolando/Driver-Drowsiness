FROM python:3.10-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY driver_sleep_resnet18.pth .
COPY test_webcam.py .

CMD ["python", "test_webcam.py"]
