#!/usr/bin/env python3
import sys
import os
from PyQt5.QtWidgets import QApplication
from PyQt5.QtGui import QIcon
from PyQt5.QtCore import Qt

# adjust this import to match where FocusFlowApp actually lives
from src.app import FocusFlowApp

def main():
    # High-DPI scaling (do this before creating QApplication)
    QApplication.setAttribute(Qt.AA_EnableHighDpiScaling, True)
    QApplication.setAttribute(Qt.AA_UseHighDpiPixmaps, True)

    app = QApplication(sys.argv)

    # Optional: set a global app icon (use .ico on Windows for best results)
    icon_path = os.path.join("assets", "icon.png") if sys.platform.startswith("win") else os.path.join("assets", "icon.png")
    if os.path.exists(icon_path):
        app.setWindowIcon(QIcon(icon_path))

    # Construct and show main window
    window = FocusFlowApp()
    window.show()

    # Use exec_() for compatibility with PyQt5
    return app.exec_()

if __name__ == "__main__":
    sys.exit(main())                                       