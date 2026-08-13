import time


class FaceMemory:
    """
    Multi-person face recognition memory.

    Each person has independent:
    - consecutive recognition count
    - last announcement time

    A person is announced only after being recognized
    for the required number of consecutive frames.
    """

    def __init__(
        self,
        required_frames=5,
        cooldown=60
    ):

        self.required_frames = required_frames
        self.cooldown = cooldown

        # -----------------------------------------
        # Memory for each person
        #
        # {
        #     "minyamir": {
        #         "count": 3,
        #         "last_announced": 0
        #     },
        #     "surafel": {
        #         "count": 2,
        #         "last_announced": 0
        #     }
        # }
        # -----------------------------------------

        self.people = {}


    def update(self, name):
        """
        Process one recognized person.

        Returns the person's name when they should
        be announced.

        Returns None otherwise.
        """

        # -----------------------------------------
        # Ignore Unknown
        # -----------------------------------------

        if name == "Unknown":
            return None


        # -----------------------------------------
        # Create memory for new person
        # -----------------------------------------

        if name not in self.people:

            self.people[name] = {
                "count": 0,
                "last_announced": 0
            }


        person = self.people[name]


        # -----------------------------------------
        # Increase recognition count
        # -----------------------------------------

        person["count"] += 1

        print(
            f"{name} count = "
            f"{person['count']}"
        )


        # -----------------------------------------
        # Need enough frames
        # -----------------------------------------

        if person["count"] < self.required_frames:

            return None


        # -----------------------------------------
        # Check cooldown
        # -----------------------------------------

        now = time.time()

        last_time = person["last_announced"]


        if now - last_time < self.cooldown:

            return None


        # -----------------------------------------
        # Announce
        # -----------------------------------------

        person["last_announced"] = now

        # Reset counter after announcement
        person["count"] = 0


        return name


    def reset(self):
        """
        Clear all face memory.
        """

        self.people.clear()