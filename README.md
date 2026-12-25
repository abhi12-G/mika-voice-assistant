# Mika - AI Voice Assistant

Hinglish voice assistant for Windows, built with Python and Gemini.

## Features
- Wake word: say "Mika" to start, "so jao" to sleep
- Opens websites and apps, controls volume
- Screenshot, battery, date and time
- Remembers facts, simple Tkinter GUI

## Setup (Python 3.13)
```
py -3.13 -m venv venv
.\venv\Scripts\python.exe -m pip install -r requirements.txt
```
Create `key.txt` with your Gemini API key, then run:
```
.\venv\Scripts\python.exe gui.py
```