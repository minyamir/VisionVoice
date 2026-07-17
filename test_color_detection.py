import cv2

from app.services.vision.color_detection import color_detector


cap = cv2.VideoCapture(0)


while True:

    ret, frame = cap.read()

    if not ret:
        break


    colors = color_detector.detect(frame)


    print(colors)


    cv2.imshow(
        "Color Detection",
        frame
    )


    if cv2.waitKey(1) & 0xFF == ord("q"):
        break


cap.release()
cv2.destroyAllWindows()