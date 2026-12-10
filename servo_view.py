from PySide6.QtCore import Qt, QRectF, QPointF
from PySide6.QtGui import QPainter, QColor, QPen, QBrush, QPolygonF, QFont, QPalette
from PySide6.QtWidgets import QWidget

PURPLE = QColor("#7F77DD")
AMBER = QColor("#EF9F27")
AMBER_DARK = QColor("#BA7517")


class ServoView(QWidget):

    def __init__(self, parent=None):
        super().__init__(parent)
        self.left_light = 50.0
        self.right_light = 50.0
        self.arm_angle = 0.0  # от -80 (влево) до +80 (вправо), 0 = вверх
        self.mode_text = "Автоматический режим"

    def set_state(self, left, right, arm_angle, mode_text):
        self.left_light = left
        self.right_light = right
        self.arm_angle = arm_angle
        self.mode_text = mode_text
        self.update()

    def _text(self, p, rect, text, size, color, bold=False):
        f = QFont(self.font())
        f.setPixelSize(size)
        f.setBold(bold)
        p.setFont(f)
        p.setPen(color)
        p.drawText(rect, Qt.AlignCenter, text)

    def _sensor(self, p, cx, light, caption, fg, fg2):
<<<<<<< HEAD
        # Коэффициент насыщенности: 0.0 (полностью прозрачный) -> 1.0 (максимально яркий)
        k = max(0.0, min(1.0, light / 100.0))

        fill = QColor(AMBER)
        fill.setAlphaF(k)

        # Ободок всегда виден, заливка зависит от освещённости
        p.setPen(QPen(AMBER_DARK, 2.0))
        p.setBrush(QBrush(fill))
        p.drawEllipse(QPointF(cx, 200), 38, 38)

        self._text(p, QRectF(cx - 40, 185, 80, 30), f"{round(light)}%", 14, fg, True)
=======
        k = max(0.0, min(1.0, light / 100.0))
        ray = QColor(AMBER)
        ray.setAlphaF(k)
        p.setPen(QPen(ray, 2, Qt.SolidLine, Qt.RoundCap))
        p.drawLine(QPointF(cx - 50, 130), QPointF(cx - 35, 145))
        p.drawLine(QPointF(cx, 115), QPointF(cx, 135))
        p.drawLine(QPointF(cx + 50, 130), QPointF(cx + 35, 145))
        fill = QColor(AMBER)
        fill.setAlphaF(0.12 + 0.88 * k)
        p.setPen(QPen(AMBER_DARK, 1.5))
        p.setBrush(QBrush(fill))
        p.drawEllipse(QPointF(cx, 200), 38, 38)
        self._text(p, QRectF(cx - 40, 185, 80, 30), f"{round(light)}%", 14, fg)
>>>>>>> d9e859a9be2546662da9ed5318f2e0be592ed9b4
        self._text(p, QRectF(cx - 100, 250, 200, 24), caption, 13, fg2)

    def paintEvent(self, event):
        p = QPainter(self)
        p.setRenderHint(QPainter.Antialiasing)
        w, h = self.width(), self.height()
        s = min(w / 680.0, h / 290.0)
        p.translate((w - 680 * s) / 2, (h - 290 * s) / 2)
        p.scale(s, s)

        pal = self.palette()
        fg = pal.color(QPalette.WindowText)
        fg2 = QColor(fg)
        fg2.setAlpha(150)
        line = QColor(fg)
        line.setAlpha(60)

<<<<<<< HEAD
        # Дуга и центральная ось
=======
>>>>>>> d9e859a9be2546662da9ed5318f2e0be592ed9b4
        p.setBrush(Qt.NoBrush)
        p.setPen(QPen(line, 1, Qt.DashLine))
        p.drawArc(QRectF(220, 110, 240, 240), 0, 180 * 16)
        p.setPen(QPen(line, 1))
        p.drawLine(QPointF(340, 230), QPointF(340, 100))

<<<<<<< HEAD
        # Корпус сервопривода
=======
>>>>>>> d9e859a9be2546662da9ed5318f2e0be592ed9b4
        p.setBrush(pal.color(QPalette.Base))
        p.setPen(QPen(fg2, 1))
        p.drawRoundedRect(QRectF(280, 215, 120, 60), 6, 6)
        self._text(p, QRectF(280, 215, 120, 60), "Сервопривод", 14, fg, True)

<<<<<<< HEAD
        # Стрелка поворота (без вывода цифр угла)
=======
>>>>>>> d9e859a9be2546662da9ed5318f2e0be592ed9b4
        p.save()
        p.translate(340, 230)
        p.rotate(self.arm_angle)
        p.setPen(QPen(PURPLE, 6, Qt.SolidLine, Qt.RoundCap))
        p.drawLine(QPointF(0, 0), QPointF(0, -115))
        p.setPen(Qt.NoPen)
        p.setBrush(PURPLE)
        p.drawPolygon(QPolygonF([QPointF(0, -130), QPointF(-12, -108), QPointF(12, -108)]))
        p.restore()

<<<<<<< HEAD
        # Ось вращения
=======
>>>>>>> d9e859a9be2546662da9ed5318f2e0be592ed9b4
        p.setBrush(pal.color(QPalette.Base))
        p.setPen(QPen(PURPLE, 2))
        p.drawEllipse(QPointF(340, 230), 9, 9)

<<<<<<< HEAD
        # Фоторезисторы
        self._sensor(p, 90, self.left_light, "Фоторезистор слева", fg, fg2)
        self._sensor(p, 590, self.right_light, "Фоторезистор справа", fg, fg2)

        # Заголовки (убран вывод угла в градусах)
=======
        self._sensor(p, 90, self.left_light, "Фоторезистор слева", fg, fg2)
        self._sensor(p, 590, self.right_light, "Фоторезистор справа", fg, fg2)

>>>>>>> d9e859a9be2546662da9ed5318f2e0be592ed9b4
        self._text(p, QRectF(140, 32, 400, 24), self.mode_text, 13, fg2)
        if abs(self.arm_angle) < 4:
            side = "По центру"
        else:
            side = "Вправо" if self.arm_angle > 0 else "Влево"
<<<<<<< HEAD
        self._text(p, QRectF(140, 56, 400, 28), side, 16, fg, True)
=======
        self._text(p, QRectF(140, 56, 400, 28), f"{side}, угол {round(90 + self.arm_angle)}°", 16, fg, True)
>>>>>>> d9e859a9be2546662da9ed5318f2e0be592ed9b4
