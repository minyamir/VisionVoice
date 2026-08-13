import asyncio
import edge_tts
import uuid
import pygame
import os


class VoiceService:
    """
    Text To Speech service.

    Uses Microsoft Edge TTS to generate speech
    and pygame to play the generated audio.
    """

    def __init__(self):

        self.voice = "en-US-AriaNeural"

        pygame.mixer.init()


    def speak(self, text):

        if not text:
            return


        filename = f"voice_{uuid.uuid4()}.mp3"


        try:

            # ----------------------------------------
            # Generate speech
            # ----------------------------------------

            async def generate():

                communicate = edge_tts.Communicate(
                    text,
                    self.voice
                )

                await communicate.save(
                    filename
                )


            asyncio.run(
                generate()
            )


            # ----------------------------------------
            # Play speech
            # ----------------------------------------

            pygame.mixer.music.load(
                filename
            )

            pygame.mixer.music.play()


            while pygame.mixer.music.get_busy():

                pygame.time.Clock().tick(10)


            pygame.mixer.music.unload()


        except Exception as e:

            print(
                f"VOICE ERROR: {e}"
            )

            print(
                "Voice generation failed."
            )


        finally:

            # ----------------------------------------
            # Delete temporary MP3
            # ----------------------------------------

            if os.path.exists(filename):

                try:

                    os.remove(filename)

                except Exception:

                    pass


# ------------------------------------------------
# Global voice service
# ------------------------------------------------

voice_service = VoiceService()