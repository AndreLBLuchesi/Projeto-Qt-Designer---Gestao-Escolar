 
from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QHBoxLayout, QLayout, QMainWindow,
    QMenuBar, QPushButton, QSizePolicy, QStatusBar,
    QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow:QMainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(615, 483)
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(80)
        sizePolicy.setHeightForWidth(MainWindow.sizePolicy().hasHeightForWidth())
        MainWindow.setSizePolicy(sizePolicy)
        MainWindow.setMinimumSize(QSize(0, 80))
        palette = QPalette()
        brush = QBrush(QColor(198, 205, 245, 255))
        brush.setStyle(Qt.BrushStyle.SolidPattern)
        palette.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.Button, brush)
        palette.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.Button, brush)
        palette.setBrush(QPalette.ColorGroup.Disabled, QPalette.ColorRole.Button, brush)
        MainWindow.setPalette(palette)
        MainWindow.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        MainWindow.setMouseTracking(False)
        MainWindow.setLayoutDirection(Qt.LeftToRight)
        MainWindow.setAutoFillBackground(False)
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.horizontalLayoutWidget = QWidget(self.centralwidget)
        self.horizontalLayoutWidget.setObjectName(u"horizontalLayoutWidget")
        self.horizontalLayoutWidget.setGeometry(QRect(30, 150, 551, 161))
        self.horizontalLayout = QHBoxLayout(self.horizontalLayoutWidget)
        self.horizontalLayout.setSpacing(20)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.horizontalLayout.setSizeConstraint(QLayout.SetDefaultConstraint)
        self.horizontalLayout.setContentsMargins(0, 0, 0, 0)
        self.button_alunos = QPushButton(self.horizontalLayoutWidget)
        self.button_alunos.setObjectName(u"button_alunos")
        sizePolicy1 = QSizePolicy(QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Fixed)
        sizePolicy1.setHorizontalStretch(0)
        sizePolicy1.setVerticalStretch(80)
        sizePolicy1.setHeightForWidth(self.button_alunos.sizePolicy().hasHeightForWidth())
        self.button_alunos.setSizePolicy(sizePolicy1)
        self.button_alunos.setMinimumSize(QSize(0, 80))
        palette1 = QPalette()
        brush1 = QBrush(QColor(133, 139, 225, 255))
        brush1.setStyle(Qt.BrushStyle.SolidPattern)
        palette1.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.Button, brush1)
        palette1.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.Button, brush1)
        palette1.setBrush(QPalette.ColorGroup.Disabled, QPalette.ColorRole.Button, brush1)
        self.button_alunos.setPalette(palette1)
        font = QFont()
        font.setFamilies([u"Century Gothic"])
        font.setPointSize(10)
        font.setBold(True)
        font.setStrikeOut(False)
        font.setKerning(True)
        font.setStyleStrategy(QFont.PreferDefault)
        self.button_alunos.setFont(font)
        self.button_alunos.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        icon = QIcon()
        icon.addFile(u"visao/img/student.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.button_alunos.setIcon(icon)
        self.button_alunos.setIconSize(QSize(32, 32))
        self.button_alunos.setAutoDefault(False)
        self.button_alunos.setFlat(False)

        self.horizontalLayout.addWidget(self.button_alunos)

        self.button_turmas = QPushButton(self.horizontalLayoutWidget)
        self.button_turmas.setObjectName(u"button_turmas")
        self.button_turmas.setMinimumSize(QSize(0, 80))
        palette2 = QPalette()
        palette2.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.Button, brush1)
        palette2.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.Button, brush1)
        palette2.setBrush(QPalette.ColorGroup.Disabled, QPalette.ColorRole.Button, brush1)
        self.button_turmas.setPalette(palette2)
        self.button_turmas.setFont(font)
        self.button_turmas.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        icon1 = QIcon()
        icon1.addFile(u"visao/img/training.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.button_turmas.setIcon(icon1)
        self.button_turmas.setIconSize(QSize(32, 32))
        self.button_turmas.setAutoDefault(False)
        self.button_turmas.setFlat(False)

        self.horizontalLayout.addWidget(self.button_turmas)

        self.button_cursos = QPushButton(self.horizontalLayoutWidget)
        self.button_cursos.setObjectName(u"button_cursos")
        self.button_cursos.setMinimumSize(QSize(0, 80))
        palette3 = QPalette()
        palette3.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.Button, brush1)
        palette3.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.Button, brush1)
        palette3.setBrush(QPalette.ColorGroup.Disabled, QPalette.ColorRole.Button, brush1)
        self.button_cursos.setPalette(palette3)
        self.button_cursos.setFont(font)
        self.button_cursos.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        icon2 = QIcon()
        icon2.addFile(u"visao/img/scholarship.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.button_cursos.setIcon(icon2)
        self.button_cursos.setIconSize(QSize(32, 32))
        self.button_cursos.setAutoDefault(False)
        self.button_cursos.setFlat(False)

        self.horizontalLayout.addWidget(self.button_cursos)

        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(MainWindow)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 615, 21))
        
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.retranslateUi(MainWindow)

        self.button_alunos.setDefault(False)
        self.button_turmas.setDefault(False)
        self.button_cursos.setDefault(False)


        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.button_alunos.setText(QCoreApplication.translate("MainWindow", u"Alunos", None))
        self.button_turmas.setText(QCoreApplication.translate("MainWindow", u"Turmas", None))
        self.button_cursos.setText(QCoreApplication.translate("MainWindow", u"Cursos", None))
    # retranslateUi

