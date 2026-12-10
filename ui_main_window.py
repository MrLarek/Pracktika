from PySide6.QtCore import QCoreApplication, QMetaObject, QRect, QSize, Qt
from PySide6.QtWidgets import (
    QFrame,
    QHBoxLayout,
    QLabel,
    QMainWindow,
    QSizePolicy,
    QSlider,
    QSpacerItem,
    QVBoxLayout,
    QWidget,
)
from servo_view import ServoView


class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName("MainWindow")
        MainWindow.resize(800, 600)
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName("centralwidget")
        self.verticalLayout = QVBoxLayout(self.centralwidget)
        self.verticalLayout.setObjectName("verticalLayout")

        self.servoView = ServoView(self.centralwidget)
        self.servoView.setObjectName("servoView")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(1)
        sizePolicy.setHeightForWidth(self.servoView.sizePolicy().hasHeightForWidth())
        self.servoView.setSizePolicy(sizePolicy)
        self.servoView.setMinimumSize(QSize(500, 250))
        self.verticalLayout.addWidget(self.servoView)

        self.sliderAngle = QSlider(self.centralwidget)
        self.sliderAngle.setObjectName("sliderAngle")
        self.sliderAngle.setEnabled(False)
        self.sliderAngle.setMinimum(10)
        self.sliderAngle.setMaximum(170)
        self.sliderAngle.setValue(90)
        self.sliderAngle.setOrientation(Qt.Orientation.Horizontal)
        self.verticalLayout.addWidget(self.sliderAngle)

        self.line = QFrame(self.centralwidget)
        self.line.setObjectName("line")
        self.line.setFrameShape(QFrame.Shape.HLine)
        self.line.setFrameShadow(QFrame.Shadow.Sunken)
        self.verticalLayout.addWidget(self.line)

        self.horizontalLayoutMode = QHBoxLayout()
        self.horizontalLayoutMode.setObjectName("horizontalLayoutMode")
        self.spacerLeft = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)
        self.horizontalLayoutMode.addItem(self.spacerLeft)

        self.labelAuto = QLabel(self.centralwidget)
        self.labelAuto.setObjectName("labelAuto")
        self.horizontalLayoutMode.addWidget(self.labelAuto)

        self.sliderMode = QSlider(self.centralwidget)
        self.sliderMode.setObjectName("sliderMode")
        self.sliderMode.setMinimumSize(QSize(52, 0))
        self.sliderMode.setMaximumSize(QSize(52, 16777215))
        self.sliderMode.setMaximum(1)
        self.sliderMode.setPageStep(1)
        self.sliderMode.setOrientation(Qt.Orientation.Horizontal)
        self.horizontalLayoutMode.addWidget(self.sliderMode)

        self.labelManual = QLabel(self.centralwidget)
        self.labelManual.setObjectName("labelManual")
        self.horizontalLayoutMode.addWidget(self.labelManual)

        self.spacerRight = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)
        self.horizontalLayoutMode.addItem(self.spacerRight)

        self.verticalLayout.addLayout(self.horizontalLayoutMode)
        MainWindow.setCentralWidget(self.centralwidget)

        self.retranslateUi(MainWindow)
        QMetaObject.connectSlotsByName(MainWindow)

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", "Солнечный трекер", None))
        self.labelAuto.setText(QCoreApplication.translate("MainWindow", "Автоматический", None))
        self.labelManual.setText(QCoreApplication.translate("MainWindow", "Ручной", None))
