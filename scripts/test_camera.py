"""
Quick camera test.
Run this first to make sure your camera works before doing anything else.

Usage:
    python scripts/test_camera.py
    python scripts/test_camera.py 1           # use camera index 1
    python scripts/test_camera.py rtsp://...  # use IP camera stream
"""

import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import cv2
import time


def main():
    source = 0
    if len(sys.argv) > 1:
        try:
            source = int(sys.argv[1])
        except ValueError:
            source = sys.argv[1]

    print(f"Opening camera: {source}")
    cap = cv2.VideoCapture(source)

    if not cap.isOpened():
        print("ERROR: Cannot open camera!")
        print("Try: python scripts/test_camera.py 1")
        sys.exit(1)

    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

    print("Camera opened successfully. Press Q to quit.")
    print(f"Resolution: {int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))}x{int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))}")

    frame_count = 0
    start = time.time()

    while True:
        ret, frame = cap.read()
        if not ret:
            print("Lost camera feed.")
            break

        frame_count += 1
        elapsed = time.time() - start
        fps = frame_count / elapsed if elapsed > 0 else 0

        cv2.putText(frame, f"FPS: {fps:.1f}", (10, 30),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
        cv2.putText(frame, "Press Q to quit", (10, 65),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, (200, 200, 200), 1)

        cv2.imshow("Camera Test", frame)

        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    cap.release()
    cv2.destroyAllWindows()
    print(f"Average FPS: {fps:.1f}")


if __name__ == "__main__":
    main()
