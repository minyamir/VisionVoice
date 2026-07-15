import cv2
from app.services.vision.camera import camera_service


camera_service.open()

while True:

    frame = camera_service.get_frame()

    cv2.imshow("VisionVoice Camera", frame)

    key = cv2.waitKey(1)

    if key == ord("q"):
        break


camera_service.release()