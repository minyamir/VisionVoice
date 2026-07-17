import cv2

from app.services.vision.object_detection import object_detector
from app.services.vision.scene_description import scene_analyzer
from app.services.vision.object_priority import object_priority
from app.services.vision.obstacle_detection import navigator
from app.services.vision.wall_detection import wall_detector
from app.services.vision.pole_detection import pole_detector
from app.services.vision.tracker import tracker
from app.services.tts.text_to_speech import tts


cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Cannot open camera.")
    exit()

print("Live navigation started.")
print("Press Q to quit.")

while True:

    ret, frame = cap.read()

    if not ret:
        break

    # Run YOLO detection
    results = object_detector.detect(frame)

    # Draw bounding boxes
    annotated = results[0].plot()

    # Analyze the scene
    detections = scene_analyzer.describe(results)

    # Detect walls
    wall_detections = wall_detector.detect(frame)

    # Detect poles
    pole_detections = pole_detector.detect(frame)


    # Add wall and pole detections
    detections.extend(wall_detections)
    detections.extend(pole_detections)
     
    for i, obj in enumerate(wall_detections + pole_detections):

       cv2.putText(
        annotated,
        obj["label"],
        (30, 70 + i * 30),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (0, 255, 255),
        2,
            )

    # Remove unimportant objects
    detections = object_priority.filter(detections)
    # Generate navigation message
    message = navigator.analyze(detections)

    # Speak only if tracker allows
    if tracker.should_speak(message):
        print(message)
        tts.speak(message)

    # Display the message
    cv2.putText(
        annotated,
        message,
        (20, 35),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.7,
        (0, 255, 255),
        2,
    )

    cv2.imshow("VisionVoice Navigation", annotated)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()