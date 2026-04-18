# main.py — ASDemo
import cv2
import time
import threading
from collections import deque
from flask import Flask, Response, render_template, jsonify

from config import (
    CAMERA_INDEX, YOLO_MODEL, CONFIDENCE,
    PERSON_CLASS_ID, HOST, PORT
)
from tts import is_muted, set_muted, notify_person_entered, notify_person_left

app = Flask(__name__)

model = __import__('ultralytics').YOLO(YOLO_MODEL)
cap = cv2.VideoCapture(CAMERA_INDEX)

# --- State ---
frame_lock = threading.Lock()
latest_frame = None
fps_history = deque(maxlen=60)
current_fps = 0.0
detection_count = 0
person_present = False

# --- Detection loop ---
def detection_loop():
    global latest_frame, current_fps, detection_count, person_present

    while True:
        t0 = time.time()
        ret, frame = cap.read()
        if not ret:
            continue

        results = model(frame, conf=CONFIDENCE, verbose=False)[0]
        person_in_frame = False
        detection_count = 0

        for box in results.boxes:
            cls_id = int(box.cls[0])
            conf = float(box.conf[0])
            label = model.names[cls_id]
            x1, y1, x2, y2 = map(int, box.xyxy[0])
            detection_count += 1

            color = (8, 203, 255) if cls_id == PERSON_CLASS_ID else (96, 35, 59)

            cv2.rectangle(frame, (x1, y1), (x2, y2), color, 2)
            cv2.putText(
                frame, f"{label} {conf:.2f}",
                (x1, y1 - 8),
                cv2.FONT_HERSHEY_SIMPLEX, 0.6, color, 2
            )

            if cls_id == PERSON_CLASS_ID:
                person_in_frame = True

        if person_in_frame and not person_present:
            person_present = True
            notify_person_entered()

        if not person_in_frame and person_present:
            person_present = False
            notify_person_left()

        elapsed = time.time() - t0
        fps = 1.0 / elapsed if elapsed > 0 else 0
        current_fps = round(fps, 1)
        fps_history.append(current_fps)

        with frame_lock:
            latest_frame = frame.copy()

# --- MJPEG stream ---
def generate():
    while True:
        with frame_lock:
            if latest_frame is None:
                continue
            _, buffer = cv2.imencode('.jpg', latest_frame)
            frame_bytes = buffer.tobytes()
        yield (b'--frame\r\n'
               b'Content-Type: image/jpeg\r\n\r\n' + frame_bytes + b'\r\n')
        time.sleep(0.03)

# --- Routes ---
@app.route('/')
def index():
    return render_template('index.html')

@app.route('/video')
def video():
    return Response(generate(), mimetype='multipart/x-mixed-replace; boundary=frame')

@app.route('/stats')
def stats():
    return jsonify({
        "fps": current_fps,
        "fps_history": list(fps_history),
        "detections": detection_count,
        "muted": is_muted(),
        "person": person_present
    })

@app.route('/mute', methods=['POST'])
def mute():
    set_muted(True)
    return jsonify({"status": "muted"})

@app.route('/unmute', methods=['POST'])
def unmute():
    set_muted(False)
    return jsonify({"status": "unmuted"})

# --- Entry point ---
if __name__ == '__main__':
    t = threading.Thread(target=detection_loop, daemon=True)
    t.start()
    app.run(host=HOST, port=PORT, threaded=True)