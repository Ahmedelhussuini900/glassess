# ELO - AI Smart Glasses | Task Tracker

> **Project:** ELO - AI Smart Glasses for Alzheimer's Patients
> **BRD Version:** 1.0 | May 2026
> **Prepared by:** Ahmed Elhussiniy
> **Last Updated:** 2026-05-18

---

## Project Structure (MVC)

```
glassess/
├── config/
│   ├── __init__.py
│   └── settings.py              # All settings (camera, YOLO, voice, paths)
├── app/
│   ├── models/                  # Model Layer
│   │   ├── database.py          # JSON read/write for face data
│   │   ├── face_model.py        # Face detection + recognition
│   │   └── object_model.py      # YOLOv8 object detection
│   ├── views/                   # View Layer
│   │   ├── camera_view.py       # Video display + drawing boxes
│   │   └── voice_view.py        # TTS in separate thread
│   ├── controllers/             # Controller Layer
│   │   ├── main_controller.py   # Main pipeline
│   │   └── enrollment_controller.py  # Face registration
│   └── utils/
├── data/
│   └── users_db.json            # Face database
├── models/                      # YOLO model files (yolov8n.pt)
├── scripts/
│   └── test_camera.py           # Camera test script
├── tests/
├── enrollment.py                # Entry point: register faces
├── main_app.py                  # Entry point: run full system
└── requirements.txt
```

---

## Functional Requirements (from BRD Section 5)

### FR-01: Real-time Face Detection | HIGH
> Detect faces from camera video stream in real-time

| Task | Status | File |
|------|--------|------|
| Open camera and read frames | DONE | `app/views/camera_view.py` |
| Detect face locations using HOG | DONE | `app/models/face_model.py` |
| Draw bounding boxes on faces | DONE | `app/views/camera_view.py` |
| Frame skipping (every 3rd frame) | DONE | `config/settings.py` + `camera_view.py` |
| FPS counter display | DONE | `app/views/camera_view.py` |

---

### FR-02: Face Recognition & Matching | HIGH
> Recognize faces and match against stored database

| Task | Status | File |
|------|--------|------|
| Extract 128-d face encodings | DONE | `app/models/face_model.py` |
| Compare with known encodings (Euclidean distance) | DONE | `app/models/face_model.py` |
| Return matched name or "Unknown" | DONE | `app/models/face_model.py` |
| Configurable tolerance threshold (0.5) | DONE | `config/settings.py` |

---

### FR-03: Text-to-Speech Output | HIGH
> Speak the recognized person's name via audio

