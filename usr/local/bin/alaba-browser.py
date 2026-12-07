#!/usr/bin/env python3
import sys
from PyQt6.QtCore import QUrl, QTimer
from PyQt6.QtWidgets import QApplication, QMainWindow, QToolBar, QLineEdit, QPushButton, QVBoxLayout, QWidget
from PyQt6.QtWebEngineWidgets import QWebEngineView
from PyQt6.QtWebEngineCore import QWebEngineProfile, QWebEnginePage

class AlabaBrowser(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("AlabaBrowser")
        self.resize(1200, 800)
        self.setStyleSheet("background-color: #0a0a0a; color: white;")

        # Настройка профиля (Ghost Mode)
        self.profile = QWebEngineProfile("AlabaGhost", self)
        self.profile.setHttpCacheType(QWebEngineProfile.HttpCacheType.NoCache)
        self.profile.setPersistentCookiesPolicy(QWebEngineProfile.PersistentCookiesPolicy.NoPersistentCookies)
        
        # Tor Proxy
        self.profile.setProxy(("socks5://127.0.0.1:9050", 0, "", "")) # Прокси

        self.view = QWebEngineView(self)
        self.page = QWebEnginePage(self.profile, self.view)
        self.view.setPage(self.page)
        
        # Стартовая страница
        self.view.setHtml("""
            <body style="background-color: #0a0a0a; color: white; font-family: sans-serif; display: flex; justify-content: center; align-items: center; height: 100vh;">
                <h1 style="font-size: 50px; text-shadow: 0 0 20px #9b30ff;">Alaba не предаст!</h1>
            </body>
        """)

        # Верхняя панель
        nav = QToolBar()
        self.addToolBar(nav)
        
        back_btn = QPushButton("←")
        back_btn.clicked.connect(self.view.back)
        nav.addWidget(back_btn)
        
        self.url_bar = QLineEdit()
        self.url_bar.returnPressed.connect(self.navigate)
        nav.addWidget(self.url_bar)

        self.setCentralWidget(self.view)

    def navigate(self):
        url = self.url_bar.text()
        if not url.startswith("http"):
            url = "http://" + url
        self.view.setUrl(QUrl(url))

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = AlabaBrowser()
    window.show()
    sys.exit(app.exec())
