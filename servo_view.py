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
        self.arm_angle = 0.0  # от -80 до +80
        self.is_manual = False

    def set_state(self, left, right, arm_angle, is_manual):
        self.left_light = left
        self.right_light = right
        self.arm_angle = arm_angle
        self.is_manual = is_manual
        self.update()

    def _text(self, p, rect, text, size, color, bold=False):
        f = QFont(self.font())
        f.setPixelSize(size)
        f.setBold(bold)
        p.setFont(f)
        p.setPen(color)
        p.drawText(rect, Qt.AlignCenter, text)

    def _sensor(self, p, cx, light, caption, fg, fg2) -> None:
        # k меняется от 0.0 (нет света) до 1.0 (максимум)
        k = max(0.0, min(1.0, light / 100.0))

        # Заливка круга: прозрачный при 0%, насыщенный при 100%
        fill = QColor(AMBER)
        fill.setAlphaF(k)

        # Контур круга всегда виден (постоянный ободок)
        p.setPen(QPen(AMBER_DARK, 1.5))
        p.setBrush(QBrush(fill))
        p.drawEllipse(QPointF(cx, 180), 38, 38)

        # Вывод процента освещенности над датчиком и подписи под ним
        self._text(p, QRectF(cx - 40, 120, 80, 30), f"{round(light)}%", 14, fg, True)
        self._text(p, QRectF(cx - 100, 230, 200, 24), caption, 13, fg2)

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

        # Дуга и центральная ось
        p.setBrush(Qt.NoBrush)
        p.setPen(QPen(line, 1, Qt.DashLine))
        p.drawArc(QRectF(220, 110, 240, 240), 0, 180 * 16)
        p.setPen(QPen(line, 1))
        p.drawLine(QPointF(340, 230), QPointF(340, 100))

        # Корпус сервопривода
        p.setBrush(pal.color(QPalette.Base))
        p.setPen(QPen(fg2, 1))
        p.drawRoundedRect(QRectF(280, 215, 120, 60), 6, 6)
        self._text(p, QRectF(280, 215, 120, 60), "Сервопривод", 14, fg, True)

        # Стрелка поворота
        p.save()
        p.translate(340, 230)
        p.rotate(-self.arm_angle)
        p.setPen(QPen(PURPLE, 6, Qt.SolidLine, Qt.RoundCap))
        p.drawLine(QPointF(0, 0), QPointF(0, -115))
        p.setPen(Qt.NoPen)
        p.setBrush(PURPLE)
        p.drawPolygon(QPolygonF([QPointF(0, -130), QPointF(-12, -108), QPointF(12, -108)]))
        p.restore()

        # Ось вращения
        p.setBrush(pal.color(QPalette.Base))
        p.setPen(QPen(PURPLE, 2))
        p.drawEllipse(QPointF(340, 230), 9, 9)

        # Отрисовка обновленных фоторезисторов
        self._sensor(p, 90, self.left_light, "Фоторезистор слева", fg, fg2)
        self._sensor(p, 590, self.right_light, "Фоторезистор справа", fg, fg2)

        # Текстовый статус режима работы (вверху по центру)
        mode_text = "Ручной режим" if self.is_manual else "Автоматический режим"
        self._text(p, QRectF(140, 45, 400, 24), mode_text, 14, fg, True)
