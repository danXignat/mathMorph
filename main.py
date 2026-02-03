from PySide6.QtWidgets import QApplication
import sys

from gui.main_window import MainWindow

if __name__ == "__main__":
    print("Starting application...")
    app = QApplication(sys.argv)
    print("Creating window...")
    window = MainWindow()
    print("Showing window...")
    window.show()
    print("Entering event loop...")
    sys.exit(app.exec())