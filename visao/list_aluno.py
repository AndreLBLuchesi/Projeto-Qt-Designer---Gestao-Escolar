# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'list_aluno.ui'
##
## Created by: Qt User Interface Compiler version 6.9.1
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
from PySide6.QtWidgets import (QApplication, QHBoxLayout, QHeaderView, QLabel,
    QPushButton, QSizePolicy, QTreeWidget, QTreeWidgetItem,
    QWidget)

class Ui_Form(object):
    def setupUi(self, Form):
        if not Form.objectName():
            Form.setObjectName(u"Form")
        Form.resize(545, 448)
        self.horizontalLayoutWidget = QWidget(Form)
        self.horizontalLayoutWidget.setObjectName(u"horizontalLayoutWidget")
        self.horizontalLayoutWidget.setGeometry(QRect(190, 80, 331, 41))
        self.horizontalLayout = QHBoxLayout(self.horizontalLayoutWidget)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.horizontalLayout.setContentsMargins(0, 0, 0, 0)
        self.pushButton_adicionar = QPushButton(self.horizontalLayoutWidget)
        self.pushButton_adicionar.setObjectName(u"pushButton_adicionar")

        self.horizontalLayout.addWidget(self.pushButton_adicionar)

        self.pushButton_editar = QPushButton(self.horizontalLayoutWidget)
        self.pushButton_editar.setObjectName(u"pushButton_editar")

        self.horizontalLayout.addWidget(self.pushButton_editar)

        self.pushButton_remover = QPushButton(self.horizontalLayoutWidget)
        self.pushButton_remover.setObjectName(u"pushButton_remover")

        self.horizontalLayout.addWidget(self.pushButton_remover)

        self.horizontalLayoutWidget_2 = QWidget(Form)
        self.horizontalLayoutWidget_2.setObjectName(u"horizontalLayoutWidget_2")
        self.horizontalLayoutWidget_2.setGeometry(QRect(20, 120, 501, 311))
        self.horizontalLayout_2 = QHBoxLayout(self.horizontalLayoutWidget_2)
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.horizontalLayout_2.setContentsMargins(0, 0, 0, 0)
        self.tabela = QTreeWidget(self.horizontalLayoutWidget_2)
        self.tabela.setObjectName(u"tabela")

        self.horizontalLayout_2.addWidget(self.tabela)

        self.label_titulo = QLabel(Form)
        self.label_titulo.setObjectName(u"label_titulo")
        self.label_titulo.setGeometry(QRect(120, 27, 291, 31))

        self.retranslateUi(Form)

        QMetaObject.connectSlotsByName(Form)
    # setupUi

    def retranslateUi(self, Form):
        Form.setWindowTitle(QCoreApplication.translate("Form", u"Form", None))
        self.pushButton_adicionar.setText(QCoreApplication.translate("Form", u"Adicionar", None))
        self.pushButton_editar.setText(QCoreApplication.translate("Form", u"Editar", None))
        self.pushButton_remover.setText(QCoreApplication.translate("Form", u"Remover", None))
        ___qtreewidgetitem = self.tabela.headerItem()
        ___qtreewidgetitem.setText(5, QCoreApplication.translate("Form", u"Munic\u00edpio", None));
        ___qtreewidgetitem.setText(4, QCoreApplication.translate("Form", u"Data de Nascimento", None));
        ___qtreewidgetitem.setText(3, QCoreApplication.translate("Form", u"G\u00eanero", None));
        ___qtreewidgetitem.setText(2, QCoreApplication.translate("Form", u"CPF", None));
        ___qtreewidgetitem.setText(1, QCoreApplication.translate("Form", u"Nome", None));
        ___qtreewidgetitem.setText(0, QCoreApplication.translate("Form", u"Matr\u00edcula", None));
        self.label_titulo.setText(QCoreApplication.translate("Form", u"<html><head/><body><p align=\"center\"><span style=\" font-size:14pt; font-weight:600; color:#384d7f;\">Lista de Alunos</span></p></body></html>", None))
    # retranslateUi

