# config.py — ASDemo
# Change these values when moving to the Pi

import os

# --- Paths ---
PIPER_EXE     = r"C:\piper\piper.exe"
PIPER_MODEL   = r"C:\piper\models\en_US-libritts_r-medium.onnx"
PIPER_SPEAKER = 836  # p2201 from libritts
OUTPUT_WAV    = r"C:\piper\temp_greeting.wav"

# --- Camera ---
CAMERA_INDEX  = 0  # change to 1 if webcam isn't default

# --- YOLO ---
YOLO_MODEL    = "yolov8n.pt"  # downloads automatically on first run
CONFIDENCE    = 0.5

# --- Detection behavior ---
GREETING_COOLDOWN = 15  # seconds between greetings
PERSON_CLASS_ID   = 0   # COCO class 0 = person

# --- Server ---
HOST = "0.0.0.0"
PORT = 5000