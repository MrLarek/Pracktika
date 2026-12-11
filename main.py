import math
import sys
import os
import sqlite3
import random
from datetime import datetime

from PySide6.QtCore import QTimer
from PySide6.QtWidgets import QApplication, QMainWindow

import ui_main_window

SERIAL_PORT = "COM4"
BAUD = 9600


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = ui_main_window.Ui_MainWindow()
        self.ui.setupUi(self)

        # Скрываем нижние ползунки "свет слева/справа" и их текстовые метки
        self.ui.labelLeft.hide()
        self.ui.labelRight.hide()
        self.ui.sliderLeft.hide()
        self.ui.sliderRight.hide()

        self.manual = False
        self.arm = 0.0
        self.left = 50.0
        self.right = 50.0
        self.t = 0.0
        self.last_sent = None
        self.rx_buffer = ""
        self.ser = None

        # Целевые случайные значения для симуляции
        self.sim_target_right = 50.0
        self.sim_target_left = 50.0
        self.sim_ticks = 0

        if SERIAL_PORT:
            import serial
            self.ser = serial.Serial(SERIAL_PORT, BAUD, timeout=0)

        self.ui.sliderMode.valueChanged.connect(self.on_mode)
        self.ui.sliderAngle.valueChanged.connect(self.on_angle)
        self.on_mode(0)

        self.timer = QTimer(self)
        self.timer.timeout.connect(self.tick)
        self.timer.start(40)

        db_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "servo_log.db")
        self.db = sqlite3.connect(db_path)
        self.db.execute(
            "CREATE TABLE IF NOT EXISTS readings ("
            "id INTEGER PRIMARY KEY AUTOINCREMENT, "
            "ts TEXT NOT NULL, "
            "left_light REAL NOT NULL, "
            "right_light REAL NOT NULL, "
            "servo_angle INTEGER NOT NULL, "
            "mode TEXT NOT NULL)"
        )
        self.db.commit()

        self.log_timer = QTimer(self)
        self.log_timer.timeout.connect(self.log_state)
        self.log_timer.start(10000)

    def on_mode(self, value):
        self.manual = value == 1
        self.ui.sliderAngle.setEnabled(self.manual)

    def on_angle(self, value):
        if self.manual:
            self.arm = 90 - value

    def read_sensors(self):
        if self.ser:
            self.rx_buffer += self.ser.read(256).decode(errors="ignore")
            while "\n" in self.rx_buffer:
                line, self.rx_buffer = self.rx_buffer.split("\n", 1)
                try:
                    a, b = line.strip().split(",")
                    self.right = int(a) / 1023 * 100
                    self.left = int(b) / 1023 * 100
                except ValueError:
                    pass
        else:
            self.sim_ticks += 1
            if self.sim_ticks >= 50:
                self.sim_ticks = 0
                self.sim_target_right = random.uniform(0, 100)
                self.sim_target_left = random.uniform(0, 100)

            self.right += (self.sim_target_right - self.right) * 0.08
            self.left += (self.sim_target_left - self.left) * 0.08

    def tick(self):
        self.read_sensors()

        if not self.manual:
            target = max(-80.0, min(80.0, (self.left - self.right) * 0.8))
            self.arm += (target - self.arm) * 0.1
            self.ui.sliderAngle.blockSignals(True)
            self.ui.sliderAngle.setValue(round(90 - self.arm))
            self.ui.sliderAngle.blockSignals(False)

        # Обновляем ServoView без лишних параметров
        self.ui.servoView.set_state(self.left, self.right, self.arm, self.manual)

        # Передача физического угла на плату
        angle = round(90 + self.arm)
        if self.ser and angle != self.last_sent:
            self.ser.write(f"A{angle}\n".encode())
            self.last_sent = angle

    def log_state(self):
        left, right = self.left, self.right
        angle = round(90 + self.arm)
        mode = "manual" if self.manual else "auto"

        self.db.execute(
            "INSERT INTO readings (ts, left_light, right_light, servo_angle, mode) "
            "VALUES (?, ?, ?, ?, ?)",
            (
                datetime.now().isoformat(timespec="seconds"),
                round(left, 1),
                round(right, 1),
                angle,
                mode,
            ),
        )
        self.db.commit()

    def closeEvent(self, event):
        self.db.close()
        super().closeEvent(event)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    win = MainWindow()
    win.show()
    sys.exit(app.exec())
