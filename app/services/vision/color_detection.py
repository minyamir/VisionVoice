import cv2
import numpy as np


class ColorDetector:
    """
    Detect colored objects and draw bounding boxes.
    """

    COLORS = {

        "red": (
            np.array([0, 120, 70]),
            np.array([10, 255, 255])
        ),

        "green": (
            np.array([35, 50, 50]),
            np.array([85, 255, 255])
        ),

        "blue": (
            np.array([90, 50, 50]),
            np.array([130, 255, 255])
        ),

        "yellow": (
            np.array([20, 100, 100]),
            np.array([35, 255, 255])
        ),

        "orange": (
            np.array([10, 100, 100]),
            np.array([20, 255, 255])
        ),

        "black": (
            np.array([0, 0, 0]),
            np.array([180, 255, 50])
        ),

        "white": (
            np.array([0, 0, 200]),
            np.array([180, 40, 255])
        ),
    }


    def detect(self, frame):

        hsv = cv2.cvtColor(
            frame,
            cv2.COLOR_BGR2HSV
        )

        detections = []


        for color, (lower, upper) in self.COLORS.items():

            mask = cv2.inRange(
                hsv,
                lower,
                upper
            )


            contours, _ = cv2.findContours(
                mask,
                cv2.RETR_EXTERNAL,
                cv2.CHAIN_APPROX_SIMPLE
            )


            for contour in contours:

                area = cv2.contourArea(contour)


                # Ignore small noise
                if area < 800:
                    continue


                x, y, w, h = cv2.boundingRect(contour)


                detections.append(
                    {
                        "color": color,
                        "bbox": (
                            x,
                            y,
                            w,
                            h
                        )
                    }
                )


        return detections



    def draw(self, frame, detections):

        for obj in detections:

            color = obj["color"]

            x, y, w, h = obj["bbox"]


            # Draw border
            cv2.rectangle(
                frame,
                (x, y),
                (x+w, y+h),
                (0,255,255),
                2
            )


            # Color label above object
            cv2.putText(
                frame,
                color,
                (x, y-10),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (0,255,255),
                2
            )


        return frame



color_detector = ColorDetector()