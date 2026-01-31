import sys
from PySide6.QtWidgets import QApplication, QWidget, QVBoxLayout, QLabel


def main():
    app = QApplication(sys.argv)
    window = QWidget()
    layout = QVBoxLayout()
    label = QLabel("Hello, PySide6!")
    layout.addWidget(label)
    window.setLayout(layout)
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()