import cv2

from app.services.vision.currency_detection import currency_detector


cap = cv2.VideoCapture(0)

print("Currency detection started")
print("Press Q to quit")

while True:

    ret, frame = cap.read()

    if not ret:
        break

    result = currency_detector.detect(frame)

    text = (
        f"{result['value']} "
        f"({result['confidence']}%)"
    )

    print(result)

    cv2.putText(
        frame,
        text,
        (20, 40),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (0, 255, 0),
        2
    )

    cv2.imshow(
        "Currency Detection",
        frame
    )

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()