import cv2

from app.services.vision.camera import camera_service
from app.services.vision.object_detection import object_detector


camera_service.open()

while True:

    frame = camera_service.get_frame()

    results = object_detector.detect(frame)

    annotated = results[0].plot()

    cv2.imshow("VisionVoice-AI YOLO", annotated)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

camera_service.release()