"""
Model: Object detection using YOLOv8.
Detects and classifies objects in camera frames.
"""

from ultralytics import YOLO
from config import settings


class ObjectModel:
    def __init__(self, model_path=None):
        path = model_path or settings.YOLO_MODEL_PATH
        self.model = YOLO(path)
        self.allowed_classes = set(settings.ALLOWED_CLASSES)

    def detect(self, frame):
        """
        Run object detection on a frame.
        Returns list of dicts: [{label, confidence, box}, ...]
        box = (x1, y1, x2, y2)
        """
        results = self.model(frame, conf=settings.YOLO_CONFIDENCE, verbose=False)
        detections = []

        for result in results:
            for box in result.boxes:
                class_id = int(box.cls[0])
                label = self.model.names[class_id]

                if label not in self.allowed_classes:
                    continue

                confidence = float(box.conf[0])
                x1, y1, x2, y2 = map(int, box.xyxy[0])

                detections.append({
                    "label": label,
                    "confidence": confidence,
                    "box": (x1, y1, x2, y2),
                })

        return detections
