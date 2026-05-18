"""
View: Voice output using text-to-speech.
Runs TTS in a background thread to avoid blocking the camera feed.
"""

import threading
import time
import pyttsx3
from config import settings


class VoiceView:
    def __init__(self):
        self._engine = pyttsx3.init()
        self._engine.setProperty("rate", settings.VOICE_RATE)
        self._last_announced = {}   # {text: timestamp}
        self._lock = threading.Lock()
        self._queue = []
        self._running = True
        self._thread = threading.Thread(target=self._worker, daemon=True)
        self._thread.start()

    def announce(self, text):
        """
        Queue a text announcement.
        Respects cooldown: won't repeat the same text within VOICE_COOLDOWN seconds.
        """
        now = time.time()
        last = self._last_announced.get(text, 0)

        if now - last < settings.VOICE_COOLDOWN:
            return

        self._last_announced[text] = now

        with self._lock:
            self._queue.append(text)

    def announce_face(self, name):
        """Announce a recognized person."""
        if name and name != "Unknown":
            self.announce(f"I see {name}")

    def announce_object(self, label):
        """Announce a detected object."""
        self.announce(f"{label} detected")

    def _worker(self):
        """Background thread: process the speech queue."""
        while self._running:
            text = None
            with self._lock:
                if self._queue:
                    text = self._queue.pop(0)

            if text:
                try:
                    self._engine.say(text)
                    self._engine.runAndWait()
                except RuntimeError:
                    # Engine might be busy, skip this one
                    pass
            else:
                time.sleep(0.1)

    def shutdown(self):
        """Stop the voice engine."""
        self._running = False
        self._thread.join(timeout=2)
        try:
            self._engine.stop()
        except Exception:
            pass
