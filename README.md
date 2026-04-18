# ASDemo — CLU CS Live Object Detection

Real-time object detection with voice greeting, built for Admitted Students Day.
Runs YOLOv8n on a webcam feed, streams annotated video to a browser, and greets
visitors via Piper TTS.

---

## Requirements

- Windows 10/11
- Python 3.11+ (https://python.org/downloads — check "Add to PATH")
- Piper TTS (see below)

---

## Setup

### 1. Clone the repo
git clone https://github.com/DavidMembreno/ASDemo.git
cd ASDemo

### 2. Install Python dependencies
python -m pip install -r requirements.txt

### 3. Install Piper
Download and extract to C:\piper:
https://github.com/rhasspy/piper/releases

Download the voice model into C:\piper\models:
- en_US-libritts_r-medium.onnx
- en_US-libritts_r-medium.onnx.json
https://huggingface.co/rhasspy/piper-voices/tree/main/en/en_US/libritts_r/medium

### 4. Configure
Open config.py and verify:
- CAMERA_INDEX = 0  (built-in laptop camera)
- PIPER_SPEAKER = 836  (voice p2201)

### 5. Run
python main.py

Open browser to: http://localhost:5000

---

## Controls
- Mute / Unmute voice via the sidebar buttons
- Person detected once per visit — 25 second cooldown before re-greeting

---

## File Structure
ASDemo/
├── main.py         # YOLO detection + Flask stream
├── tts.py          # Piper TTS + greeting logic
├── config.py       # All paths and settings
├── requirements.txt
├── templates/
│   └── index.html  # Browser UI
└── static/
    └── logo_shield.png