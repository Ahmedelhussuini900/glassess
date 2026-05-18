"""
Model: Face detection and recognition logic.
Handles encoding extraction and face matching.
"""

import face_recognition
import numpy as np
from config import settings
from app.models.database import Database


class FaceModel:
    def __init__(self, database=None):
        self.db = database or Database()
        self.known_names = []
        self.known_encodings = []
        self._load_known_faces()

    def _load_known_faces(self):
        """Load all registered faces from the database."""
        users = self.db.load_all_users()
        self.known_names = []
        self.known_encodings = []
        for user in users:
            for encoding in user["encodings"]:
                self.known_names.append(user["name"])
                self.known_encodings.append(encoding)

    def reload(self):
        """Reload faces from database (call after enrollment)."""
        self._load_known_faces()

    def detect_faces(self, rgb_frame):
        """
        Detect face locations in a frame.
        Returns list of (top, right, bottom, left) tuples.
        """
        return face_recognition.face_locations(rgb_frame, model=settings.FACE_MODEL)

    def encode_faces(self, rgb_frame, face_locations=None):
        """
        Extract 128-d face encodings from a frame.
        Returns list of numpy arrays.
        """
        if face_locations is None:
            face_locations = self.detect_faces(rgb_frame)
        return face_recognition.face_encodings(rgb_frame, face_locations)

    def recognize(self, rgb_frame):
        """
        Detect and recognize faces in a frame.
        Returns list of dicts: [{name, location}, ...]
        """
        locations = self.detect_faces(rgb_frame)
        encodings = self.encode_faces(rgb_frame, locations)

        results = []
        for encoding, location in zip(encodings, locations):
            name = self._match_face(encoding)
            results.append({"name": name, "location": location})
        return results

    def _match_face(self, encoding):
        """Compare encoding against known faces. Return name or 'Unknown'."""
        if not self.known_encodings:
            return "Unknown"

        distances = face_recognition.face_distance(self.known_encodings, encoding)
        best_idx = np.argmin(distances)

        if distances[best_idx] <= settings.FACE_TOLERANCE:
            return self.known_names[best_idx]
        return "Unknown"

    def enroll(self, name, rgb_frames):
        """
        Register a new person.
        rgb_frames: list of RGB images containing the person's face.
        Returns number of successful encodings saved.
        """
        all_encodings = []
        for frame in rgb_frames:
            encodings = self.encode_faces(frame)
            if encodings:
                all_encodings.append(encodings[0])

        if all_encodings:
            self.db.add_user(name, all_encodings)
            self.reload()
        return len(all_encodings)
