#!/usr/bin/env python3
import sys
import psutil
from PyQt6.QtWidgets import QApplication, QMainWindow, QWidget, QVBoxLayout, QLabel, QProgressBar
from PyQt6.QtCore import QTimer, Qt
from PyQt6.QtGui import QFont

class AlabaSecurity(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("AlabaSecurity")
        self.resize(600, 400)
        self.setStyleSheet("background-color: #0a0a0a; color: #9b30ff;")

        widget = QWidget()
        layout = QVBoxLayout()

        title = QLabel("AlabaSecurity Monitor")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title.setStyleSheet("font-size: 24px; font-weight: bold; color: white;")
        layout.addWidget(title)

        self.cpu_label = QLabel("CPU: 0%")
        self.cpu_bar = QProgressBar()
        self.cpu_bar.setStyleSheet("QProgressBar::chunk { background-color: #9b30ff; }")
        layout.addWidget(self.cpu_label)
        layout.addWidget(self.cpu_bar)

        self.ram_label = QLabel("RAM: 0%")
        self.ram_bar = QProgressBar()
        self.ram_bar.setStyleSheet("QProgressBar::chunk { background-color: #9b30ff; }")
        layout.addWidget(self.ram_label)
        layout.addWidget(self.ram_bar)

        self.tor_label = QLabel("Tor Status: Проверка...")
        self.tor_label.setStyleSheet("color: white;")
        layout.addWidget(self.tor_label)

        widget.setLayout(layout)
        self.setCentralWidget(widget)

        self.timer = QTimer(self)
        self.timer.timeout.connect(self.update_stats)
        self.timer.start(1000)

    def update_stats(self):
        cpu = psutil.cpu_percent()
        ram = psutil.virtual_memory().percent
        
        self.cpu_label.setText(f"CPU: {cpu}%")
        self.cpu_bar.setValue(int(cpu))
        
        self.ram_label.setText(f"RAM: {ram}%")
        self.ram_bar.setValue(int(ram))

        # Проверка Tor (ищем процесс)
        tor_running = any("tor" in p.name().lower() for p in psutil.process_iter())
        self.tor_label.setText(f"Tor Status: {'Активен (Защищено)' if tor_running else 'Не запущен!'}")
        self.tor_label.setStyleSheet("color: #00ff00;" if tor_running else "color: #ff0000;")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = AlabaSecurity()
    window.show()
    sys.exit(app.exec())
