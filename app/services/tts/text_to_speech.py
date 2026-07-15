import asyncio
import os
import queue
import threading
import uuid

import edge_tts
import pygame


class TextToSpeech:

    def __init__(self):
        self.voice = "en-US-AriaNeural"

        os.makedirs("temp", exist_ok=True)

        pygame.mixer.init()

        self.queue = queue.Queue()

        self.worker = threading.Thread(
            target=self._worker,
            daemon=True
        )
        self.worker.start()

    async def _save(self, text, filename):

        communicate = edge_tts.Communicate(
            text=text,
            voice=self.voice,
        )

        await communicate.save(filename)

    def speak(self, text):
        """
        Add speech to the queue.
        Camera continues running while speaking.
        """
        self.queue.put(text)

    def _worker(self):

        while True:

            text = self.queue.get()

            filename = f"temp/{uuid.uuid4()}.mp3"

            try:
                asyncio.run(self._save(text, filename))

                pygame.mixer.music.load(filename)
                pygame.mixer.music.play()

                while pygame.mixer.music.get_busy():
                    pygame.time.wait(50)

                pygame.mixer.music.unload()

            except Exception as e:
                print("TTS Error:", e)

            finally:
                try:
                    if os.path.exists(filename):
                        os.remove(filename)
                except Exception:
                    pass

                self.queue.task_done()


tts = TextToSpeech()