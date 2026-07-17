import cv2
import numpy as np


class ColorDetector:
    """
    Detect dominant colors in objects or scene.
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


        detected_colors = []


        for color, (lower, upper) in self.COLORS.items():

            mask = cv2.inRange(
                hsv,
                lower,
                upper
            )

            pixels = cv2.countNonZero(mask)


            # Ignore tiny areas
            if pixels > 500:

                detected_colors.append(
                    {
                        "color": color,
                        "area": pixels
                    }
                )


        return detected_colors



color_detector = ColorDetector()