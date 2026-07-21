import cv2
import threading
import time

from app.services.vision.face_recognition import face_recognizer


cap = cv2.VideoCapture(0)

cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)


current_frame = None
faces = []

running = True



def face_worker():

    global faces

    while running:

        if current_frame is not None:

            results = face_recognizer.detect(
                current_frame
            )

            faces = results


        # control AI speed
        time.sleep(0.2)



thread = threading.Thread(
    target=face_worker,
    daemon=True
)

thread.start()



print("Face Recognition Started")
print("Press Q to quit")



while True:

    ret, frame = cap.read()

    if not ret:
        break


    # send frame to AI thread
    current_frame = frame.copy()



    # Draw results
    for face in faces:

        x1, y1, x2, y2 = face["bbox"]


        cv2.rectangle(
            frame,
            (x1,y1),
            (x2,y2),
            (0,255,0),
            2
        )


        cv2.putText(
            frame,
            f'{face["name"]} {face["confidence"]:.2f}',
            (x1,y1-10),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (0,255,0),
            2
        )


    cv2.imshow(
        "Face Recognition",
        frame
    )


    if cv2.waitKey(1) & 0xFF == ord("q"):

        running = False
        break



cap.release()
cv2.destroyAllWindows()