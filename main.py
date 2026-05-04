import sys
import os
from PyQt6.QtWidgets import QApplication, QWidget, QLabel, QVBoxLayout
from PyQt6.QtCore import QSize, QTimer, QTime, Qt
from PyQt6.QtGui import QIcon,QFont, QFontDatabase

def resource_path(relative_path):
    try:
        base_path = sys._MEIPASS
    except AttributeError:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)

class DigitalClock(QWidget):
    def __init__(self):
        super().__init__()
        self.FONT = 200
        self.WIDTH = 950
        self.HEIGHT = 300

        self.icon = QIcon(resource_path("src/clock.png"))
        self.clock_font_id = QFontDatabase.addApplicationFont(resource_path("src/DS-DIGIT.TTF"))

        families = QFontDatabase.applicationFontFamilies(self.clock_font_id)

        if families:
            self.clock_font_family = families[0]
        else:
            self.clock_font_family = "Arial"

        self.clock_font = QFont(self.clock_font_family, self.FONT)

        self.time_label = QLabel(self)
        self.time_label.setFont(self.clock_font)

        self.timer = QTimer(self)
        self.screen_size = app.primaryScreen().size()

        self.initUI()
        self.set_styles()

    def initUI(self):
        self.setWindowTitle("Clock")
        self.setWindowIcon(self.icon)
        self.setGeometry(0, 0, self.WIDTH, self.HEIGHT)
        self.setGeometry(self.screen_size.width() - self.width(), 30, self.width(), self.height())

        vbox = QVBoxLayout()
        vbox.addWidget(self.time_label)
        self.setLayout(vbox)

        self.time_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.timer.timeout.connect(self.update_time)
        self.timer.start(1000)

        self.update_time()

    def set_styles(self):
        self.setStyleSheet("background-color: #1a161c;")
        self.time_label.setStyleSheet(f"""
                                            font-size: {int(self.FONT)}px;
                                            color: white;
                                        """)

    def update_time(self):
        current_time = QTime.currentTime().toString("hh:mm:ss AP")
        self.time_label.setText(current_time)

    def resizeEvent(self, event):
        width = event.size().width()
        height = event.size().height()

        self.FONT = max(min(width // 8, height * 0.5), self.FONT)

        self.set_styles()
        super().resizeEvent(event)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    clock = DigitalClock()
    clock.show()
    sys.exit(app.exec())