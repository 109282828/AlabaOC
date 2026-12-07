#!/usr/bin/env python3
import sys
import subprocess
from PyQt6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
                             QPlainTextEdit, QPushButton, QTextEdit, QSplitter)
from PyQt6.QtGui import QFont, QColor, QPalette
from PyQt6.QtCore import Qt
from PyQt6.QtWebEngineWidgets import QWebEngineView # Для превью

class AlabaPY(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("AlabaPY Editor")
        self.resize(1000, 700)
        self.setStyleSheet("background-color: #0a0a0a; color: white;")

        main_widget = QWidget()
        layout = QVBoxLayout()

        # Текстовый редактор
        self.editor = QPlainTextEdit()
        self.editor.setStyleSheet("background-color: #1e1e1e; color: #d4d4d4; font-family: 'JetBrainsMono'; font-size: 14px;")
        self.editor.setPlainText("# Напиши свой код на Python здесь\nprint('Привет, AlabaOC!')\n")

        # Кнопка запуска
        btn_layout = QHBoxLayout()
        run_btn = QPushButton("▶ Запустить")
        run_btn.setStyleSheet("background: #2e7d32; color: white; padding: 10px; font-weight: bold; border-radius: 5px;")
        run_btn.clicked.connect(self.run_code)
        btn_layout.addWidget(run_btn)
        btn_layout.addStretch()

        # Консоль вывода
        self.console = QTextEdit()
        self.console.setStyleSheet("background-color: #000000; color: #00ff00; font-family: monospace;")
        self.console.setReadOnly(True)

        splitter = QSplitter(Qt.Orientation.Vertical)
        splitter.addWidget(self.editor)
        splitter.addWidget(self.console)

        layout.addLayout(btn_layout)
        layout.addWidget(splitter)
        main_widget.setLayout(layout)
        self.setCentralWidget(main_widget)

    def run_code(self):
        code = self.editor.toPlainText()
        self.console.clear()
        try:
            # Запускаем код через python3 -c
            result = subprocess.run(["python3", "-c", code], capture_output=True, text=True, timeout=5)
            if result.stdout:
                self.console.setTextColor(QColor("#ffffff"))
                self.console.append(result.stdout)
            if result.stderr:
                self.console.setTextColor(QColor("#ff0000"))
                self.console.append(result.stderr)
        except Exception as e:
            self.console.setTextColor(QColor("#ff0000"))
            self.console.append(str(e))

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = AlabaPY()
    window.show()
    sys.exit(app.exec())
