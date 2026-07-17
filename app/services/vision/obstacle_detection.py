class ObstacleNavigator:
    """
    Navigation engine for visually impaired users.
    """

    PRIORITY = [
        # Immediate collision risks
        "wall",
        "pole",
        "stairs",

        # Moving dangerous objects
        "car",
        "bus",
        "truck",
        "motorcycle",
        "bicycle",

        # People and animals
        "person",
        "dog",
        "cat",

        # Indoor obstacles
        "chair",
        "bench",
        "table",
    ]
    DANGER_OBJECTS = {
        "person",
        "car",
        "bus",
        "truck",
        "motorcycle",
        "bicycle",
        "dog",
        "cat",
        "stairs",
         "wall",
         "pole",
    }

    def analyze(self, detections):

        if not detections:
            return "Path is clear. Continue straight."

        detections.sort(
            key=lambda x: (
                self.PRIORITY.index(x["label"])
                if x["label"] in self.PRIORITY
                else 999
            )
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

        messages = []

        # --------------------------
        # Dangerous obstacle ahead
        # --------------------------

        for obj in center:

            if (
                obj["label"] in self.DANGER_OBJECTS
                and obj["distance"] == "very close"
            ):

                if not left:
                    messages.append(
                        f"Warning! {obj['label']} directly ahead. Move left."
                    )

                elif not right:
                    messages.append(
                        f"Warning! {obj['label']} directly ahead. Move right."
                    )

                else:
                    messages.append(
                        f"Warning! {obj['label']} ahead. Stop and wait."
                    )

                break

        # --------------------------
        # Obstacle ahead
        # --------------------------

        if not messages:

            for obj in center:

                if obj["distance"] == "close":

                    if not left:
                        messages.append(
                            f"{obj['label']} ahead. Move slightly left."
                        )

                    elif not right:
                        messages.append(
                            f"{obj['label']} ahead. Move slightly right."
                        )

                    else:
                        messages.append(
                            f"{obj['label']} ahead. Proceed carefully."
                        )

                    break

        # --------------------------
        # Left side
        # --------------------------

        if left:

            names = ", ".join(obj["label"] for obj in left)

            messages.append(
                f"On your left: {names}."
            )

        # --------------------------
        # Right side
        # --------------------------

        if right:

            names = ", ".join(obj["label"] for obj in right)

            messages.append(
                f"On your right: {names}."
            )

        # --------------------------
        # Safe center
        # --------------------------

        if (
            not messages
            and center
        ):

            names = ", ".join(
                obj["label"] for obj in center
            )

            messages.append(
                f"{names} ahead."
            )

        if messages:
            return " ".join(messages)

        return "Path is clear. Continue straight."


navigator = ObstacleNavigator()