import cv2
from ultralytics import YOLO

# Load YOLO model (you can try 'yolov8s.pt' for better accuracy)
model = YOLO('yolov8l.pt')   # Large accuracy


# Open video
cap = cv2.VideoCapture('video.mp4')

if not cap.isOpened():
    print("Error: Could not open video.")
    exit()

while True:
    ret, frame = cap.read()
    if not ret:
        break

    # Run YOLO detection
    results = model(frame, imgsz=960)


    # Draw results on frame
    annotated_frame = results[0].plot()

    # Resize the frame to fit your screen (optional)
    annotated_frame = cv2.resize(annotated_frame, (960, 540))

    cv2.imshow("YOLO Detection", annotated_frame)

    # Quit when 'q' is pressed
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
