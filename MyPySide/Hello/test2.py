import sys
from PySide6.QtWidgets import QApplication, QWidget, QPushButton, QVBoxLayout
from PySide6.QtCore import Slot

def main():
    app = QApplication(sys.argv)
    window = QWidget()
    window.setWindowTitle("My PySide6 App")
    button = QPushButton("Click Me")
    layout = QVBoxLayout() # type: ignore
    layout.addWidget(button)
    window.setLayout(layout)

    @Slot()
    def close_window():
        window.close()

    button.clicked.connect(close_window)
    window.show()
    sys.exit(app.exec())

if __name__ == "__main__":
    main()