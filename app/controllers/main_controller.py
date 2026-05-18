"""
Controller: Main application pipeline.
Orchestrates camera input, face recognition, object detection, and voice output.
"""

import cv2
import time
from config import settings
from app.models.face_model import FaceModel
from app.models.object_model import ObjectModel
from app.models.database import Database
from app.views.camera_view import CameraView
from app.views.voice_view import VoiceView


class MainController:
    def __init__(self):
        self.db = Database()
        self.face_model = FaceModel(database=self.db)
        self.object_model = ObjectModel()
        self.camera = CameraView()
        self.voice = VoiceView()

        # Track what has been detected persistently
        self._detected_items = {}  # {label: first_seen_timestamp}
        self._announced_items = set()

    def run(self):
        """Main loop: read frames, detect, annotate, speak."""
        print("=" * 50)
        print("  AI SMART GLASSES - RUNNING")
        print("=" * 50)
        print("Press Q to quit.\n")

        self.camera.open()
        last_faces = []
        last_objects = []

        try:
            while True:
                ret, frame = self.camera.read_frame()
                if not ret:
                    print("Camera feed lost.")
                    break

                # Only run AI on selected frames to save CPU
                if self.camera.should_process():
                    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                    last_faces = self.face_model.recognize(rgb)
                    last_objects = self.object_model.detect(frame)
                    self._process_announcements(last_faces, last_objects)

                # Always draw the latest results on every frame
                self._draw_results(frame, last_faces, last_objects)
                self.camera.draw_fps(frame)
                self.camera.show(frame)

                if self.camera.wait_key(1) == ord("q"):
                    break

        finally:
            self.camera.close()
            self.voice.shutdown()
            print("\nShutdown complete.")

    def _process_announcements(self, faces, objects):
        """
        Decide what to announce via voice.
        Uses persistence tracking: only announce items detected
        for at least DETECTION_PERSISTENCE seconds.
        """
        now = time.time()
        current_labels = set()

        # Process faces
        for face in faces:
            name = face["name"]
            if name != "Unknown":
                current_labels.add(f"face:{name}")

        # Process objects
        for obj in objects:
            current_labels.add(f"obj:{obj['label']}")

        # Update tracking
        # Add newly seen items
        for label in current_labels:
            if label not in self._detected_items:
                self._detected_items[label] = now

        # Remove items no longer visible
        gone = [k for k in self._detected_items if k not in current_labels]
        for k in gone:
            del self._detected_items[k]
            self._announced_items.discard(k)

        # Announce items that have persisted long enough
        for label, first_seen in self._detected_items.items():
            if label in self._announced_items:
                continue
            if now - first_seen >= settings.DETECTION_PERSISTENCE:
                self._announced_items.add(label)
                if label.startswith("face:"):
                    self.voice.announce_face(label[5:])
                elif label.startswith("obj:"):
                    self.voice.announce_object(label[4:])

    def _draw_results(self, frame, faces, objects):
        """Draw all detection results on the frame."""
        for face in faces:
            self.camera.draw_face(frame, face["name"], face["location"])

        for obj in objects:
            self.camera.draw_object(
                frame, obj["label"], obj["confidence"], obj["box"]
            )
