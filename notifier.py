import os
from pathlib import Path

import pyttsx3


class Notifier:
    def __init__(self):
        cache_dir = Path(__file__).resolve().parent / ".comtypes_cache"
        cache_dir.mkdir(exist_ok=True)
        os.environ["COMTYPES_CACHE"] = str(cache_dir)

        self.engine = pyttsx3.init(driverName="sapi5")
        voices = self.engine.getProperty("voices")
        if voices:
            self.engine.setProperty("voice", voices[0].id)

    def speak(self, message):
        self.engine.say(message)
        self.engine.runAndWait()

    def send_reminder(self, message):
        self.speak(message)
