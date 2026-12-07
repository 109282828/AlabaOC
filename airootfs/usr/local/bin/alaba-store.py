#!/usr/bin/env python3
import sys
import os
import subprocess
from PyQt6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
                             QLabel, QPushButton, QTabWidget, QScrollArea, QFrame, QProgressBar)
from PyQt6.QtCore import Qt, QThread, pyqtSignal
from alaba_style import STYLE

class InstallThread(QThread):
    finished = pyqtSignal(bool, str)
    progress = pyqtSignal(int)

    def __init__(self, package):
        super().__init__()
        self.package = package

    def run(self):
        try:
            # Удаляем лок-файл, если он остался
            subprocess.run(["sudo", "rm", "-f", "/var/lib/pacman/db.lck"], capture_output=True)
            
            for i in range(1, 101):
                self.progress.emit(i)
                self.msleep(20)
            
            process = subprocess.run(
                ["sudo", "pacman", "-S", "--noconfirm", self.package],
                capture_output=True, text=True
            )
            if process.returncode == 0:
                self.finished.emit(True, f"{self.package} установлен!")
            else:
                self.finished.emit(False, f"Ошибка: {process.stderr}")
        except Exception as e:
            self.finished.emit(False, str(e))

class AlabaStore(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("AlabaStore")
        self.resize(1200, 800)
        self.setStyleSheet(STYLE)

        tabs = QTabWidget()
        games_tab = QWidget()
        g_layout = QVBoxLayout()
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        content = QWidget()
        c_layout = QVBoxLayout()
        
        games = [
            ("Steam", "steam"),
            ("Lutris (Для Windows-игр)", "lutris"),
            ("Minecraft (Лаунчер)", "prismlauncher"),
            ("Heroic Games (Epic/GOG)", "heroic-games-launcher-bin")
        ]

        for name, pkg in games:
            card = QFrame()
            card.setStyleSheet("background: rgba(255,255,255,0.05); border: 1px solid rgba(255,255,255,0.2); border-radius: 15px;")
            card_layout = QHBoxLayout()
            label = QLabel(name)
            card_layout.addWidget(label)
            btn = QPushButton("Установить")
            btn.clicked.connect(lambda checked, p=pkg, n=name: self.install_package(p, n))
            card_layout.addWidget(btn)
            card.setLayout(card_layout)
            c_layout.addWidget(card)
        
        content.setLayout(c_layout)
        scroll.setWidget(content)
        g_layout.addWidget(scroll)
        games_tab.setLayout(g_layout)
        tabs.addTab(games_tab, "Игры")
        self.setCentralWidget(tabs)

        self.progress_bar = QProgressBar(self)
        self.progress_bar.setVisible(False)
        self.statusBar().addPermanentWidget(self.progress_bar, 1)
        self.statusBar().setStyleSheet("background: #000; color: #fff; border-top: 1px solid #fff;")

    def install_package(self, package, name):
        self.progress_bar.setVisible(True)
        self.progress_bar.setValue(0)
        self.statusBar().showMessage(f"Установка {name}...")
        self.thread = InstallThread(package)
        self.thread.progress.connect(self.progress_bar.setValue)
        self.thread.finished.connect(self.on_install_finished)
        self.thread.start()

    def on_install_finished(self, success, message):
        self.progress_bar.setVisible(False)
        self.statusBar().showMessage(message, 5000)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = AlabaStore()
    window.show()
    sys.exit(app.exec())
