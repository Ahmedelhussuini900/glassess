"""
Controller: Handles the enrollment workflow.
Coordinates between CameraView (capture) and FaceModel (encoding + storage).
"""

import cv2
import time
from config import settings
from app.models.face_model import FaceModel
from app.models.database import Database
from app.views.camera_view import CameraView


class EnrollmentController:
    def __init__(self):
        self.db = Database()
        self.face_model = FaceModel(database=self.db)
        self.camera = CameraView()

    def run(self):
        """Interactive enrollment session via terminal."""
        print("=" * 50)
        print("  FACE ENROLLMENT SYSTEM")
        print("=" * 50)

        # Show registered users
        users = self.db.list_users()
        if users:
            print(f"\nRegistered users ({len(users)}):")
            for i, name in enumerate(users, 1):
                print(f"  {i}. {name}")
        else:
            print("\nNo users registered yet.")

        print("\nOptions:")
        print("  1. Register a new person")
        print("  2. Remove a person")
        print("  3. Exit")

        choice = input("\nSelect option: ").strip()

        if choice == "1":
            self._enroll_new()
        elif choice == "2":
            self._remove_user()
        else:
            print("Goodbye!")

    def _enroll_new(self):
        """Capture photos and register a new user."""
        name = input("Enter person's name: ").strip()
        if not name:
            print("Name cannot be empty.")
            return

        if name in self.db.list_users():
            print(f"'{name}' is already registered.")
            return

        shots = settings.ENROLLMENT_SHOTS
        print(f"\nCapturing {shots} photos of '{name}'.")
        print("Look at the camera. Press SPACE to capture, Q to cancel.\n")

        self.camera.open()
        captured_frames = []

        try:
            while len(captured_frames) < shots:
                ret, frame = self.camera.read_frame()
                if not ret:
                    print("Camera error.")
                    break

                display = frame.copy()
                remaining = shots - len(captured_frames)
                cv2.putText(display, f"Captures remaining: {remaining}",
                            (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
                cv2.putText(display, "SPACE=capture  Q=cancel",
                            (10, 60), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (200, 200, 200), 1)
                self.camera.show(display, "Enrollment")

                key = self.camera.wait_key(30)
                if key == ord("q"):
                    print("Cancelled.")
                    return
                elif key == ord(" "):
                    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                    captured_frames.append(rgb)
                    count = len(captured_frames)
                    print(f"  Captured {count}/{shots}")
                    time.sleep(0.3)

        finally:
            self.camera.close()

        if captured_frames:
            saved = self.face_model.enroll(name, captured_frames)
            print(f"\nDone! Saved {saved} face encodings for '{name}'.")
        else:
            print("No photos captured.")

    def _remove_user(self):
        """Remove a registered user."""
        users = self.db.list_users()
        if not users:
            print("No users to remove.")
            return

        print("\nRegistered users:")
        for i, name in enumerate(users, 1):
            print(f"  {i}. {name}")

        choice = input("Enter number to remove (or 0 to cancel): ").strip()
        try:
            idx = int(choice) - 1
            if idx < 0:
                return
            name = users[idx]
            self.db.remove_user(name)
            print(f"Removed '{name}'.")
        except (ValueError, IndexError):
            print("Invalid selection.")
