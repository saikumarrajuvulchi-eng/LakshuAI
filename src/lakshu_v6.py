import sys
import platform
from pynput import keyboard
import os
import webbrowser
import subprocess
from datetime import datetime
from urllib.parse import quote_plus
import speech_recognition as sr
import threading
import pywhatkit

from PySide6.QtWidgets import (
    QApplication,
    QWidget,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QLineEdit
)

from PySide6.QtGui import QPixmap
from urllib.parse import quote_plus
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
        self.response_label = QLabel("")

        self.response_label.setStyleSheet("""
    color: white;
    font-size: 14px;
    background: transparent;
    border: none;
""")

        self.response_label.hide()

        # INPUT

        self.input_box = QLineEdit()

        self.input_box.setPlaceholderText(
            "Type to Lakshu AI..."
        )

        self.input_box.hide()
        self.input_box.returnPressed.connect(
    self.process_command
)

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
        self.send_btn.clicked.connect(
            self.process_command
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
        layout.addWidget(
    self.response_label
)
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

    def speak(self, text):
        os.system(
            f'say "{text}"'
        )

    def ask_ollama(self, question):
        try:
            result = subprocess.run(
                [
                    "ollama",
                    "run",
                    "llama3.2:latest",
                    question
                ],
                capture_output=True,
                text=True
            )
            return result.stdout.strip()
        except Exception as e:
            return f"Error: {e}"

    def start_voice(self):
        threading.Thread(
            target=self.listen_voice,
            daemon=True
        ).start()

    def listen_voice(self):
        recognizer = sr.Recognizer()

        try:
            with sr.Microphone() as source:
                print("Listening...")

                recognizer.adjust_for_ambient_noise(
                    source,
                    duration=0.5
                )

                audio = recognizer.listen(
                    source,
                    timeout=5
                )

                command = recognizer.recognize_google(
                    audio
                ).lower()

                print("You said:", command)

                self.input_box.setText(command)

            self.process_command()

        except Exception as e:
            print("Voice Error:", e)

    def process_command(self):
        command = self.input_box.text().lower().strip()

        if not command:
            return

        print("Command:", command)
        self.input_box.clear()

        if command == "time":
            current_time = datetime.now().strftime("%I:%M %p")
            self.speak(f"The time is {current_time}")
            self.label.setText(f"The time is {current_time}")
            self.label.show()
        elif command == "date":
            current_date = datetime.now().strftime("%d %B %Y")
            self.speak(f"Today is {current_date}")
            self.label.setText(f"Today is {current_date}")
            self.label.show()
        elif command.startswith("search "):
            query = command.replace("search ", "")
            webbrowser.open("https://www.google.com/search?q=" + quote_plus(query))
            self.label.setText(f"Searching {query}")
            self.label.show()
        elif command.startswith("who is "):
            person = command.replace("who is ", "")
            webbrowser.open("https://www.google.com/search?q=" + quote_plus(person))
            self.label.setText(f"Who is {person}")
            self.label.show()
        elif "nearest" in command:
            place = command.replace("nearest", "").strip()
            webbrowser.open(f"https://www.google.com/maps/search/{quote_plus(place)}")
            self.label.setText(f"Finding {place}")
            self.label.show()
        elif command.startswith("route "):
            route = command.replace("route ", "")
            webbrowser.open(f"https://www.google.com/maps/search/{quote_plus(route)}")
            self.label.setText("Opening Route")
            self.label.show()
        elif command.startswith("youtube "):
            song = command.replace("youtube ", "")
            webbrowser.open(f"https://www.youtube.com/results?search_query={quote_plus(song)}")
            self.label.setText(f"Playing {song}")
            self.label.show()
        elif "on spotify" in command:
            song = command.replace("play", "").replace("on spotify", "").strip()
            webbrowser.open(
                f"https://open.spotify.com/search/{quote_plus(song)}"
            )
            self.label.setText(f"Playing {song} on Spotify")
            self.label.show()
        elif "on amazon music" in command:
            song = command.replace("play", "").replace("on amazon prime music", "").strip()
            webbrowser.open(
                f"https://music.amazon.in/search/{quote_plus(song)}"
            )
            self.label.setText(f"Playing {song} on Amazon Music")
            self.label.show()
        elif command.startswith("play "):
            import pywhatkit
            song = command.replace("play ", "").strip()
            pywhatkit.playonyt(song)
            self.label.setText(f"Playing {song}")
            self.label.show()
        elif command == "downloads":
            os.system("open ~/Downloads")
            self.label.setText("Opening Downloads")
            self.label.show()
        elif command == "documents":
            os.system("open ~/Documents")
            self.label.setText("Opening Documents")
            self.label.show()
        elif command == "desktop":
            os.system("open ~/Desktop")
            self.label.setText("Opening Desktop")
            self.label.show()
        elif command == "open whatsapp":
            result = subprocess.run(
                ["open", "-a", "WhatsApp"],
                capture_output=True,
                text=True
            )
            if result.returncode != 0:
                webbrowser.open("https://web.whatsapp.com")
            self.label.setText("Opening WhatsApp")
            self.label.show()
        elif command.startswith("open "):
            item = command.replace("open ", "").strip()

            websites = {
                "netflix": "https://www.netflix.com",
                "github": "https://github.com",
                "chatgpt": "https://chatgpt.com",
                "gmail": "https://googlegemini.com",
                "youtube": "https://youtube.com",
                "spotify": "https://open.spotify.com",
                "amazon": "https://amazon.in",
                "hotstar": "https://www.jiohotstar.com",
                "instagram": "https://instagram.com",
                "facebook": "https://flipkart.com",
                "linkedin": "https://linkedin.com",
                "reddit": "https://reddit.com"
            }

            if item in websites:
                webbrowser.open(websites[item])
            else:
                os.system(f'open -a "{item}"')

            self.label.setText(f"Opening {item}")
            self.label.show()
        else:
            answer = self.ask_ollama(command)
            print("\nAI Answer:\n")
            print(answer)


app = QApplication(sys.argv)

window = LakshuAI()

window.show()

sys.exit(app.exec())