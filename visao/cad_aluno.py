from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QAbstractButton, QApplication, QComboBox, QDateEdit,
    QDialog, QDialogButtonBox, QFormLayout, QLabel,
    QLineEdit, QSizePolicy, QWidget)

class Ui_Dialog(object):
    def setupUi(self, Dialog):
        if not Dialog.objectName():
            Dialog.setObjectName(u"Dialog")
        Dialog.resize(362, 510)
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Preferred)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(Dialog.sizePolicy().hasHeightForWidth())
        Dialog.setSizePolicy(sizePolicy)
        self.buttonBox = QDialogButtonBox(Dialog)
        self.buttonBox.setObjectName(u"buttonBox")
        self.buttonBox.setGeometry(QRect(0, 440, 321, 32))
        self.buttonBox.setOrientation(Qt.Horizontal)
        self.buttonBox.setStandardButtons(QDialogButtonBox.Cancel|QDialogButtonBox.Save)
        self.buttonBox.setCenterButtons(False)
        self.formLayoutWidget = QWidget(Dialog)
        self.formLayoutWidget.setObjectName(u"formLayoutWidget")
        self.formLayoutWidget.setGeometry(QRect(40, 140, 281, 281))
        self.formLayout = QFormLayout(self.formLayoutWidget)
        self.formLayout.setObjectName(u"formLayout")
        self.formLayout.setContentsMargins(0, 0, 0, 0)
        self.label_nome = QLabel(self.formLayoutWidget)
        self.label_nome.setObjectName(u"label_nome")
        sizePolicy.setHeightForWidth(self.label_nome.sizePolicy().hasHeightForWidth())
        self.label_nome.setSizePolicy(sizePolicy)

        self.formLayout.setWidget(2, QFormLayout.ItemRole.LabelRole, self.label_nome)

        self.txt_nome = QLineEdit(self.formLayoutWidget)
        self.txt_nome.setObjectName(u"txt_nome")
        sizePolicy1 = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        sizePolicy1.setHorizontalStretch(0)
        sizePolicy1.setVerticalStretch(0)
        sizePolicy1.setHeightForWidth(self.txt_nome.sizePolicy().hasHeightForWidth())
        self.txt_nome.setSizePolicy(sizePolicy1)
        self.txt_nome.setPlaceholderText(u"")

        self.formLayout.setWidget(3, QFormLayout.ItemRole.SpanningRole, self.txt_nome)

        self.label_cpf = QLabel(self.formLayoutWidget)
        self.label_cpf.setObjectName(u"label_cpf")

        self.formLayout.setWidget(4, QFormLayout.ItemRole.LabelRole, self.label_cpf)

        self.txt_cpf = QLineEdit(self.formLayoutWidget)
        self.txt_cpf.setObjectName(u"txt_cpf")
        sizePolicy2 = QSizePolicy(QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Fixed)
        sizePolicy2.setHorizontalStretch(0)
        sizePolicy2.setVerticalStretch(0)
        sizePolicy2.setHeightForWidth(self.txt_cpf.sizePolicy().hasHeightForWidth())
        self.txt_cpf.setSizePolicy(sizePolicy2)
        self.txt_cpf.setPlaceholderText(u"")

        self.formLayout.setWidget(5, QFormLayout.ItemRole.SpanningRole, self.txt_cpf)

        self.label_data_nascimento = QLabel(self.formLayoutWidget)
        self.label_data_nascimento.setObjectName(u"label_data_nascimento")

        self.formLayout.setWidget(6, QFormLayout.ItemRole.LabelRole, self.label_data_nascimento)

        self.label_genero = QLabel(self.formLayoutWidget)
        self.label_genero.setObjectName(u"label_genero")

        self.formLayout.setWidget(8, QFormLayout.ItemRole.LabelRole, self.label_genero)

        self.comboBox_municipio = QComboBox(self.formLayoutWidget)
        self.comboBox_municipio.setMinimumHeight(20)
        self.comboBox_municipio.addItem("")
        self.comboBox_municipio.addItem("")
        self.comboBox_municipio.addItem("")
        self.comboBox_municipio.addItem("")
        self.comboBox_municipio.setObjectName(u"comboBox_municipio")
        self.comboBox_municipio.setModelColumn(0)

        self.formLayout.setWidget(11, QFormLayout.ItemRole.SpanningRole, self.comboBox_municipio)

        self.label_matricula = QLabel(self.formLayoutWidget)
        self.label_matricula.setObjectName(u"label_matricula")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.LabelRole, self.label_matricula)

        self.label_municipio = QLabel(self.formLayoutWidget)
        self.label_municipio.setObjectName(u"label_municipio")

        self.formLayout.setWidget(10, QFormLayout.ItemRole.LabelRole, self.label_municipio)

        self.comboBox_genero = QComboBox(self.formLayoutWidget)
        self.comboBox_genero.setMinimumHeight(20)
        self.comboBox_genero.addItem("")
        self.comboBox_genero.addItem("")
        self.comboBox_genero.setObjectName(u"comboBox_genero")
        self.comboBox_genero.setModelColumn(0)

        self.formLayout.setWidget(9, QFormLayout.ItemRole.SpanningRole, self.comboBox_genero)

        self.dateEdit_data_nascimento = QDateEdit(self.formLayoutWidget)
        self.dateEdit_data_nascimento.setObjectName(u"dateEdit_data_nascimento")
        self.dateEdit_data_nascimento.setCalendarPopup(True)
        self.dateEdit_data_nascimento.setMinimumHeight(20)

        self.formLayout.setWidget(7, QFormLayout.ItemRole.SpanningRole, self.dateEdit_data_nascimento)

        self.txt_matricula = QLineEdit(self.formLayoutWidget)
        self.txt_matricula.setObjectName(u"txt_matricula")
        self.txt_matricula.setEnabled(False)

        self.formLayout.setWidget(1, QFormLayout.ItemRole.SpanningRole, self.txt_matricula)

        self.label_img = QLabel(Dialog)
        self.label_img.setObjectName(u"label_img")
        self.label_img.setGeometry(QRect(120, 15, 120, 100))
        self.label_img.setPixmap(QPixmap(u"../../../../Downloads/graduated.png"))
        self.label_img.setScaledContents(True)

        self.retranslateUi(Dialog)
        self.buttonBox.accepted.connect(Dialog.accept)
        self.buttonBox.rejected.connect(Dialog.reject)

        self.comboBox_municipio.setCurrentIndex(-1)
        self.comboBox_genero.setCurrentIndex(-1)


        QMetaObject.connectSlotsByName(Dialog)
    # setupUi

    def retranslateUi(self, Dialog):
        Dialog.setWindowTitle(QCoreApplication.translate("Dialog", u"Dialog", None))
        self.label_nome.setText(QCoreApplication.translate("Dialog", u"<html><head/><body><p align=\"right\">Nome:</p></body></html>", None))
        self.label_cpf.setText(QCoreApplication.translate("Dialog", u"<html><head/><body><p align=\"right\">CPF:</p></body></html>", None))
        self.label_data_nascimento.setText(QCoreApplication.translate("Dialog", u"Data de Nascimento", None))
        self.label_genero.setText(QCoreApplication.translate("Dialog", u"G\u00eanero", None))
        self.comboBox_municipio.setItemText(0, QCoreApplication.translate("Dialog", u"Espig\u00e3o Alto do Igua\u00e7u", None))
        self.comboBox_municipio.setItemText(1, QCoreApplication.translate("Dialog", u"Quedas do Igua\u00e7u", None))
        self.comboBox_municipio.setItemText(2, QCoreApplication.translate("Dialog", u"S\u00e3o Jorge", None))
        self.comboBox_municipio.setItemText(3, QCoreApplication.translate("Dialog", u"Tr\u00eas Barras", None))

        self.comboBox_municipio.setCurrentText("")
        self.label_matricula.setText(QCoreApplication.translate("Dialog", u"Matr\u00edcula", None))
        self.label_municipio.setText(QCoreApplication.translate("Dialog", u"Munic\u00edpio de Resid\u00eancia", None))
        self.comboBox_genero.setItemText(0, QCoreApplication.translate("Dialog", u"Masculino", None))
        self.comboBox_genero.setItemText(1, QCoreApplication.translate("Dialog", u"Feminino", None))

        self.comboBox_genero.setCurrentText("")
        self.label_img.setText("")
    # retranslateUi

