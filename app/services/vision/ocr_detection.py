import easyocr


class OCRDetector:
    """
    OCR (Optical Character Recognition)

    Reads text from images captured by the camera.
    """


    def __init__(self):

        # Load OCR model once
        self.reader = easyocr.Reader(
            ['en'],
            gpu=False
        )


    def detect(self, frame):
        """
        Detect text from a camera frame.

        Returns:
        [
            {
                "text": "...",
                "confidence": 0.95,
                "bbox": [...]
            }
        ]
        """


        results = self.reader.readtext(frame)


        detections = []


        for bbox, text, confidence in results:


            # Ignore bad OCR results
            if confidence < 0.4:
                continue


            detections.append(
                {
                    "text": text,
                    "confidence": round(float(confidence), 2),
                    "bbox": bbox
                }
            )


        return detections



ocr_detector = OCRDetector()