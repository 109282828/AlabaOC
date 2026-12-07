#!/usr/bin/env python3
import sys
from PyQt6.QtCore import QUrl
from PyQt6.QtWidgets import QApplication, QMainWindow, QToolBar, QLineEdit, QPushButton
from PyQt6.QtWebEngineWidgets import QWebEngineView
from PyQt6.QtWebEngineCore import QWebEngineProfile, QWebEnginePage

class AlabaBrowser(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("AlabaBrowser")
        self.resize(1200, 800)
        self.setStyleSheet("background-color: #0a0a0a; color: white;")

        self.profile = QWebEngineProfile("AlabaGhost", self)
        self.profile.setHttpCacheType(QWebEngineProfile.HttpCacheType.NoCache)
        self.profile.setPersistentCookiesPolicy(QWebEngineProfile.PersistentCookiesPolicy.NoPersistentCookies)
        
        self.profile.setProxy(("socks5://127.0.0.1:9050", 0, "", ""))

        self.view = QWebEngineView(self)
        self.page = QWebEnginePage(self.profile, self.view)
        self.view.setPage(self.page)
        
        self.view.setHtml("""
            <body style="background-color: #0a0a0a; color: white; font-family: sans-serif; display: flex; justify-content: center; align-items: center; height: 100vh; margin: 0;">
                <h1 style="font-size: 50px; text-shadow: 0 0 20px #ffffff;">Alaba не предаст!</h1>
            </body>
        """)

        nav = QToolBar()
        nav.setStyleSheet("background: #111; border-bottom: 1px solid #333;")
        self.addToolBar(nav)
        
        back_btn = QPushButton("←")
        back_btn.setStyleSheet("color: white; background: transparent; border: none; font-size: 20px;")
        back_btn.clicked.connect(self.view.back)
        nav.addWidget(back_btn)
        
        self.url_bar = QLineEdit()
        self.url_bar.setStyleSheet("background: #222; color: white; border: 1px solid #444; border-radius: 10px; padding: 5px;")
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
