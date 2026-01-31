# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'weather_ui.ui'
##
## Created by: Qt User Interface Compiler version 6.10.1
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
from PySide6.QtWidgets import (QApplication, QComboBox, QHBoxLayout, QHeaderView,
    QLabel, QMainWindow, QMenuBar, QProgressBar,
    QPushButton, QSizePolicy, QSpacerItem, QStatusBar,
    QTableWidget, QTableWidgetItem, QVBoxLayout, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(900, 600)
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.verticalLayout = QVBoxLayout(self.centralwidget)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.title_label = QLabel(self.centralwidget)
        self.title_label.setObjectName(u"title_label")
        self.title_label.setAlignment(Qt.AlignCenter)
        font = QFont()
        font.setFamilies([u"Arial"])
        font.setPointSize(18)
        font.setBold(True)
        self.title_label.setFont(font)

        self.verticalLayout.addWidget(self.title_label)

        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.city_label = QLabel(self.centralwidget)
        self.city_label.setObjectName(u"city_label")
        font1 = QFont()
        font1.setFamilies([u"Arial"])
        font1.setPointSize(12)
        self.city_label.setFont(font1)

        self.horizontalLayout.addWidget(self.city_label)

        self.city_combo = QComboBox(self.centralwidget)
        self.city_combo.setObjectName(u"city_combo")
        self.city_combo.setFont(font1)

        self.horizontalLayout.addWidget(self.city_combo)

        self.fetch_button = QPushButton(self.centralwidget)
        self.fetch_button.setObjectName(u"fetch_button")
        self.fetch_button.setFont(font1)

        self.horizontalLayout.addWidget(self.fetch_button)

        self.horizontalSpacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout.addItem(self.horizontalSpacer)


        self.verticalLayout.addLayout(self.horizontalLayout)

        self.progress_bar = QProgressBar(self.centralwidget)
        self.progress_bar.setObjectName(u"progress_bar")
        self.progress_bar.setValue(0)
        self.progress_bar.setVisible(False)

        self.verticalLayout.addWidget(self.progress_bar)

        self.weather_table = QTableWidget(self.centralwidget)
        if (self.weather_table.columnCount() < 5):
            self.weather_table.setColumnCount(5)
        __qtablewidgetitem = QTableWidgetItem()
        self.weather_table.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        self.weather_table.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        __qtablewidgetitem2 = QTableWidgetItem()
        self.weather_table.setHorizontalHeaderItem(2, __qtablewidgetitem2)
        __qtablewidgetitem3 = QTableWidgetItem()
        self.weather_table.setHorizontalHeaderItem(3, __qtablewidgetitem3)
        __qtablewidgetitem4 = QTableWidgetItem()
        self.weather_table.setHorizontalHeaderItem(4, __qtablewidgetitem4)
        self.weather_table.setObjectName(u"weather_table")
        font2 = QFont()
        font2.setFamilies([u"Arial"])
        font2.setPointSize(11)
        self.weather_table.setFont(font2)
        self.weather_table.setColumnCount(5)
        self.weather_table.horizontalHeader().setVisible(True)
        self.weather_table.horizontalHeader().setStretchLastSection(True)

        self.verticalLayout.addWidget(self.weather_table)

        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(MainWindow)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 900, 21))
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.retranslateUi(MainWindow)
        self.fetch_button.clicked.connect(MainWindow.on_fetch_button_clicked)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"\u4e2d\u56fd\u5929\u6c14\u7f51 - \u5929\u6c14\u9884\u62a5\u67e5\u8be2", None))
        self.title_label.setText(QCoreApplication.translate("MainWindow", u"\u4e2d\u56fd\u5929\u6c14\u7f51 - \u5929\u6c14\u9884\u62a5\u67e5\u8be2", None))
        self.city_label.setText(QCoreApplication.translate("MainWindow", u"\u9009\u62e9\u57ce\u5e02:", None))
        self.fetch_button.setText(QCoreApplication.translate("MainWindow", u"\u67e5\u8be2\u5929\u6c14", None))
        ___qtablewidgetitem = self.weather_table.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("MainWindow", u"\u65e5\u671f", None));
        ___qtablewidgetitem1 = self.weather_table.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("MainWindow", u"\u56fe\u6807", None));
        ___qtablewidgetitem2 = self.weather_table.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("MainWindow", u"\u5929\u6c14\u72b6\u51b5", None));
        ___qtablewidgetitem3 = self.weather_table.horizontalHeaderItem(3)
        ___qtablewidgetitem3.setText(QCoreApplication.translate("MainWindow", u"\u6e29\u5ea6", None));
        ___qtablewidgetitem4 = self.weather_table.horizontalHeaderItem(4)
        ___qtablewidgetitem4.setText(QCoreApplication.translate("MainWindow", u"\u98ce\u5411", None));
    # retranslateUi

