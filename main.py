import math
import sys

from PySide6.QtCore import QTimer
from PySide6.QtWidgets import QApplication, QMainWindow

from ui_main_window import Ui_MainWindow

SERIAL_PORT = None

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        self.manual = False
        self.arm = 0.0
        self.left = 50.0
        self.right = 50.0
        self.t = 0.0
        self.last_sent = None
        self.rx_buffer = ""
        self.ser = None

        if SERIAL_PORT:
            import serial
            self.ser = serial.Serial(SERIAL_PORT, BAUD, timeout=0)

        self.ui.sliderMode.valueChanged.connect(self.on_mode)
        self.ui.sliderAngle.valueChanged.connect(self.on_angle)
        self.on_mode(0)

        self.timer = QTimer(self)
        self.timer.timeout.connect(self.tick)
        self.timer.start(40)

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
            pass

    def tick(self):
        self.read_sensors()

        if not self.manual:
            target = max(-80.0, min(80.0, (self.right - self.left) * 0.8))
            self.arm += (target - self.arm) * 0.1
            self.ui.sliderAngle.blockSignals(True)
            self.ui.sliderAngle.setValue(round(90 + self.arm))
            self.ui.sliderAngle.blockSignals(False)

        self.ui.sliderLeft.setValue(round(self.left))
        self.ui.sliderRight.setValue(round(self.right))

        mode = "Ручной режим" if self.manual else "Автоматический режим"
        self.ui.servoView.set_state(self.left, self.right, self.arm, mode)

        angle = round(90 + self.arm)
        if self.ser and angle != self.last_sent:
            self.ser.write(f"A{angle}\n".encode())
            self.last_sent = angle


if __name__ == "__main__":
    app = QApplication(sys.argv)
    win = MainWindow()
    win.show()
    sys.exit(app.exec())
