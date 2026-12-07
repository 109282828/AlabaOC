#!/usr/bin/env python3
import sys
from PyQt6.QtWidgets import QApplication, QLabel, QVBoxLayout, QWidget
from PyQt6.QtCore import QTimer, QDateTime, Qt
from PyQt6.QtGui import QFont

class AlabaWidget(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowFlags(Qt.WindowType.FramelessWindowHint | Qt.WindowType.WindowStaysOnTopHint | Qt.WindowType.Tool)
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        self.setGeometry(1500, 800, 300, 150) # Позиция (право-низ)
        
        layout = QVBoxLayout()
        self.time_label = QLabel()
        self.time_label.setAlignment(Qt.AlignmentFlag.AlignRight)
        self.time_label.setStyleSheet("color: white; font-size: 40px; font-weight: bold;")
        
        self.date_label = QLabel()
        self.date_label.setAlignment(Qt.AlignmentFlag.AlignRight)
        self.date_label.setStyleSheet("color: #aaaaaa; font-size: 16px;")
        
        layout.addWidget(self.time_label)
        layout.addWidget(self.date_label)
        self.setLayout(layout)
        
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.update_time)
        self.timer.start(1000)
        self.update_time()

    def update_time(self):
        now = QDateTime.currentDateTime()
        self.time_label.setText(now.toString("HH:mm"))
        self.date_label.setText(now.toString("dd.MM.yyyy | dddd"))

if __name__ == '__main__':
    app = QApplication(sys.argv)
    w = AlabaWidget()
    w.show()
    sys.exit(app.exec())
