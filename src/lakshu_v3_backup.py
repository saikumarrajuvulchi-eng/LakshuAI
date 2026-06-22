import os
import subprocess
from datetime import datetime
import webbrowser
from urllib.parse import quote_plus
import pywhatkit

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

# --------------------
# SPEAK
# --------------------

def speak(text):

    text = str(text)

    text = text.replace('"', '')
    text = text.replace("'", "")

    os.system(f'say "{text}"')

# --------------------
# AI
# --------------------

def ask_ai(question):

    if "detail" in question or "explain" in question:

        prompt = question

    else:

        prompt = f"""
Answer in maximum 2 short sentences.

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
# START
# --------------------

print("🚀 Lakshu AI V3 Started")
print("Type 'exit' to quit")

while True:

    command = input("\nYou: ").lower().strip()

    # EXIT

    if command == "exit":

        print("\nGoodbye Sai Kumar Raju!")

        speak("Goodbye Sai Kumar Raju")

        break

    # GREETING

    elif command == "hey lakshu":

        print("\nHello Sai Kumar Raju!")
        print("How can I help you today?")

        speak("Hello Sai Kumar Raju. How can I help you today?")

    # TIME

    elif "time" in command:

        current_time = datetime.now().strftime("%I:%M %p")

        print("\nTime:", current_time)

        speak(f"The time is {current_time}")

    # DATE

    elif "date" in command:

        current_date = datetime.now().strftime("%d %B %Y")

        print("\nDate:", current_date)

        speak(f"Today is {current_date}")

    # WHATSAPP WEB

    elif command == "open whatsapp web":

        speak("Opening WhatsApp Web")

        webbrowser.open(
            "https://web.whatsapp.com"
        )

    # GOOGLE SEARCH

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
         # WHO IS

    elif command.startswith("who is "):

        person = command.replace(
            "who is ",
            ""
        ).strip()

        speak(f"Showing photos of {person}")

        webbrowser.open(
            "https://www.google.com/search?tbm=isch&q="
            + quote_plus(person)
        )

    # ROUTE MAP

    elif "route" in command and "from" in command and "to" in command:

        try:

            source = command.split("from")[1].split("to")[0].strip()

            destination = command.split("to")[1].strip()

            speak(
                f"Preparing route from {source} to {destination}"
            )

            maps_url = (
                f"https://www.google.com/maps/dir/"
                f"{quote_plus(source)}/"
                f"{quote_plus(destination)}"
            )

            webbrowser.open(maps_url)

        except:

            speak(
                "Please say route from place to place"
            )

    # NEAREST SEARCH

    elif command.startswith("nearest "):

        place = command.replace(
            "nearest ",
            ""
        ).strip()

        speak(f"Searching nearest {place}")

        webbrowser.open(
            "https://www.google.com/maps/search/"
            + quote_plus(place + " near me")
        )

    # SPOTIFY SEARCH

    elif "spotify" in command:

        song = command.replace(
            "play",
            ""
        ).replace(
            "on spotify",
            ""
        ).strip()

        speak(f"Searching {song} on Spotify")

        webbrowser.open(
            "https://open.spotify.com/search/"
            + quote_plus(song)
        )

    # AMAZON MUSIC SEARCH

    elif "amazon" in command and "music" in command:

        song = command.replace(
            "play",
            ""
        ).replace(
            "on amazon prime music",
            ""
        ).replace(
            "on amazon music",
            ""
        ).strip()

        speak(f"Searching {song} on Amazon Music")

        webbrowser.open(
            "https://music.amazon.in/search/"
            + quote_plus(song)
        )

    # YOUTUBE PLAY

    elif command.startswith("play "):

        song = command.replace(
            "play ",
            ""
        ).strip()

        speak(f"Playing {song}")

        pywhatkit.playonyt(song)

    # DYNAMIC APP OPENING

    elif command.startswith("open "):

        query = command.replace(
            "open ",
            ""
        ).strip()

        websites = {
            "youtube": "https://youtube.com",
            "github": "https://github.com",
            "chatgpt": "https://chatgpt.com"
        }

        if query in websites:

            speak(f"Opening {query}")

            webbrowser.open(
                websites[query]
            )

        else:

            app_name = query.title()

            try:

                subprocess.run([
                    "open",
                    "-a",
                    app_name
                ])

                speak(f"Opening {app_name}")

            except:

                speak("App not found")

    # AI MODE

    else:

        ask_ai(command)