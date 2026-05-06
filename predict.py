from ultralytics import YOLO
import cv2

# Load model
model = YOLO(r"C:\Users\PRANATHI KONA\runs\detect\train4\weights\best.pt")

# Run prediction
results = model.predict(
    source="cricket_ball_data/test/images",
    imgsz=640,
    conf=0.2
)

# Loop through results
for r in results:
    img = r.orig_img

    for box in r.boxes:
        x1, y1, x2, y2 = map(int, box.xyxy[0])
        conf = float(box.conf[0])
        cls = int(box.cls[0])

        label = f"Cricket Ball {conf:.2f}"

        # Draw rectangle
        cv2.rectangle(img, (x1, y1), (x2, y2), (0, 255, 0), 2)

        # Put label
        cv2.putText(img, label, (x1, y1 - 10),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6,
                    (0, 255, 0), 2)

    cv2.imshow("Detection", img)
    cv2.waitKey(0)

cv2.destroyAllWindows()