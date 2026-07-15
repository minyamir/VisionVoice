from ultralytics import YOLO


class ObjectDetector:

    def __init__(self):
        print("Loading YOLO model...")
        self.model = YOLO("yolov8n.pt")
        print("YOLO model loaded successfully.")

    def detect(self, frame):
        """
        Detect objects in a single frame.
        Returns the raw YOLO results.
        """
        results = self.model(frame)
        return results


# Singleton instance
object_detector = ObjectDetector()