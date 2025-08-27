import sys
from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QPushButton, QLabel, QListWidget,
)
from PyQt5.QtCore import QTimer, QTime, Qt

from datetime import datetime
import os
import qdarkstyle

class Stopwatch(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Stopwatch")
        self.resize(300, 300)

        layout = QVBoxLayout()

        self.label = QLabel("00:00.0", self)
        self.label.setStyleSheet("font-size: 36px; font-family: monospace;")
        self.label.setAlignment(Qt.AlignCenter)
        layout.addWidget(self.label)

        self.pause_btn = QPushButton("Pause", self)
        self.pause_btn.clicked.connect(self.toggle_pause)
        layout.addWidget(self.pause_btn)

        self.log = QListWidget(self)
        layout.addWidget(self.log)

        self.setLayout(layout)

        self.qtime = QTime(0, 0, 0, 0)
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.update_time)
        self.timer.start(100)  # update every 100ms

        self.paused = False
        self.load_logs()

    def load_logs(self):
        if os.path.exists("time_log.txt"):
            with open("time_log.txt", "r") as f:
                lines = f.readlines()

            for line in reversed(lines[-10:]):
                self.log.addItem(line.strip())
        else:
            print("path does not exist")

    def update_time(self):
        self.qtime = self.qtime.addMSecs(100)
        h = self.qtime.hour()
        m = self.qtime.minute()
        s = self.qtime.second()
        t = self.qtime.msec()//100
        text = f"{h:02d}:{m:02d}:{s:02d}.{t}"
        self.label.setText(text)


    def closeEvent(self, event):
        timestamp = datetime.now().strftime("%m-%d %H:%M")
        session_time = self.qtime.toString("mm:ss.z")[:-2]  
        log_entry = f"{timestamp} | Session time: {session_time}"
        with open("time_log.txt", "a") as f:
            f.write(log_entry + "\n")

        event.accept()

    def toggle_pause(self):
        if self.paused:
            self.timer.start(100)
            self.pause_btn.setText("Pause")
            self.paused = False
        else:
            self.timer.stop()
            self.pause_btn.setText("Resume")
            self.paused = True


if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setStyleSheet(qdarkstyle.load_stylesheet_pyqt5())
    win = Stopwatch()
    win.show()
    sys.exit(app.exec_())
