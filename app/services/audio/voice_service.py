import asyncio
import edge_tts
import uuid
import pygame
import os


class VoiceService:
    """
    Text To Speech service
    """

    def __init__(self):
        self.voice = "en-US-AriaNeural"

        pygame.mixer.init()


    def speak(self, text):

        if not text:
            return


        filename = f"voice_{uuid.uuid4()}.mp3"


        async def generate():

            communicate = edge_tts.Communicate(
                text,
                self.voice
            )

            await communicate.save(filename)


        asyncio.run(generate())


        pygame.mixer.music.load(filename)

        pygame.mixer.music.play()


        while pygame.mixer.music.get_busy():

            pygame.time.Clock().tick(10)


        pygame.mixer.music.unload()


        os.remove(filename)



voice_service = VoiceService()