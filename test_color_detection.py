import cv2

from app.services.vision.color_detection import color_detector


cap = cv2.VideoCapture(0)


if not cap.isOpened():
    print("Cannot open camera.")
    exit()


print("Color detection started.")
print("Press Q to quit.")


while True:

    ret, frame = cap.read()

    if not ret:
        break


    # Detect colors
    colors = color_detector.detect(frame)


    # Draw borders and labels
    annotated = color_detector.draw(
        frame,
        colors
    )


    # Print detected colors
    if colors:
        print(colors)


    cv2.imshow(
        "VisionVoice Color Detection",
        annotated
    )


    if cv2.waitKey(1) & 0xFF == ord("q"):
        break


cap.release()
cv2.destroyAllWindows()