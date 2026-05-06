from ultralytics import YOLO

# Load pretrained YOLOv8 nano model
model = YOLO("yolov8n.pt")

# Train the model
model.train(
    data="cricket_ball_data/data.yaml",  # dataset path
    epochs=5,        # keep small for fast training
    imgsz=320,       # smaller image = faster
    batch=4          # good for CPU
)

print("✅ Training Completed!")