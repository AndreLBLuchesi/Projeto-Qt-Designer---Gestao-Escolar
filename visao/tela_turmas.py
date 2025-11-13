# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'tela_turmas.ui'
##
## Created by: Qt User Interface Compiler version 6.10.0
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
from PySide6.QtWidgets import (QApplication, QHeaderView, QLabel, QPushButton,
    QSizePolicy, QTreeWidget, QTreeWidgetItem, QWidget)

class Ui_Form(object):
    def setupUi(self, Form):
        if not Form.objectName():
            Form.setObjectName(u"Form")
        Form.resize(571, 495)
        self.label_titulo = QLabel(Form)
        self.label_titulo.setObjectName(u"label_titulo")
        self.label_titulo.setGeometry(QRect(10, 20, 501, 31))
        self.button_adicionar = QPushButton(Form)
        self.button_adicionar.setObjectName(u"button_adicionar")
        self.button_adicionar.setGeometry(QRect(460, 110, 81, 31))
        self.button_editar = QPushButton(Form)
        self.button_editar.setObjectName(u"button_editar")
        self.button_editar.setGeometry(QRect(382, 110, 80, 31))
        self.button_remover = QPushButton(Form)
        self.button_remover.setObjectName(u"button_remover")
        self.button_remover.setGeometry(QRect(304, 110, 80, 31))
        self.treeWidget = QTreeWidget(Form)
        self.treeWidget.setObjectName(u"treeWidget")
        self.treeWidget.setGeometry(QRect(30, 140, 511, 281))

        self.retranslateUi(Form)

        QMetaObject.connectSlotsByName(Form)
    # setupUi

    def retranslateUi(self, Form):
        Form.setWindowTitle(QCoreApplication.translate("Form", u"Form", None))
        self.label_titulo.setText(QCoreApplication.translate("Form", u"<html><head/><body><p align=\"center\"><span style=\" font-size:16pt; font-weight:600; color:#ff55ff;\">Turmas</span></p></body></html>", None))
        self.button_adicionar.setText(QCoreApplication.translate("Form", u"Adicionar", None))
        self.button_editar.setText(QCoreApplication.translate("Form", u"Editar", None))
        self.button_remover.setText(QCoreApplication.translate("Form", u"Remover", None))
        ___qtreewidgetitem = self.treeWidget.headerItem()
        ___qtreewidgetitem.setText(3, QCoreApplication.translate("Form", u"Curso", None));
        ___qtreewidgetitem.setText(2, QCoreApplication.translate("Form", u"Ano", None));
        ___qtreewidgetitem.setText(1, QCoreApplication.translate("Form", u"Turma", None));
        ___qtreewidgetitem.setText(0, QCoreApplication.translate("Form", u"ID", None));
    # retranslateUi

