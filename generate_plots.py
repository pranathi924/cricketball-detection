from ultralytics import YOLO

# correct path
model = YOLO("train4/weights/best.pt")

# generate plots
model.val(
    data="cricket_ball_data/data.yaml",
    plots=True
)

print("✅ results.png generated!")