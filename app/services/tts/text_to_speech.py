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

        # Remember the last spoken message
        self.last_text = ""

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
        Speak only the latest message.
        Ignore duplicates and remove outdated messages.
        """

        # Don't repeat the same message
        if text == self.last_text:
            return

        self.last_text = text

        # Remove old queued messages
        try:
            while True:
                self.queue.get_nowait()
                self.queue.task_done()
        except queue.Empty:
            pass

        # Queue the latest message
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