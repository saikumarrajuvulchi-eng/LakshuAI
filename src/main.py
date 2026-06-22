import os
import subprocess
import webbrowser
from urllib.parse import quote_plus
import pywhatkit
from datetime import datetime

def speak(text):
    os.system(f'say "{text}"')

# --------------------
# APP SEARCH
# --------------------

search_paths = [
    "/Applications",
    os.path.expanduser("~/Applications")
]

apps = []

for path in search_paths:
    if os.path.exists(path):
        apps.extend([
            f[:-4]
            for f in os.listdir(path)
            if f.endswith(".app")
        ])

command = input("You: ").lower().strip()

# --------------------
# OPEN FOLDERS
# --------------------

if command == "open downloads":

    speak("Opening Downloads")

    subprocess.run([
        "open",
        os.path.expanduser("~/Downloads")
    ])

elif command == "open desktop":

    speak("Opening Desktop")

    subprocess.run([
        "open",
        os.path.expanduser("~/Desktop")
    ])

elif command == "open documents":

    speak("Opening Documents")

    subprocess.run([
        "open",
        os.path.expanduser("~/Documents")
    ])

# --------------------
# YOUTUBE PLAY
# --------------------

elif "youtube" in command and "play" in command:

    song = command.split("play", 1)[1].strip()

    print(f"Playing {song}")

    speak(f"Playing {song}")

    pywhatkit.playonyt(song)

# --------------------
# SIMPLE PLAY COMMAND
# --------------------

elif command.startswith("play "):

    song = command.replace("play ", "").strip()

    print(f"Playing {song}")

    speak(f"Playing {song}")

    pywhatkit.playonyt(song)

# --------------------
# GOOGLE SEARCH
# --------------------

elif command.startswith("search "):

    query = command.replace(
        "search ",
        ""
    ).strip()

    speak(f"Searching for {query}")

    webbrowser.open(
        "https://www.google.com/search?q="
        + quote_plus(query)
    )

# --------------------
# OPEN WEBSITE
# --------------------
# --------------------
# WHATSAPP WEB
# --------------------

elif command == "open whatsapp web":

    speak("Opening WhatsApp Web")

    webbrowser.open(
        "https://web.whatsapp.com"
    )

elif command.startswith("open website "):

    site = command.replace(
        "open website ",
        ""
    ).strip()

    speak(f"Opening {site}")

    webbrowser.open(
        f"https://{site}"
    )

# --------------------
# OPEN APPS OR COMMON SITES
# --------------------

elif command.startswith("open "):

    query = command.replace(
        "open ",
        ""
    ).strip()

    websites = {
        "youtube": "https://youtube.com",
        "github": "https://github.com",
        "gmail": "https://mail.google.com",
        "chatgpt": "https://chatgpt.com",
        "instagram": "https://instagram.com",
        "facebook": "https://facebook.com",
        "linkedin": "https://linkedin.com",
        "hotstar": "https://www.hotstar.com"
    }

    if query in websites:

        speak(f"Opening {query}")

        webbrowser.open(
            websites[query]
        )

    else:

        found = None

        for app in apps:

            if query in app.lower():

                found = app
                break

        if found:

            print(f"Opening {found}")

            speak(f"Opening {found}")

            subprocess.run([
                "open",
                "-a",
                found
            ])

        else:

            print("App not found")

            speak("App not found")

def ask_ai(question):

    if "detail" in question or "explain" in question:

        prompt = question

    else:

        prompt = f"""
Give a short answer in 2-3 lines.

Question:
{question}
"""

    result = subprocess.run(
        ["ollama", "run", "llama3.2", prompt],
        capture_output=True,
        text=True
    )

    answer = result.stdout.strip()

    print("\nLakshu AI:")
    print(answer)


    if len(answer) < 400:
        speak(answer)
    else:
        speak("The answer is too long. Please read it on the screen.")
        

# --------------------
# GREETING
# --------------------

if command == "hey lakshu":

    print("\nHello Sai Kumar Raju!")
    print("How can I help you today?")

    speak("Hello Sai Kumar Raju. How can I help you today?")
    # --------------------
# TIME
# --------------------

elif "time" in command:

    current_time = datetime.now().strftime("%I:%M %p")

    print(current_time)

    speak(f"The time is {current_time}")
# --------------------
# DATE
# --------------------

elif "date" in command:

    current_date = datetime.now().strftime("%d %B %Y")

    print(current_date)

    speak(f"Today is {current_date}")
# --------------------
# UNKNOWN COMMAND
# --------------------
