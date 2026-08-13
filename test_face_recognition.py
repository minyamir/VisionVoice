import cv2
import threading
import time
import queue

from app.services.vision.face_recognition import face_recognizer
from app.services.vision.face_memory import FaceMemory
from app.services.audio.voice_service import voice_service


# ============================================================
# Camera
# ============================================================

cap = cv2.VideoCapture(0)

cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)


# ============================================================
# Face Memory
# ============================================================

face_memory = FaceMemory(
    required_frames=5,
    cooldown=60
)


# ============================================================
# Shared Data
# ============================================================

current_frame = None
faces = []

running = True


# ============================================================
# Voice Queue
# ============================================================

voice_queue = queue.Queue()


# ============================================================
# Voice Worker
# ============================================================

def voice_worker():

    while running:

        try:

            message = voice_queue.get(
                timeout=0.5
            )

        except queue.Empty:

            continue


        if message is None:

            break


        try:

            print(
                "VOICE:",
                message
            )

            voice_service.speak(
                message
            )

        except Exception as e:

            print(
                "Voice error:",
                e
            )

        finally:

            voice_queue.task_done()


# ============================================================
# Face Recognition Worker
# ============================================================

def face_worker():

    global faces
    global current_frame

    while running:

        if current_frame is not None:

            try:

                # --------------------------------------------
                # Detect and recognize faces
                # --------------------------------------------

                results = face_recognizer.detect(
                    current_frame
                )

                faces = results


                # --------------------------------------------
                # Process every detected face
                # --------------------------------------------

                for face in results:

                    name = face["name"]


                    # ----------------------------------------
                    # Ignore unknown people
                    # ----------------------------------------

                    if name == "Unknown":

                        continue


                    # ----------------------------------------
                    # Update independent face memory
                    # ----------------------------------------

                    confirmed_name = face_memory.update(
                        name
                    )


                    # ----------------------------------------
                    # Person confirmed
                    # ----------------------------------------

                    if confirmed_name:

                        message = (
                            f"{confirmed_name} "
                            "is in front of you."
                        )


                        # ------------------------------------
                        # Put voice into queue
                        # ------------------------------------

                        voice_queue.put(
                            message
                        )


            except Exception as e:

                print(
                    "Face worker error:",
                    e
                )


        # --------------------------------------------
        # AI processing interval
        # --------------------------------------------

        time.sleep(0.2)


# ============================================================
# Start Voice Worker
# ============================================================

voice_thread = threading.Thread(
    target=voice_worker,
    daemon=True
)

voice_thread.start()


# ============================================================
# Start Face Worker
# ============================================================

face_thread = threading.Thread(
    target=face_worker,
    daemon=True
)

face_thread.start()


# ============================================================
# Startup Messages
# ============================================================

print("--------------------------------")
print("Face Recognition Started")
print("Face Memory Enabled")
print("Multi-Person Recognition Enabled")
print("Voice Queue Enabled")
print("Required Frames: 5")
print("Cooldown: 60 seconds")
print("Press Q to quit")
print("--------------------------------")


# ============================================================
# Camera Loop
# ============================================================

while True:

    ret, frame = cap.read()


    if not ret:

        print(
            "Camera frame failed."
        )

        break


    # --------------------------------------------
    # Send latest frame to AI worker
    # --------------------------------------------

    current_frame = frame.copy()


    # --------------------------------------------
    # Draw detected faces
    # --------------------------------------------

    for face in faces:

        x1, y1, x2, y2 = face["bbox"]

        name = face["name"]

        confidence = face["confidence"]


        # ----------------------------------------
        # Bounding box
        # ----------------------------------------

        cv2.rectangle(
            frame,
            (x1, y1),
            (x2, y2),
            (0, 255, 0),
            2
        )


        # ----------------------------------------
        # Name + confidence
        # ----------------------------------------

        label = (
            f"{name} "
            f"{confidence:.2f}"
        )


        cv2.putText(
            frame,
            label,
            (x1, y1 - 10),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (0, 255, 0),
            2
        )


    # ========================================================
    # Show Camera
    # ========================================================

    cv2.imshow(
        "Face Recognition",
        frame
    )


    # ========================================================
    # Quit
    # ========================================================

    if cv2.waitKey(1) & 0xFF == ord("q"):

        running = False

        break


# ============================================================
# Cleanup
# ============================================================

running = False


# Stop voice worker
voice_queue.put(None)


# Release camera
cap.release()


# Close OpenCV
cv2.destroyAllWindows()


print("--------------------------------")
print("Face Recognition Stopped")
print("--------------------------------")