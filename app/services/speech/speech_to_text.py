import speech_recognition as sr


class SpeechToText:
    """
    Handles microphone input and converts speech to text.
    """

    def __init__(self):

        self.recognizer = sr.Recognizer()

        # Microphone settings
        self.recognizer.energy_threshold = 300
        self.recognizer.dynamic_energy_threshold = True

        # How long to wait for speech to start
        self.pause_threshold = 0.8


    # ==================================================
    # LISTEN
    # ==================================================

    def listen(self):

        with sr.Microphone() as source:

            print()
            print("--------------------------------")
            print("MICROPHONE")
            print("--------------------------------")

            print("Adjusting for background noise...")

            self.recognizer.adjust_for_ambient_noise(
                source,
                duration=1
            )

            print("Listening...")
            print("Speak now.")

            try:

                audio = self.recognizer.listen(
                    source,
                    timeout=5,
                    phrase_time_limit=10
                )

            except sr.WaitTimeoutError:

                print("No speech detected.")

                return None


        # ==================================================
        # SPEECH RECOGNITION
        # ==================================================

        print("Processing speech...")

        try:

            text = self.recognizer.recognize_google(
                audio
            )

            text = text.strip()

            print()
            print("YOU SAID:")
            print(text)

            return text


        except sr.UnknownValueError:

            print("Sorry, I could not understand the speech.")

            return None


        except sr.RequestError as error:

            print(
                "Speech recognition service error:"
            )

            print(error)

            return None


# ======================================================
# GLOBAL SPEECH-TO-TEXT OBJECT
# ======================================================

speech_to_text = SpeechToText()