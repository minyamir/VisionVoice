import cv2

from app.services.vision.object_detection import object_detector
from app.services.vision.scene_description import scene_analyzer
from app.services.vision.object_priority import object_priority
from app.services.vision.obstacle_detection import navigator
from app.services.vision.wall_detection import wall_detector
from app.services.vision.pole_detection import pole_detector
from app.services.vision.tracker import tracker
from app.services.tts.text_to_speech import tts


# ==========================================================
# CAMERA
# ==========================================================

cap = cv2.VideoCapture(0)

if not cap.isOpened():

    print("Cannot open camera.")
    exit()


print("--------------------------------")
print("VisionVoice-AI Live Navigation")
print("--------------------------------")
print("Live navigation started.")
print("Press Q to quit.")


# ==========================================================
# MAIN LOOP
# ==========================================================

while True:

    ret, frame = cap.read()

    if not ret:
        print("Unable to capture frame.")
        break


    # ======================================================
    # YOLO OBJECT DETECTION
    # ======================================================

    results = object_detector.detect(
        frame
    )


    # ======================================================
    # DRAW YOLO BOXES
    # ======================================================

    annotated = results[0].plot()


    # ======================================================
    # SCENE ANALYSIS
    # ======================================================

    detections = scene_analyzer.describe(
        results
    )


    # ======================================================
    # CHECK IF YOLO ALREADY DETECTED OBJECTS
    # ======================================================

    yolo_labels = [
        obj["label"]
        for obj in detections
    ]


    # ======================================================
    # WALL DETECTION
    #
    # Only use wall detector if YOLO did NOT already
    # detect an important object in the center.
    # ======================================================

    wall_detections = []

    center_objects = [
        obj
        for obj in detections
        if obj["position"] == "center"
    ]


    if not center_objects:

        wall_detections = wall_detector.detect(
            frame
        )


    # ======================================================
    # POLE DETECTION
    #
    # Only use pole detector when YOLO did not already
    # detect a person/car/etc.
    # ======================================================

    pole_detections = []

    important_yolo_objects = {
        "person",
        "car",
        "bus",
        "truck",
        "motorcycle",
        "bicycle",
        "dog",
        "cat",
        "chair",
        "bench",
        "table"
    }


    has_important_object = any(
        label in important_yolo_objects
        for label in yolo_labels
    )


    if not has_important_object:

        pole_detections = pole_detector.detect(
            frame
        )


    # ======================================================
    # ADD WALL / POLE DETECTIONS
    # ======================================================

    detections.extend(
        wall_detections
    )

    detections.extend(
        pole_detections
    )


    # ======================================================
    # DISPLAY WALL / POLE LABELS
    # ======================================================

    special_detections = (
        wall_detections +
        pole_detections
    )


    for i, obj in enumerate(
        special_detections
    ):

        cv2.putText(
            annotated,
            obj["label"],
            (30, 70 + i * 30),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (0, 255, 255),
            2
        )


    # ======================================================
    # OBJECT PRIORITY
    # ======================================================

    detections = object_priority.filter(
        detections
    )


    # ======================================================
    # NAVIGATION
    # ======================================================

    message = navigator.analyze(
        detections
    )


    # ======================================================
    # TEXT-TO-SPEECH
    # ======================================================

    if tracker.should_speak(
        message
    ):

        print(
            "ASSISTANT:",
            message
        )

        tts.speak(
            message
        )


    # ======================================================
    # DISPLAY NAVIGATION MESSAGE
    # ======================================================

    cv2.putText(
        annotated,
        message,
        (20, 35),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.7,
        (0, 255, 255),
        2
    )


    # ======================================================
    # SHOW CAMERA
    # ======================================================

    cv2.imshow(
        "VisionVoice Navigation",
        annotated
    )


    # ======================================================
    # QUIT
    # ======================================================

    if cv2.waitKey(1) & 0xFF == ord("q"):

        break


# ==========================================================
# RELEASE
# ==========================================================

cap.release()

cv2.destroyAllWindows()

print("Live navigation stopped.")