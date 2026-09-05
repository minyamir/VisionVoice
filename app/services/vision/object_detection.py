from ultralytics import YOLO
import torch
import os
import time


class ObjectDetector:

    def __init__(self):
        print("Loading YOLO model...")

        print("===== HARDWARE INFO =====")
        print("CPU count:", os.cpu_count())
        print("PyTorch version:", torch.__version__)
        print("CUDA available:", torch.cuda.is_available())

        if torch.cuda.is_available():
            print("CUDA device:", torch.cuda.get_device_name(0))
        else:
            print("Using CPU")

        print("========================")

        self.model = YOLO("yolov8n.pt")

        print("YOLO model loaded successfully.")

    def detect(self, frame):
        """
        Detect objects in a single frame.
        Returns the raw YOLO results.
        """

        start = time.perf_counter()

        results = self.model(
            frame,
            imgsz=320,
            device="cpu",
            verbose=False
        )

        elapsed = time.perf_counter() - start

        print(f"YOLO inference time: {elapsed:.3f} seconds")

        return results


# Singleton instance
object_detector = ObjectDetector()