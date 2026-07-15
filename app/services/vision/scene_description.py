class SceneAnalyzer:
    """
    Converts YOLO detection results into structured scene information.
    """

    def describe(self, results):
        """
        Parameters
        ----------
        results : list
            YOLO Results returned by object_detector.detect(frame)

        Returns
        -------
        list
            Example:
            [
                {
                    "label": "person",
                    "confidence": 0.94,
                    "position": "left",
                    "distance": "close"
                }
            ]
        """

        descriptions = []

        if not results:
            return descriptions

        result = results[0]

        # Original image size
        height, width = result.orig_shape

        for box in result.boxes:

            cls = int(box.cls[0])
            conf = float(box.conf[0])

            label = result.names[cls]

            x1, y1, x2, y2 = box.xyxy[0]

            x1 = float(x1)
            y1 = float(y1)
            x2 = float(x2)
            y2 = float(y2)

            # ------------------------
            # Position
            # ------------------------

            center_x = (x1 + x2) / 2

            if center_x < width / 3:
                position = "left"

            elif center_x > (width * 2 / 3):
                position = "right"

            else:
                position = "center"

            # ------------------------
            # Distance Estimation
            # ------------------------

            box_width = x2 - x1
            ratio = box_width / width

            if ratio >= 0.50:
                distance = "very close"

            elif ratio >= 0.25:
                distance = "close"

            else:
                distance = "far"

            descriptions.append(
                {
                    "label": label,
                    "confidence": round(conf, 2),
                    "position": position,
                    "distance": distance,
                }
            )

        return descriptions


# Singleton instance
scene_analyzer = SceneAnalyzer()