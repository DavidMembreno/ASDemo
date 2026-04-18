# tts.py — ASDemo
import subprocess
import os
import random
import threading
from config import PIPER_EXE, PIPER_MODEL, PIPER_SPEAKER, OUTPUT_WAV
import time

_has_greeted = False
_left_at = 0
REENTRY_COOLDOWN = 25  # seconds after leaving before next greeting is allowed

GREETINGS = [
    "Hey there! Welcome to CLU Computer Science.",
    "Hi! Come check out what we are building.",
    "Welcome! This system is detecting you in real time.",
    "Hello! You have been spotted by our AI.",
    "Hey, welcome to the CLU CS demo table.",
    "Hi there! Ask us anything about the CS program.",
    "Welcome! That bounding box is our YOLO model saying hello.",
]

_muted   = False
_speaking = False
_last_greeting = ""
_lock    = threading.Lock()

def is_muted():
    return _muted

def set_muted(state: bool):
    global _muted
    with _lock:
        _muted = state

def speak(text: str):
    global _speaking
    with _lock:
        _speaking = True
    try:
        subprocess.run(
            [PIPER_EXE, "--model", PIPER_MODEL,
             "--speaker", str(PIPER_SPEAKER),
             "--output_file", OUTPUT_WAV],
            input=text.encode(),
            stderr=subprocess.DEVNULL
        )
        os.system(f'powershell -c (New-Object Media.SoundPlayer \'{OUTPUT_WAV}\').PlaySync()')
    finally:
        with _lock:
            _speaking = False

def notify_person_entered():
    global _has_greeted, _left_at
    with _lock:
        if _muted or _speaking or _has_greeted:
            return
        if _left_at > 0 and (time.time() - _left_at) < REENTRY_COOLDOWN:
            return
        _has_greeted = True

    available = [g for g in GREETINGS if g != _last_greeting]
    text = random.choice(available)
    globals()['_last_greeting'] = text
    print(f"[TTS] {text}")
    threading.Thread(target=speak, args=(text,), daemon=True).start()

def notify_person_left():
    global _has_greeted, _left_at
    with _lock:
        _has_greeted = False
        _left_at = time.time()