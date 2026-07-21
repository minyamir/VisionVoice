from ultralytics import YOLO


class CurrencyDetector:
    """
    Currency recognition module using a trained YOLO11 classification model.
    """

    def __init__(self):

        # Load your trained model
        self.model = YOLO(
            "runs/classify/runs/currency/birr_classifier/weights/best.pt"
        )

    def detect(self, frame):

        results = self.model.predict(
            source=frame,
            verbose=False
        )

        probs = results[0].probs

        if probs is None:
            return {
                "currency": None,
                "value": None,
                "confidence": 0
            }

        class_id = probs.top1
        confidence = float(probs.top1conf)

        class_name = results[0].names[class_id]

        return {
            "currency": "Ethiopian Birr",
            "value": class_name,
            "confidence": round(confidence * 100, 2)
        }


currency_detector = CurrencyDetector()