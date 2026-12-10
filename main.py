import sys
import os
import sqlite3
import random
from datetime import datetime

from PySide6.QtCore import QTimer
from PySide6.QtWidgets import QApplication, QMainWindow

from ui_main_window import Ui_MainWindow

SERIAL_PORT = None
BAUD = 9600


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        self.manual = False
        self.arm = 0.0
        self.left = 50.0
        self.right = 50.0
        self.last_sent = None
        self.rx_buffer = ""
        self.ser = None

        # Целевые случайные значения для симуляции (когда плата не подключена)
        self.sim_target_left = 50.0
        self.sim_target_right = 50.0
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
            self.arm = value - 90

    def read_sensors(self):
        if self.ser:
            self.rx_buffer += self.ser.read(256).decode(errors="ignore")
            while "\n" in self.rx_buffer:
                line, self.rx_buffer = self.rx_buffer.split("\n", 1)
                try:
                    a, b = line.strip().split(",")
                    self.left = int(a) / 1023 * 100
                    self.right = int(b) / 1023 * 100
                except ValueError:
                    pass
        else:
            # Генерация случайных значений света каждые ~2 секунды (50 тиков по 40 мс)
            # с плавным переходом, чтобы интерфейс и трекер подстраивались под них
            self.sim_ticks += 1
            if self.sim_ticks >= 50:
                self.sim_ticks = 0
                self.sim_target_left = random.uniform(0, 100)
                self.sim_target_right = random.uniform(0, 100)

            self.left += (self.sim_target_left - self.left) * 0.08
            self.right += (self.sim_target_right - self.right) * 0.08

    def tick(self):
        self.read_sensors()

        if not self.manual:
            target = max(-80.0, min(80.0, (self.right - self.left) * 0.8))
            self.arm += (target - self.arm) * 0.1
            self.ui.sliderAngle.blockSignals(True)
            self.ui.sliderAngle.setValue(round(90 + self.arm))
            self.ui.sliderAngle.blockSignals(False)

        mode = "Ручной режим" if self.manual else "Автоматический режим"
        self.ui.servoView.set_state(self.left, self.right, self.arm, mode)

        angle = round(90 + self.arm)
        if self.ser and angle != self.last_sent:
            self.ser.write(f"A{angle}\n".encode())
            self.last_sent = angle

    def log_state(self):
        # Записываем текущие актуальные значения (будь то с платы или из симуляции)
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
