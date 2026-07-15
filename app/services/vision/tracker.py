import time


class ObstacleTracker:

    def __init__(self):
        self.last_message = ""
        self.last_time = 0

        # seconds before repeating the same message
        self.cooldown = 4

    def should_speak(self, message):

        now = time.time()

        # Different message -> speak immediately
        if message != self.last_message:
            self.last_message = message
            self.last_time = now
            return True

        # Same message but cooldown expired
        if now - self.last_time > self.cooldown:
            self.last_time = now
            return True

        return False


tracker = ObstacleTracker()