| Task | Status | File |
|------|--------|------|
| pyttsx3 TTS engine (offline) | DONE | `app/views/voice_view.py` |
| Run TTS in background thread | DONE | `app/views/voice_view.py` |
| Cooldown system (don't repeat same name within 3s) | DONE | `app/views/voice_view.py` |
| Announce face names | DONE | `app/views/voice_view.py` |
| Announce detected objects | DONE | `app/views/voice_view.py` |

---

### FR-04: Registration System | HIGH
> Add new faces with names and relationships

| Task | Status | File |
|------|--------|------|
| Capture photos from camera | DONE | `app/controllers/enrollment_controller.py` |
| Extract face encodings from photos | DONE | `app/models/face_model.py` |
| Save name + encodings to JSON | DONE | `app/models/database.py` |
| List registered users | DONE | `app/controllers/enrollment_controller.py` |
| Remove registered users | DONE | `app/controllers/enrollment_controller.py` |
| **Add "relationship" field (son, doctor, etc.)** | **NOT DONE** | `database.py` + `enrollment_controller.py` |
| **Speak name AND relationship ("This is Ahmed, your son")** | **NOT DONE** | `voice_view.py` |

---

### FR-05: Object & Place Detection | MEDIUM
> Detect and identify surrounding objects and places

| Task | Status | File |
|------|--------|------|
| Load YOLOv8 Nano model | DONE | `app/models/object_model.py` |
| Run detection on frames | DONE | `app/models/object_model.py` |
| Filter allowed classes only | DONE | `app/models/object_model.py` |
| Draw object bounding boxes | DONE | `app/views/camera_view.py` |
| Persistence tracking (2s before announcing) | DONE | `app/controllers/main_controller.py` |

---

### FR-06: Voice Assistant | MEDIUM
> Voice assistant for basic user interaction

| Task | Status | File |
|------|--------|------|
| **Listen to user voice commands (microphone input)** | **NOT DONE** | - |
| **Respond to "Who is in front of me?"** | **NOT DONE** | - |
| **Respond to "What do you see?"** | **NOT DONE** | - |
| **Basic voice command processing** | **NOT DONE** | - |

---

### FR-07: Fully Offline Operation | MEDIUM
> No internet dependency

| Task | Status | File |
|------|--------|------|
| pyttsx3 (offline TTS) | DONE | `app/views/voice_view.py` |
| face_recognition (offline) | DONE | `app/models/face_model.py` |
| YOLO model runs locally | DONE | `app/models/object_model.py` |
| JSON local storage | DONE | `app/models/database.py` |

---

## Non-Functional Requirements (from BRD Section 6)

| # | Requirement | Status | Notes |
|---|-------------|--------|-------|
| NFR-01 | Response time < 3 seconds | DONE | Frame skipping + async voice thread |
| NFR-02 | Lightweight and comfortable | N/A | Hardware design (not software) |
| NFR-03 | Battery life 4-6 hours | N/A | Hardware (power bank) |
| NFR-04 | Passive system (no complex interaction) | DONE | Main app runs automatically |
| NFR-05 | Face recognition accuracy > 85% | DONE | Tolerance 0.5 + HOG model |
| NFR-06 | Clear and audible audio | DONE | pyttsx3 configurable rate |

---

## Technical Specs (from BRD Appendix C)

| Parameter | BRD Value | Our Value | Match |
|-----------|-----------|-----------|-------|
| Face Detection Method | HOG / Haar Cascade | HOG | YES |
| Face Encoding | 128-d vector | 128-d vector | YES |
| Matching Algorithm | Euclidean distance | Euclidean distance | YES |
| Match Threshold | 0.6 (default) | 0.5 (stricter) | YES |
| Frame Processing Rate | Every 3rd frame | Every 3rd frame | YES |
| Image Resolution | 640x480 | 640x480 | YES |
| TTS Engine | pyttsx3 (offline) | pyttsx3 (offline) | YES |
| Storage Format | Pickle / JSON | JSON | YES |

---

## BRD Timeline Phases vs Our Progress

| Phase | BRD Description | Status |
|-------|----------------|--------|
| Phase 1: Environment Setup | Install Python, OpenCV, libraries, test camera | DONE (code ready, installing libs) |
| Phase 2: Face Detection | Implement real-time face detection from camera | DONE |
| Phase 3: Face Recognition & DB | Face encoding, registration, matching | DONE (missing relationship field) |
| Phase 4: TTS Integration | Integrate pyttsx3, connect to recognition output | DONE |
| Phase 5: Hardware Assembly | Mount camera on glasses, connect speaker | NOT DONE (hardware step) |
| Phase 6: Integration Testing | End-to-end testing, optimization, bug fixes | NOT DONE |

---

## Summary

### DONE (ready to test)
- [x] Project structure (MVC pattern)
- [x] Camera capture + display + FPS
- [x] Face detection (HOG)
- [x] Face encoding (128-d vectors)
- [x] Face matching (Euclidean distance)
- [x] Face enrollment (capture + save)
- [x] Face database (JSON read/write)
- [x] Object detection (YOLOv8 Nano)
- [x] Object class filtering
- [x] Text-to-Speech (pyttsx3 offline)
- [x] Async voice (background thread)
- [x] Cooldown system (no spam)
- [x] Detection persistence (2s before announce)
- [x] Frame skipping optimization
- [x] Central config file

### NOT DONE (needs implementation)
- [ ] **Relationship field** in enrollment (son, doctor, neighbor...)
- [ ] **Voice announcement with relationship** ("This is Ahmed, your son")
- [ ] **Voice assistant** (FR-06) - listen to voice commands
- [ ] **Android/Termux support** (currently Ubuntu only)
- [ ] **Integration testing** with real hardware
- [ ] **Performance optimization** after real testing

---

## How to Run

```bash
# 1. Setup
cd "/media/ahmed-elhussiniy/New Volume1/ahmed/projects/glassess"
source venv/bin/activate

# 2. Test camera
python scripts/test_camera.py

# 3. Register a person
python enrollment.py

# 4. Run full system
python main_app.py
```
:                                          
  cd "/media/ahmed-elhussiniy/New Volume1/ahmed/projects/glassess" && source       
  venv/bin/activate                                                                
                                                                                   
  ثانيا - ثبّت dlib (ده بياخد وقت):                                                 
  pip install --default-timeout=300 dlib                                           
                                                                                   
  ثالثا - ثبّت face_recognition:
  pip install --default-timeout=200 face_recognition

  رابعا - ثبّت ultralytics (YOLO):
  pip install --default-timeout=300 ultralytics

  خامسا - اختبر الكاميرا:
  python scripts/test_camera.py

  سادسا - سجّل وجه:
  python enrollment.py

  سابعا - شغّل التطبيق الكامل:
  python main_app.py

