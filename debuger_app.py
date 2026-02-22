#!/usr/bin/env python3
import sys, os, traceback

# Try both common import locations for FocusFlowApp
try:
    from src.app import FocusFlowApp
    src_import = "src.app"
except Exception as e1:
    src_import = f"src.app import failed: {e1}"
    try:
        from app import FocusFlowApp
        src_import = "focusflow_app"
    except Exception as e2:
        src_import = f"both imports failed: src.app -> {e1!r}, focusflow_app -> {e2!r}"
        FocusFlowApp = None

def run():
    try:
        from PyQt5.QtWidgets import QApplication, QMessageBox
        from PyQt5.QtGui import QIcon
    except Exception as e:
        tb = traceback.format_exc()
        print("PyQt5 import failed:\n", tb, file=sys.stderr)
        with open("crash.log", "w") as f:
            f.write("PyQt5 import failed:\n")
            f.write(tb)
        return 2

    try:
        # Optional high DPI settings
        try:
            from PyQt5.QtCore import Qt
            QApplication.setAttribute(Qt.AA_EnableHighDpiScaling, True)
            QApplication.setAttribute(Qt.AA_UseHighDpiPixmaps, True)
        except Exception:
            pass

        app = QApplication(sys.argv)

        # set an app icon if available
        icon_path = os.path.join("assets", "icon.ico") if sys.platform.startswith("win") else os.path.join("assets", "icon.png")
        if os.path.exists(icon_path):
            app.setWindowIcon(QIcon(icon_path))

        if FocusFlowApp is None:
            raise ImportError("Could not import FocusFlowApp (checked src.app and focusflow_app). " + src_import)

        window = FocusFlowApp()
        window.show()

        # Use exec_ for PyQt5 compatibility
        return app.exec_()
    except Exception as e:
        tb = traceback.format_exc()
        print("ERROR starting FocusFlow:\n", tb, file=sys.stderr)
        with open("crash.log", "w", encoding="utf-8") as f:
            f.write("ERROR starting FocusFlow:\n")
            f.write(tb)
        # If GUI exists, show an error message too
        try:
            app = QApplication.instance() or QApplication([])
            QMessageBox.critical(None, "FocusFlow startup error", f"{e}\nSee crash.log in project folder.")
        except Exception:
            pass
        return 1

if __name__ == "__main__":
    rc = run()
    sys.exit(rc)