import cv2
import torch
import torchvision.transforms as transforms
from torchvision.models import resnet18

# Load model architecture
model = resnet18(pretrained=False)
model.fc = torch.nn.Linear(model.fc.in_features, 2)

# Load trained weights
model.load_state_dict(
    torch.load("driver_sleep_resnet18.pth", map_location="cpu")
)
model.eval()

# Image preprocessing
transform = transforms.Compose([
    transforms.ToPILImage(),
    transforms.Resize((224, 224)),
    transforms.ToTensor(),
    transforms.Normalize(
        mean=[0.485, 0.456, 0.406],
        std=[0.229, 0.224, 0.225]
    )
])

# Open webcam
cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    if not ret:
        break

    img = transform(frame).unsqueeze(0)

    with torch.no_grad():
        output = model(img)
        _, pred = torch.max(output, 1)

    label = "Drowsy 😴" if pred.item() == 1 else "Alert 🙂"

    cv2.putText(
        frame, label, (20, 40),
        cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2
    )

    cv2.imshow("Driver Drowsiness Detection", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
