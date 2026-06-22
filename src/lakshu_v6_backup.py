import sys

from PySide6.QtWidgets import (
    QApplication,
    QWidget,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QLineEdit
)

from PySide6.QtGui import QPixmap

from PySide6.QtCore import Qt


class LakshuAI(QWidget):

    def __init__(self):
        super().__init__()

        self.typing_mode = False

        self.setup_ui()

    def setup_ui(self):

        self.setFixedSize(320, 53)

        self.setWindowFlags(
            Qt.FramelessWindowHint |
            Qt.WindowStaysOnTopHint
        )

        self.setStyleSheet("""
            QWidget {
                background: qlineargradient(
                    x1:0, y1:0,
                    x2:1, y2:0,
                    stop:0 #2b0f7f,
                    stop:0.5 #3f2bcb,
                    stop:1 #122a9e
                );

                border-radius: 39px;
                border: 1px solid rgba(180,140,255,180);
            }

            QLabel {
                color: white;
                font-size: 16px;
                font-weight: 600;
                background: transparent;
                border: none;
            }

            QLineEdit {
                background: transparent;
                border: none;
                color: white;
                font-size: 16px;
                padding-left: 4px;
            }

            QPushButton {
                background: transparent;
                border: none;
                color: white;
                font-size: 22px;
            }

            QPushButton:hover {
                color: #dddddd;
            }
        """)

        self.move(30, 25)

        layout = QHBoxLayout()

        layout.setContentsMargins(
            16,
            8,
            16,
            8
        )

        layout.setSpacing(8)

        # LOGO

        self.logo = QLabel()

        pixmap = QPixmap(
            "assets/logo.jpeg"
        )

        self.logo.setPixmap(
            pixmap.scaled(
                42,
                42,
                Qt.KeepAspectRatio,
                Qt.SmoothTransformation
            )
        )

        # LISTENING LABEL

        self.label = QLabel(
            "Listening..."
        )

        # INPUT

        self.input_box = QLineEdit()

        self.input_box.setPlaceholderText(
            "Type to Lakshu AI..."
        )

        self.input_box.hide()

        # TOGGLE BUTTON

        self.type_btn = QPushButton(
            "💬"
        )

        self.type_btn.clicked.connect(
            self.toggle_keyboard
        )

        # SEND

        self.send_btn = QPushButton(
            "➤"
        )

        self.send_btn.hide()

        # CLOSE

        self.close_btn = QPushButton(
            "✕"
        )

        self.close_btn.clicked.connect(
            self.close
        )

        layout.addWidget(
            self.logo
        )

        layout.addWidget(
            self.label,
            stretch=1
        )

        layout.addWidget(
            self.input_box,
            stretch=1
        )

        layout.addWidget(
            self.type_btn
        )

        layout.addWidget(
            self.send_btn
        )

        layout.addWidget(
            self.close_btn
        )

        self.setLayout(layout)

    def toggle_keyboard(self):

        if self.typing_mode:

            self.input_box.hide()

            self.send_btn.hide()

            self.label.show()

            self.type_btn.setText(
                "💬"
            )

            self.typing_mode = False

        else:

            self.label.hide()

            self.input_box.show()

            self.send_btn.show()

            self.input_box.setFocus()

            self.type_btn.setText(
                "🎙️"
            )

            self.typing_mode = True


app = QApplication(sys.argv)

window = LakshuAI()

window.show()

sys.exit(app.exec())