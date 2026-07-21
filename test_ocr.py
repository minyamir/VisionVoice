import cv2
import threading
import time

from app.services.vision.ocr_detection import ocr_detector
from app.services.vision.text_processor import text_processor
from app.services.vision.text_memory import text_memory
from app.services.audio.voice_service import voice_service


cap = cv2.VideoCapture(0)

cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)


detections = []

current_frame = None
running = True



def ocr_worker():

    global detections

    while running:

        if current_frame is not None:

            result = ocr_detector.detect(current_frame)


            if result:

                detections = result


                print("Raw OCR:")
                print(result)



                # Clean OCR result
                clean_text = text_processor.process(result)



                if clean_text and text_memory.should_speak(clean_text):

                      print("Clean Text:", clean_text)

                      print("Speaking:", clean_text)

                      voice_service.speak(clean_text)

        time.sleep(1)



thread = threading.Thread(
    target=ocr_worker,
    daemon=True
)

thread.start()



print("OCR Detection Started")
print("Press Q to quit")



while True:

    ret, frame = cap.read()

    if not ret:
        break



    current_frame = frame.copy()



    # Draw OCR boxes

    for item in detections:


        bbox = item["bbox"]


        points = [
            (
                int(point[0]),
                int(point[1])
            )
            for point in bbox
        ]



        # Draw box

        for i in range(4):

            cv2.line(
                frame,
                points[i],
                points[(i + 1) % 4],
                (0,255,0),
                2
            )



        # Display text

        cv2.putText(
            frame,
            f'{item["text"]} {item["confidence"]:.2f}',
            points[0],
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            (0,255,0),
            2
        )



    cv2.imshow(
        "OCR Detection",
        frame
    )



    if cv2.waitKey(1) & 0xFF == ord("q"):

        running = False
        break



cap.release()
cv2.destroyAllWindows()