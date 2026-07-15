class ObstacleNavigator:
    """
    Navigation engine for visually impaired users.

    Input:
        detections = [
            {
                "label": "person",
                "confidence": 0.93,
                "position": "center",
                "distance": "very close"
            },
            ...
        ]

    Output:
        Spoken navigation instructions.
    """

    # Highest priority first
    PRIORITY = [
        "person",
        "car",
        "bus",
        "truck",
        "motorcycle",
        "bicycle",
        "dog",
        "cat",
        "chair",
        "bench",
        "table",
        "stairs",
        "wall",
        "pole",
    ]

    DANGER_OBJECTS = {
        "person",
        "car",
        "bus",
        "truck",
        "motorcycle",
        "bicycle",
        "dog",
    }

    def analyze(self, detections):

        if not detections:
            return "Path is clear. Continue straight."

        # Sort detections by danger
        detections.sort(
            key=lambda x: self.PRIORITY.index(x["label"])
            if x["label"] in self.PRIORITY
            else 999
        )

        left = []
        center = []
        right = []

        for obj in detections:

            item = {
                "label": obj["label"],
                "distance": obj["distance"],
            }

            if obj["position"] == "left":
                left.append(item)

            elif obj["position"] == "center":
                center.append(item)

            else:
                right.append(item)

        # -------------------------------------------------
        # Immediate danger in front
        # -------------------------------------------------

        for obj in center:

            if (
                obj["label"] in self.DANGER_OBJECTS
                and obj["distance"] == "very close"
            ):

                if len(left) == 0:
                    return (
                        f"Warning! {obj['label']} directly ahead. "
                        f"Move left."
                    )

                elif len(right) == 0:
                    return (
                        f"Warning! {obj['label']} directly ahead. "
                        f"Move right."
                    )

                else:
                    return (
                        f"Warning! {obj['label']} ahead. "
                        f"Stop and wait."
                    )

        # -------------------------------------------------
        # Close obstacle in front
        # -------------------------------------------------

        for obj in center:

            if obj["distance"] == "close":

                if len(left) == 0:
                    return (
                        f"{obj['label']} ahead. "
                        f"Move slightly left."
                    )

                elif len(right) == 0:
                    return (
                        f"{obj['label']} ahead. "
                        f"Move slightly right."
                    )

                else:
                    return (
                        f"{obj['label']} ahead. "
                        f"Proceed carefully."
                    )

        # -------------------------------------------------
        # Left only
        # -------------------------------------------------

        if left and not center and not right:

            names = ", ".join(obj["label"] for obj in left)

            return (
                f"{names} on your left. "
                f"Keep walking."
            )

        # -------------------------------------------------
        # Right only
        # -------------------------------------------------

        if right and not center and not left:

            names = ", ".join(obj["label"] for obj in right)

            return (
                f"{names} on your right. "
                f"Keep walking."
            )

        # -------------------------------------------------
        # Left and right occupied
        # -------------------------------------------------

        if left and right and not center:

            left_names = ", ".join(
                obj["label"] for obj in left
            )

            right_names = ", ".join(
                obj["label"] for obj in right
            )

            return (
                f"Left: {left_names}. "
                f"Right: {right_names}. "
                f"Path ahead is clear."
            )

        # -------------------------------------------------
        # Center only
        # -------------------------------------------------

        if center:

            names = ", ".join(
                obj["label"] for obj in center
            )

            return (
                f"{names} ahead. "
                f"Proceed carefully."
            )

        return "Path is clear. Continue straight."


navigator = ObstacleNavigator()