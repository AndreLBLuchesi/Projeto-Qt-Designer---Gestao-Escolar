# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'tela_cad_turma.ui'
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
from PySide6.QtWidgets import (QApplication, QComboBox, QLabel, QLineEdit,
    QPushButton, QSizePolicy, QWidget)

class Ui_Form(object):
    def setupUi(self, Form):
        if not Form.objectName():
            Form.setObjectName(u"Form")
        Form.resize(441, 326)
        self.label_titulo = QLabel(Form)
        self.label_titulo.setObjectName(u"label_titulo")
        self.label_titulo.setGeometry(QRect(120, 20, 221, 21))
        self.label_id = QLabel(Form)
        self.label_id.setObjectName(u"label_id")
        self.label_id.setGeometry(QRect(16, 100, 61, 20))
        self.label_nome = QLabel(Form)
        self.label_nome.setObjectName(u"label_nome")
        self.label_nome.setGeometry(QRect(20, 140, 61, 20))
        self.label_ano = QLabel(Form)
        self.label_ano.setObjectName(u"label_ano")
        self.label_ano.setGeometry(QRect(20, 180, 61, 20))
        self.label_curso = QLabel(Form)
        self.label_curso.setObjectName(u"label_curso")
        self.label_curso.setGeometry(QRect(20, 220, 61, 20))
        self.lineEdit_id = QLineEdit(Form)
        self.lineEdit_id.setObjectName(u"lineEdit_id")
        self.lineEdit_id.setGeometry(QRect(90, 100, 301, 20))
        self.lineEdit_nome = QLineEdit(Form)
        self.lineEdit_nome.setObjectName(u"lineEdit_nome")
        self.lineEdit_nome.setGeometry(QRect(90, 140, 301, 20))
        self.lineEdit_ano = QLineEdit(Form)
        self.lineEdit_ano.setObjectName(u"lineEdit_ano")
        self.lineEdit_ano.setGeometry(QRect(90, 180, 301, 20))
        self.comboBox_curso = QComboBox(Form)
        self.comboBox_curso.addItem("")
        self.comboBox_curso.addItem("")
        self.comboBox_curso.addItem("")
        self.comboBox_curso.setObjectName(u"comboBox_curso")
        self.comboBox_curso.setGeometry(QRect(90, 220, 301, 22))
        self.button_salvar = QPushButton(Form)
        self.button_salvar.setObjectName(u"button_salvar")
        self.button_salvar.setGeometry(QRect(320, 280, 75, 23))
        self.button_cancelar = QPushButton(Form)
        self.button_cancelar.setObjectName(u"button_cancelar")
        self.button_cancelar.setGeometry(QRect(240, 280, 75, 23))

        self.retranslateUi(Form)

        QMetaObject.connectSlotsByName(Form)
    # setupUi

    def retranslateUi(self, Form):
        Form.setWindowTitle(QCoreApplication.translate("Form", u"Form", None))
        self.label_titulo.setText(QCoreApplication.translate("Form", u"<html><head/><body><p align=\"center\"><span style=\" font-size:14pt; font-weight:600; color:#ff55ff;\">Cadastro de Turma</span></p></body></html>", None))
        self.label_id.setText(QCoreApplication.translate("Form", u"<html><head/><body><p align=\"right\"><span style=\" font-weight:600;\">ID:</span></p></body></html>", None))
        self.label_nome.setText(QCoreApplication.translate("Form", u"<html><head/><body><p align=\"right\"><span style=\" font-weight:600;\">Nome:</span></p></body></html>", None))
        self.label_ano.setText(QCoreApplication.translate("Form", u"<html><head/><body><p align=\"right\"><span style=\" font-weight:600;\">Ano:</span></p></body></html>", None))
        self.label_curso.setText(QCoreApplication.translate("Form", u"<html><head/><body><p align=\"right\"><span style=\" font-weight:600;\">Curso:</span></p></body></html>", None))
        self.comboBox_curso.setItemText(0, QCoreApplication.translate("Form", u"Selecione um curso", None))
        self.comboBox_curso.setItemText(1, QCoreApplication.translate("Form", u"Inform\u00e1tica", None))
        self.comboBox_curso.setItemText(2, QCoreApplication.translate("Form", u"Meio Ambiente", None))

        self.button_salvar.setText(QCoreApplication.translate("Form", u"Salvar", None))
        self.button_cancelar.setText(QCoreApplication.translate("Form", u"Cancelar", None))
    # retranslateUi

