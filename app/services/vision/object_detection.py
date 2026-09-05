from ultralytics import YOLO
import torch
import os
import time


class ObjectDetector:

    def __init__(self):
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

        self.model = YOLO("yolov8n.pt")

        print("YOLO model loaded successfully.")

    def detect(self, frame):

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


object_detector = ObjectDetector()