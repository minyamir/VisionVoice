class ObjectPriority:
    """
    Filters and ranks detected objects for navigation.

    Important:
    - Dangerous objects are always considered.
    - Normal objects are only mentioned when useful.
    - Small objects are ignored during navigation.
    """

    # Objects that can affect walking safety
    HIGH_PRIORITY = {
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
        "door",
        "wall",
        "pole",
    }


    # Objects that can be useful but are not urgent
    MEDIUM_PRIORITY = {
        "backpack",
        "suitcase",
        "bottle",
        "cup",
        "laptop",
        "book",
    }


    # Objects we normally ignore during navigation
    LOW_PRIORITY = {
        "remote",
        "cell phone",
        "mouse",
        "keyboard",
        "fork",
        "knife",
        "spoon",
    }


    def filter(self, detections):
        """
        Input:
        [
            {
                "label": "person",
                "confidence": 0.93,
                "position": "center",
                "distance": "very close"
            }
        ]

        Output:
        filtered detections
        """

        important = []

        for obj in detections:

            label = obj["label"]


            # Always keep dangerous objects
            if label in self.HIGH_PRIORITY:
                important.append(obj)


            # Keep medium objects only if close
            elif label in self.MEDIUM_PRIORITY:

                if obj["distance"] in [
                    "close",
                    "very close"
                ]:
                    important.append(obj)


            # Ignore low priority objects
            else:
                continue


        return important



    def get_level(self, label):

        if label in self.HIGH_PRIORITY:
            return "high"

        elif label in self.MEDIUM_PRIORITY:
            return "medium"

        else:
            return "low"



# Singleton
object_priority = ObjectPriority()