#!/usr/bin/env python3
import sys
import subprocess
from PyQt6.QtWidgets import QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton, QTabWidget, QScrollArea, QFrame
from PyQt6.QtCore import Qt

class AlabaStore(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("AlabaStore")
        self.resize(1000, 700)
        self.setStyleSheet("background-color: #0a0a0a; color: white;")

        tabs = QTabWidget()
        tabs.setStyleSheet("QTabWidget::pane { border: 1px solid rgba(255,255,255,0.2); } QTabBar::tab { background: #111; color: white; padding: 10px; } QTabBar::tab:selected { background: #333; }")
        
        games_tab = QWidget()
        g_layout = QVBoxLayout()
        
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        content = QWidget()
        c_layout = QVBoxLayout()
        
        card = QFrame()
        card.setStyleSheet("background-color: rgba(255,255,255,0.05); border: 1px solid rgba(255,255,255,0.2); border-radius: 15px; padding: 15px;")
        card_layout = QHBoxLayout()
        
        label = QLabel("GTA 5 (Wine/Lutris)")
        label.setStyleSheet("font-size: 18px; font-weight: bold;")
        card_layout.addWidget(label)
        
        btn = QPushButton("Установить")
        btn.setStyleSheet("background: #9b30ff; border-radius: 8px; padding: 8px; color: white;")
        btn.clicked.connect(lambda: self.install_game())
        card_layout.addWidget(btn)
        
        card.setLayout(card_layout)
        c_layout.addWidget(card)
        
        content.setLayout(c_layout)
        scroll.setWidget(content)
        g_layout.addWidget(scroll)
        games_tab.setLayout(g_layout)
        
        tabs.addTab(games_tab, "Игры")
        self.setCentralWidget(tabs)

    def install_game(self):
        subprocess.Popen(["kitty", "-e", "bash", "-c", "echo 'Установка GTA 5...'; sleep 2; echo 'Готово!'; sleep 2"])

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = AlabaStore()
    window.show()
    sys.exit(app.exec())
