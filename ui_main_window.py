<<<<<<< HEAD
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

=======
# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'main_window.ui'
##
## Created by: Qt User Interface Compiler version 6.12.1
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QFrame, QGridLayout, QHBoxLayout,
    QLabel, QMainWindow, QSizePolicy, QSlider,
    QSpacerItem, QVBoxLayout, QWidget)

from servo_view import ServoView
>>>>>>> d9e859a9be2546662da9ed5318f2e0be592ed9b4

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
<<<<<<< HEAD
            MainWindow.setObjectName("MainWindow")
        MainWindow.resize(800, 600)
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName("centralwidget")
        self.verticalLayout = QVBoxLayout(self.centralwidget)
        self.verticalLayout.setObjectName("verticalLayout")

        self.servoView = ServoView(self.centralwidget)
        self.servoView.setObjectName("servoView")
=======
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(800, 600)
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.verticalLayout = QVBoxLayout(self.centralwidget)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.servoView = ServoView(self.centralwidget)
        self.servoView.setObjectName(u"servoView")
>>>>>>> d9e859a9be2546662da9ed5318f2e0be592ed9b4
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(1)
        sizePolicy.setHeightForWidth(self.servoView.sizePolicy().hasHeightForWidth())
        self.servoView.setSizePolicy(sizePolicy)
        self.servoView.setMinimumSize(QSize(500, 250))
<<<<<<< HEAD
        self.verticalLayout.addWidget(self.servoView)

        self.sliderAngle = QSlider(self.centralwidget)
        self.sliderAngle.setObjectName("sliderAngle")
=======

        self.verticalLayout.addWidget(self.servoView)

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

        self.labelAngle = QLabel(self.centralwidget)
        self.labelAngle.setObjectName(u"labelAngle")

        self.verticalLayout.addWidget(self.labelAngle)

        self.sliderAngle = QSlider(self.centralwidget)
        self.sliderAngle.setObjectName(u"sliderAngle")
>>>>>>> d9e859a9be2546662da9ed5318f2e0be592ed9b4
        self.sliderAngle.setEnabled(False)
        self.sliderAngle.setMinimum(10)
        self.sliderAngle.setMaximum(170)
        self.sliderAngle.setValue(90)
<<<<<<< HEAD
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
=======
        self.sliderAngle.setOrientation(Qt.Horizontal)

        self.verticalLayout.addWidget(self.sliderAngle)

        self.line = QFrame(self.centralwidget)
        self.line.setObjectName(u"line")
        self.line.setFrameShape(QFrame.Shape.HLine)
        self.line.setFrameShadow(QFrame.Shadow.Sunken)

        self.verticalLayout.addWidget(self.line)

        self.horizontalLayoutMode = QHBoxLayout()
        self.horizontalLayoutMode.setObjectName(u"horizontalLayoutMode")
        self.spacerLeft = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayoutMode.addItem(self.spacerLeft)

        self.labelAuto = QLabel(self.centralwidget)
        self.labelAuto.setObjectName(u"labelAuto")

        self.horizontalLayoutMode.addWidget(self.labelAuto)

        self.sliderMode = QSlider(self.centralwidget)
        self.sliderMode.setObjectName(u"sliderMode")
>>>>>>> d9e859a9be2546662da9ed5318f2e0be592ed9b4
        self.sliderMode.setMinimumSize(QSize(52, 0))
        self.sliderMode.setMaximumSize(QSize(52, 16777215))
        self.sliderMode.setMaximum(1)
        self.sliderMode.setPageStep(1)
<<<<<<< HEAD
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
=======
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
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle("")
        self.labelLeft.setText(QCoreApplication.translate("MainWindow", u"\u0421\u0432\u0435\u0442 \u0441\u043b\u0435\u0432\u0430", None))
        self.labelRight.setText(QCoreApplication.translate("MainWindow", u"\u0421\u0432\u0435\u0442 \u0441\u043f\u0440\u0430\u0432\u0430", None))
        self.labelAngle.setText(QCoreApplication.translate("MainWindow", u"\u0423\u0433\u043e\u043b \u0441\u0435\u0440\u0432\u043e\u043f\u0440\u0438\u0432\u043e\u0434\u0430", None))
        self.labelAuto.setText(QCoreApplication.translate("MainWindow", u"\u0410\u0432\u0442\u043e\u043c\u0430\u0442\u0438\u0447\u0435\u0441\u043a\u0438\u0439", None))
        self.labelManual.setText(QCoreApplication.translate("MainWindow", u"\u0420\u0443\u0447\u043d\u043e\u0439", None))
    # retranslateUi

>>>>>>> d9e859a9be2546662da9ed5318f2e0be592ed9b4
