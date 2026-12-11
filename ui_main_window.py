# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'main_window.ui'
##
## Created by: Qt User Interface Compiler version 6.12.1
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import QCoreApplication, QMetaObject, QRect, QSize, Qt
from PySide6.QtWidgets import (
    QFrame,
    QGridLayout,
    QHBoxLayout,
    QLabel,
    QMainWindow,
    QSizePolicy,
    QSlider,
    QSpacerItem,
    QVBoxLayout,
    QWidget,
)

import servo_view


class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(800, 600)
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.verticalLayout = QVBoxLayout(self.centralwidget)
        self.verticalLayout.setObjectName(u"verticalLayout")

        self.servoView = servo_view.ServoView(self.centralwidget)
        self.servoView.setObjectName(u"servoView")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(1)
        sizePolicy.setHeightForWidth(self.servoView.sizePolicy().hasHeightForWidth())
        self.servoView.setSizePolicy(sizePolicy)
        self.servoView.setMinimumSize(QSize(500, 250))
        self.verticalLayout.addWidget(self.servoView)

        # Сетка датчиков освещенности
        self.gridLight = QGridLayout()
        self.gridLight.setObjectName(u"gridLight")

        self.labelLeft = QLabel(self.centralwidget)
        self.labelLeft.setObjectName(u"labelLeft")
        self.gridLight.addWidget(self.labelLeft, 0, 0, 1, 1)

        self.labelRight = QLabel(self.centralwidget)
        self.labelRight.setObjectName(u"labelRight")
        self.gridLight.addWidget(self.labelRight, 0, 1, 1, 1)

        self.sliderLeft = QSlider(self.centralwidget)
        self.sliderLeft.setObjectName(u"sliderLeft")
        self.sliderLeft.setEnabled(False)
        self.sliderLeft.setMaximum(100)
        self.sliderLeft.setValue(50)
        self.sliderLeft.setOrientation(Qt.Horizontal)
        self.gridLight.addWidget(self.sliderLeft, 1, 0, 1, 1)

        self.sliderRight = QSlider(self.centralwidget)
        self.sliderRight.setObjectName(u"sliderRight")
        self.sliderRight.setEnabled(False)
        self.sliderRight.setMaximum(100)
        self.sliderRight.setValue(50)
        self.sliderRight.setOrientation(Qt.Horizontal)
        self.gridLight.addWidget(self.sliderRight, 1, 1, 1, 1)

        self.verticalLayout.addLayout(self.gridLight)

        # Метка угла сервопривода
        self.labelAngle = QLabel(self.centralwidget)
        self.labelAngle.setObjectName(u"labelAngle")
        self.verticalLayout.addWidget(self.labelAngle)

        # Ползунок угла
        self.sliderAngle = QSlider(self.centralwidget)
        self.sliderAngle.setObjectName(u"sliderAngle")
        self.sliderAngle.setEnabled(False)
        self.sliderAngle.setMinimum(10)
        self.sliderAngle.setMaximum(170)
        self.sliderAngle.setValue(90)
        self.sliderAngle.setOrientation(Qt.Horizontal)
        self.verticalLayout.addWidget(self.sliderAngle)

        # Разделительная линия
        self.line = QFrame(self.centralwidget)
        self.line.setObjectName(u"line")
        self.line.setFrameShape(QFrame.Shape.HLine)
        self.line.setFrameShadow(QFrame.Shadow.Sunken)
        self.verticalLayout.addWidget(self.line)

        # Переключатель режимов
        self.horizontalLayoutMode = QHBoxLayout()
        self.horizontalLayoutMode.setObjectName(u"horizontalLayoutMode")

        self.spacerLeft = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)
        self.horizontalLayoutMode.addItem(self.spacerLeft)

        self.labelAuto = QLabel(self.centralwidget)
        self.labelAuto.setObjectName(u"labelAuto")
        self.horizontalLayoutMode.addWidget(self.labelAuto)

        self.sliderMode = QSlider(self.centralwidget)
        self.sliderMode.setObjectName(u"sliderMode")
        self.sliderMode.setMinimumSize(QSize(52, 0))
        self.sliderMode.setMaximumSize(QSize(52, 16777215))
        self.sliderMode.setMaximum(1)
        self.sliderMode.setPageStep(1)
        self.sliderMode.setOrientation(Qt.Horizontal)
        self.horizontalLayoutMode.addWidget(self.sliderMode)

        self.labelManual = QLabel(self.centralwidget)
        self.labelManual.setObjectName(u"labelManual")
        self.horizontalLayoutMode.addWidget(self.labelManual)

        self.spacerRight = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)
        self.horizontalLayoutMode.addItem(self.spacerRight)

        self.verticalLayout.addLayout(self.horizontalLayoutMode)
        MainWindow.setCentralWidget(self.centralwidget)

        self.retranslateUi(MainWindow)
        QMetaObject.connectSlotsByName(MainWindow)

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", "Солнечный трекер", None))
        self.labelLeft.setText(QCoreApplication.translate("MainWindow", "Левый датчик", None))
        self.labelRight.setText(QCoreApplication.translate("MainWindow", "Правый датчик", None))
        self.labelAngle.setText(QCoreApplication.translate("MainWindow", "Угол сервопривода", None))
        self.labelAuto.setText(QCoreApplication.translate("MainWindow", "Автоматический", None))
        self.labelManual.setText(QCoreApplication.translate("MainWindow", "Ручной", None))
