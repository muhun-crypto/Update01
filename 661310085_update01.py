def getMayaMainWindow():
    ptr = omui.MQtUtil.mainWindow()
    return wrapInstance(int(ptr), QtWidgets.QWidget)

class WhackAMoleUI(QtWidgets.QDialog):
    def __init__(self, parent=None):
        super().__init__(parent or getMayaMainWindow())
        self.setWindowTitle("Whack-a-Mole")
        self.setFixedSize(260, 260)
        self.setStyleSheet("""
            QDialog {
                background-color: #453330;
                color: #B9A9A2;
                font-family: 'Segoe UI';
                font-size: 12pt;
            }
            QPushButton {
                background-color: #684A3B;
                color: white;
                border: 1px solid #B48D79;
                border-radius: 6px;
                padding: 6px;
            }
            QPushButton:hover {
                background-color: #C27751;
                border: 2px solid #C27751;
            }
            QPushButton:pressed {
                background-color: #3366cc;
            }
            QLabel {
                font-weight: bold;
                font-size: 13pt;
                color: #EBD7C0;
            }
        """)

        main_layout = QtWidgets.QVBoxLayout(self)
        main_layout.setSpacing(10)
        main_layout.setAlignment(QtCore.Qt.AlignCenter)

        self.image_label = QtWidgets.QLabel()
        self.image_label.setAlignment(QtCore.Qt.AlignCenter)
        main_layout.addWidget(self.image_label)

        image_path = r"C:\Users\Muhun\Documents\maya\projects\images\UI_pic.png"

        if os.path.exists(image_path):
            pixmap = QtGui.QPixmap(image_path)
            if not pixmap.isNull():
                scaled = pixmap.scaled(200, 200, QtCore.Qt.KeepAspectRatio, QtCore.Qt.SmoothTransformation)
                self.image_label.setPixmap(scaled)
            else:
                self.image_label.setText("error")
        else:
            self.image_label.setText("error")

        button_layout = QtWidgets.QHBoxLayout()
        main_layout.addLayout(button_layout)

        self.start_btn = QtWidgets.QPushButton("Start")
        button_layout.addWidget(self.start_btn)

        self.close_btn = QtWidgets.QPushButton("Close")
        self.close_btn.clicked.connect(self.close)
        button_layout.addWidget(self.close_btn)

def showWhackAMoleUI():
    for w in QtWidgets.QApplication.topLevelWidgets():
        if isinstance(w, WhackAMoleUI):
            w.close()
    ui = WhackAMoleUI(getMayaMainWindow())
    ui.show()
    return ui

showWhackAMoleUI()