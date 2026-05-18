"""
Central configuration for the AI Smart Glasses system.
All tunable parameters live here.
"""

import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# ── Camera ──────────────────────────────────────────────
CAMERA_SOURCE = 0                # 0 = default webcam, or RTSP/HTTP URL string
CAMERA_WIDTH = 640
CAMERA_HEIGHT = 480
CAMERA_FPS = 30

# ── Face Recognition ───────────────────────────────────
FACE_DB_PATH = os.path.join(BASE_DIR, "data", "users_db.json")
FACE_TOLERANCE = 0.5             # lower = stricter matching
ENROLLMENT_SHOTS = 5             # photos to capture per person
FACE_MODEL = "hog"               # "hog" (CPU fast) or "cnn" (GPU accurate)

# ── Object Detection (YOLO) ────────────────────────────
YOLO_MODEL_PATH = os.path.join(BASE_DIR, "models", "yolov8n.pt")
YOLO_CONFIDENCE = 0.45
ALLOWED_CLASSES = [
    "person", "chair", "couch", "bed", "dining table",
    "toilet", "tv", "laptop", "cell phone", "book",
    "cup", "bottle", "knife", "scissors", "door",
    "cat", "dog", "car", "bicycle", "motorcycle",
]

# ── Voice Output ───────────────────────────────────────
VOICE_RATE = 160                 # words per minute
VOICE_COOLDOWN = 3.0             # seconds before repeating same announcement
VOICE_LANGUAGE = "en"            # language for TTS

# ── Processing ─────────────────────────────────────────
PROCESS_EVERY_N_FRAMES = 3       # skip frames to reduce CPU load
DETECTION_PERSISTENCE = 2.0      # seconds an object must persist before announcing
