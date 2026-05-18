"""
Entry point: Face enrollment.
Register new people into the system.

Usage:
    python enrollment.py
"""

import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app.controllers.enrollment_controller import EnrollmentController


def main():
    controller = EnrollmentController()
    controller.run()


if __name__ == "__main__":
    main()
