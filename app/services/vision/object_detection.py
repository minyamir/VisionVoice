from ultralytics import YOLO
import torch
import os
import time


class ObjectDetector:

    def __init__(self):
        # Initialize with no model - lazy load on first use
        self.model = None
        print("ObjectDetector initialized (model will load on first use).")

    def _load_model(self):
        """Lazy load YOLO model only when needed."""
        if self.model is None:
            print("Loading YOLO model...")

            # Use the available CPU cores
            cpu_count = os.cpu_count() or 1

            torch.set_num_threads(cpu_count)
            torch.set_num_interop_threads(min(4, cpu_count))

            print("===== HARDWARE INFO =====")
            print("CPU count:", cpu_count)
            print("PyTorch version:", torch.__version__)
            print("CUDA available:", torch.cuda.is_available())
            print("PyTorch threads:", torch.get_num_threads())
            print("PyTorch interop threads:", torch.get_num_interop_threads())

            if torch.cuda.is_available():
                print("CUDA device:", torch.cuda.get_device_name(0))
            else:
                print("Using CPU")

            print("========================")

            # Load the model
            self.model = YOLO("yolov8n.pt")

            print("YOLO model loaded successfully.")

        return self.model

    def detect(self, frame):
        # Load model only when detection is needed
        model = self._load_model()

        start = time.perf_counter()

        results = model(
            frame,
            imgsz=320,
            device="cpu",
            verbose=False
        )

        elapsed = time.perf_counter() - start

        print(f"YOLO inference time: {elapsed:.3f} seconds")

        return results


# Create object without loading the model - similar to face_recognizer pattern
object_detector = ObjectDetector()
