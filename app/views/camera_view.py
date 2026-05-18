"""
View: Camera capture and display.
Handles video input and on-screen rendering of detections.
"""

import cv2
import time
from config import settings


class CameraView:
    def __init__(self, source=None):
        self.source = source if source is not None else settings.CAMERA_SOURCE
        self.cap = None
        self.frame_count = 0
        self._fps_start = time.time()
        self._fps = 0.0

    def open(self):
        """Open the camera source."""
        self.cap = cv2.VideoCapture(self.source)
        self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, settings.CAMERA_WIDTH)
        self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, settings.CAMERA_HEIGHT)
        self.cap.set(cv2.CAP_PROP_FPS, settings.CAMERA_FPS)

        if not self.cap.isOpened():
            raise RuntimeError(f"Cannot open camera source: {self.source}")
        return self

    def read_frame(self):
        """Read a single frame. Returns (success, frame)."""
        if self.cap is None:
            raise RuntimeError("Camera not opened. Call open() first.")
        ret, frame = self.cap.read()
        if ret:
            self.frame_count += 1
            self._update_fps()
        return ret, frame

    def should_process(self):
        """Return True if this frame should be processed (frame skipping)."""
        return self.frame_count % settings.PROCESS_EVERY_N_FRAMES == 0

    def _update_fps(self):
        elapsed = time.time() - self._fps_start
        if elapsed >= 1.0:
            self._fps = self.frame_count / elapsed
            self.frame_count = 0
            self._fps_start = time.time()

    @property
    def fps(self):
        return self._fps

    def draw_face(self, frame, name, location):
        """Draw a face bounding box with name label."""
        top, right, bottom, left = location
        color = (0, 255, 0) if name != "Unknown" else (0, 0, 255)
        cv2.rectangle(frame, (left, top), (right, bottom), color, 2)
        cv2.rectangle(frame, (left, bottom - 30), (right, bottom), color, cv2.FILLED)
        cv2.putText(frame, name, (left + 6, bottom - 8),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 1)

    def draw_object(self, frame, label, confidence, box):
        """Draw an object bounding box with label."""
        x1, y1, x2, y2 = box
        color = (255, 165, 0)
        cv2.rectangle(frame, (x1, y1), (x2, y2), color, 2)
        text = f"{label} {confidence:.0%}"
        cv2.putText(frame, text, (x1, y1 - 10),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.5, color, 2)

    def draw_fps(self, frame):
        """Draw FPS counter on frame."""
        cv2.putText(frame, f"FPS: {self._fps:.1f}", (10, 30),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 255), 2)

    def show(self, frame, window_name="AI Smart Glasses"):
        """Display the frame in a window."""
        cv2.imshow(window_name, frame)

    def wait_key(self, delay=1):
        """Wait for key press. Returns the key code."""
        return cv2.waitKey(delay) & 0xFF

    def close(self):
        """Release the camera and destroy windows."""
        if self.cap is not None:
            self.cap.release()
        cv2.destroyAllWindows()
