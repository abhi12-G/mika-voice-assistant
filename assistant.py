import os
import asyncio
import datetime
import tempfile
import webbrowser

import edge_tts
import pygame
import speech_recognition as sr
from google import genai
from google.genai import types

from memory import Memory
from tools import change_volume, take_screenshot, get_battery
from wake import WakeWord

BASE = os.path.dirname(os.path.abspath(__file__))
APPS = {"notepad": "notepad", "calculator": "calc", "chrome": "chrome"}
memory = Memory()

def open_website(url: str) -> str:
    """Open a website. Also use for YouTube or Google searches."""
    if not url.startswith("https://"):
        return "Only https links are allowed"
    webbrowser.open(url)
    return "Website opened"

def open_app(name: str) -> str:
    """Open a laptop app: notepad, calculator or chrome."""
    app = APPS.get(name.lower())
    if not app:
        return "App not allowed"
    os.startfile(app)
    return "App opened"

def get_datetime() -> str:
    """Get the current date and time."""
    return datetime.datetime.now().strftime("%d %B %Y, %I:%M %p")

def remember(fact: str) -> str:
    """Save a fact when the user asks you to remember something."""
    memory.save(fact)
    return "Saved"

class Speaker:
    def __init__(self, voice="hi-IN-SwaraNeural"):
        self.voice = voice
        pygame.mixer.init()

    def speak(self, text):
        print("Mika:", text)
        path = os.path.join(tempfile.gettempdir(), "mika_voice.mp3")
        try:
            asyncio.run(edge_tts.Communicate(text, self.voice).save(path))
            pygame.mixer.music.load(path)
            pygame.mixer.music.play()
            while pygame.mixer.music.get_busy():
                pygame.time.wait(100)
            pygame.mixer.music.unload()
        except Exception as e:
            print("Voice error:", e)

class Listener:
    def __init__(self):
        self.recognizer = sr.Recognizer()
        self.recognizer.pause_threshold = 0.6
        with sr.Microphone() as source:
            self.recognizer.adjust_for_ambient_noise(source, duration=1)

    def listen(self):
        with sr.Microphone() as source:
            print("Listening...")
            try:
                audio = self.recognizer.listen(source, timeout=5, phrase_time_limit=7)
                text = self.recognizer.recognize_google(audio, language="en-IN").lower()
                print("You:", text)
                return text
            except (sr.WaitTimeoutError, sr.UnknownValueError):
                return ""
            except sr.RequestError:
                print("Internet check karo")
                return ""

class Brain:
    MODELS = ["gemini-3.5-flash-lite", "gemini-3.8-flash"]

    def __init__(self):
        with open(os.path.join(BASE, "key.txt"), encoding="utf-8-sig") as f:
            self.client = genai.Client(api_key=f.read().strip())
        self.history = []

    def think(self, question):
        config = types.GenerateContentConfig(
            system_instruction=(
                "You are Mika, a female voice assistant. Reply in casual Hinglish, "
                "Hindi words in Devanagari, English words in English. "
                "Keep replies short. No emojis or markdown. Use tools to do tasks. "
                "Things you remember about the user: " + memory.load()
            ),
            tools=[open_website, open_app, get_datetime, remember,
                   change_volume, take_screenshot, get_battery],
        )
        for model in self.MODELS:
            try:
                chat = self.client.chats.create(
                    model=model, config=config, history=self.history)
                reply = chat.send_message(question).text
                self.history = chat.get_history()
                return reply or "हो गया"
            except Exception as e:
                print("AI error:", model, e)
        return "Sorry, AI अभी busy है"

class Mika:
    def __init__(self):
        self.speaker = Speaker()
        self.listener = Listener()
        self.brain = Brain()
        self.wake = WakeWord()

    def run(self):
        self.speaker.speak("Hello Abhimesh, मैं Mika हूँ।")
        while True:
            command = self.wake.extract(self.listener.listen())
            if command is None:
                continue
            if command in ("stop", "exit", "bye"):
                self.speaker.speak("Bye, फिर मिलते हैं")
                break
            if command:
                self.speaker.speak(self.brain.think(command))
            else:
                self.speaker.speak("हाँ, बोलिए")

if __name__ == "__main__":
    Mika().run()