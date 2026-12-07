STYLE = """
QWidget {
    background-color: #0a0a0a;
    color: #ffffff;
    font-family: 'Inter', 'Roboto', sans-serif;
    font-size: 16px;
}
QMainWindow {
    background-color: #0a0a0a;
    border: 2px solid #ffffff;
    border-radius: 15px;
}
QPushButton {
    background-color: rgba(255, 255, 255, 0.05);
    color: #ffffff;
    border: 1px solid #ffffff;
    border-radius: 10px;
    padding: 10px 20px;
    font-weight: bold;
}
QPushButton:hover {
    background-color: rgba(255, 255, 255, 0.15);
    border: 1px solid #9b30ff;
}
QLineEdit, QPlainTextEdit, QTextEdit {
    background-color: rgba(255, 255, 255, 0.05);
    border: 1px solid rgba(255, 255, 255, 0.2);
    border-radius: 10px;
    color: #ffffff;
    padding: 5px;
}
QTabWidget::pane {
    border: 1px solid rgba(255, 255, 255, 0.2);
    border-radius: 15px;
    background-color: rgba(20, 20, 20, 0.7);
}
QTabBar::tab {
    background: transparent;
    color: #888;
    padding: 10px 20px;
}
QTabBar::tab:selected {
    color: #ffffff;
    border-bottom: 2px solid #ffffff;
}
QScrollBar:vertical {
    background: transparent;
    width: 10px;
}
QScrollBar::handle:vertical {
    background: #ffffff;
    border-radius: 5px;
}
"""
