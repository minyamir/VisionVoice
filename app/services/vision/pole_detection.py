import cv2


class PoleDetector:

    def detect(self, frame):

        detections = []

        gray = cv2.cvtColor(
            frame,
            cv2.COLOR_BGR2GRAY
        )

        edges = cv2.Canny(
            gray,
            50,
            150
        )


        contours, _ = cv2.findContours(
            edges,
            cv2.RETR_EXTERNAL,
            cv2.CHAIN_APPROX_SIMPLE
        )


        height, width = frame.shape[:2]


        for contour in contours:

            x, y, w, h = cv2.boundingRect(contour)


            # Detect tall narrow objects
            if (
                h > height * 0.4
                and w < width * 0.15
            ):

                center_x = x + w / 2


                if center_x < width / 3:
                    position = "left"

                elif center_x > width * 2 / 3:
                    position = "right"

                else:
                    position = "center"


                detections.append(
                    {
                        "label": "pole",
                        "confidence": 0.70,
                        "position": position,
                        "distance": "close"
                    }
                )

                break


        return detections



pole_detector = PoleDetector()