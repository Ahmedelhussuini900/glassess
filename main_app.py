"""
Entry point: AI Smart Glasses main application.
Runs face recognition + object detection + voice output.

Usage:
    python main_app.py
"""

import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app.controllers.main_controller import MainController


def main():
    controller = MainController()
    controller.run()


if __name__ == "__main__":
    main()
