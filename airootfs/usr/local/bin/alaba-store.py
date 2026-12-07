#!/usr/bin/env python3
import sys
import subprocess
from PyQt6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
                             QLabel, QPushButton, QTabWidget, QScrollArea, QFrame, QProgressBar)
from PyQt6.QtCore import Qt, QThread, pyqtSignal

class InstallThread(QThread):
    finished = pyqtSignal(bool, str)
    progress = pyqtSignal(int)

    def __init__(self, package):
        super().__init__()
        self.package = package

    def run(self):
        try:
            # Симуляция прогресса (для красоты)
            for i in range(1, 101):
                self.progress.emit(i)
                self.msleep(30)
            
            # Реальная установка через pacman
            process = subprocess.run(
                ["sudo", "pacman", "-S", "--noconfirm", self.package],
                capture_output=True, text=True
            )
            if process.returncode == 0:
                self.finished.emit(True, f"{self.package} успешно установлен!")
            else:
                self.finished.emit(False, f"Ошибка: {process.stderr}")
        except Exception as e:
            self.finished.emit(False, str(e))

class AlabaStore(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("AlabaStore")
        self.resize(1000, 700)
        self.setStyleSheet("background-color: #0a0a0a; color: white;")

        tabs = QTabWidget()
        tabs.setStyleSheet("QTabWidget::pane { border: 1px solid rgba(255,255,255,0.2); } QTabBar::tab { background: #111; color: white; padding: 10px; } QTabBar::tab:selected { background: #333; }")
        
        # --- ВКЛАДКА ИГРЫ ---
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
            card.setStyleSheet("background-color: rgba(255,255,255,0.05); border: 1px solid rgba(255,255,255,0.2); border-radius: 15px; padding: 15px;")
            card_layout = QHBoxLayout()
            
            label = QLabel(name)
            label.setStyleSheet("font-size: 18px; font-weight: bold;")
            card_layout.addWidget(label)
            
            btn = QPushButton("Установить")
            btn.setStyleSheet("background: #9b30ff; border-radius: 8px; padding: 8px; color: white;")
            btn.clicked.connect(lambda checked, p=pkg, n=name: self.install_package(p, n))
            card_layout.addWidget(btn)
            
            card.setLayout(card_layout)
            c_layout.addWidget(card)
        
        content.setLayout(c_layout)
        scroll.setWidget(content)
        g_layout.addWidget(scroll)
        games_tab.setLayout(g_layout)
        tabs.addTab(games_tab, "Игры")

        # --- ВКЛАДКА ПРИЛОЖЕНИЯ ---
        apps_tab = QWidget()
        a_layout = QVBoxLayout()
        scroll_apps = QScrollArea()
        scroll_apps.setWidgetResizable(True)
        content_apps = QWidget()
        ca_layout = QVBoxLayout()

        apps = [
            ("Firefox", "firefox"),
            ("Telegram", "telegram-desktop"),
            ("VS Code", "code"),
            ("VLC Player", "vlc")
        ]

        for name, pkg in apps:
            card = QFrame()
            card.setStyleSheet("background-color: rgba(255,255,255,0.05); border: 1px solid rgba(255,255,255,0.2); border-radius: 15px; padding: 15px;")
            card_layout = QHBoxLayout()
            
            label = QLabel(name)
            label.setStyleSheet("font-size: 18px; font-weight: bold;")
            card_layout.addWidget(label)
            
            btn = QPushButton("Установить")
            btn.setStyleSheet("background: #9b30ff; border-radius: 8px; padding: 8px; color: white;")
            btn.clicked.connect(lambda checked, p=pkg, n=name: self.install_package(p, n))
            card_layout.addWidget(btn)
            
            card.setLayout(card_layout)
            ca_layout.addWidget(card)

        content_apps.setLayout(ca_layout)
        scroll_apps.setWidget(content_apps)
        a_layout.addWidget(scroll_apps)
        apps_tab.setLayout(a_layout)
        tabs.addTab(apps_tab, "Приложения")

        self.setCentralWidget(tabs)
        self.progress_bar = QProgressBar(self)
        self.progress_bar.setStyleSheet("QProgressBar { border: 1px solid #9b30ff; border-radius: 5px; text-align: center; } QProgressBar::chunk { background-color: #9b30ff; }")
        self.progress_bar.setVisible(False)
        self.statusBar().addPermanentWidget(self.progress_bar, 1)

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
