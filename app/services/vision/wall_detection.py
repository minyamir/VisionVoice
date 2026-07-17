import cv2


class WallDetector:


    def detect(self, frame):

        gray = cv2.cvtColor(
            frame,
            cv2.COLOR_BGR2GRAY
        )


        edges = cv2.Canny(
            gray,
            50,
            150
        )


        edge_ratio = (
            cv2.countNonZero(edges)
            /
            (frame.shape[0] * frame.shape[1])
        )


        detections = []


        # Large flat surface assumption
        if edge_ratio < 0.05:

            detections.append(
                {
                    "label": "wall",
                    "confidence": 0.7,
                    "position": "center",
                    "distance": "close"
                }
            )


        return detections



wall_detector = WallDetector()