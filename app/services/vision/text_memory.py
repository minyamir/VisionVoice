import time


class TextMemory:
    """
    Prevents repeating the same OCR text again and again.

    Example:
    OCR detects:
    "Emergency Exit"

    First time:
    Speak ✅

    Next few seconds:
    Ignore ❌
    """

    def __init__(self, cooldown=10):
        self.last_text = ""
        self.last_time = 0
        self.cooldown = cooldown


    def should_speak(self, text):
        """
        Returns True if text should be spoken.
        Returns False if it is repeated too soon.
        """

        current_time = time.time()


        # Empty text
        if not text:
            return False


        # Same text inside cooldown period
        if (
            text == self.last_text
            and current_time - self.last_time < self.cooldown
        ):
            return False


        # New text or cooldown finished
        self.last_text = text
        self.last_time = current_time

        return True



text_memory = TextMemory()
