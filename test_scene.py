import cv2

from app.services.vision.object_detection import object_detector
from app.services.vision.visualizer import visualizer

print("Starting Camera...")

cap = cv2.VideoCapture(0)

while True:

    ret, frame = cap.read()

    if not ret:
        break

    results = object_detector.detect(frame)

    frame = visualizer.draw(frame, results)

    cv2.imshow("VisionVoice AI", frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()