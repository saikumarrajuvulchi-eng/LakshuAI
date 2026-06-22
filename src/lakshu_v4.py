import os
from datetime import datetime
import webbrowser
from urllib.parse import quote_plus
import speech_recognition as sr

def speak(text):
    os.system(f'say "{text}"')


def listen():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("\n🎤 Listening...")
        r.adjust_for_ambient_noise(source, duration=1)
        audio = r.listen(source, timeout=5, phrase_time_limit=5)
    try:
        command = r.recognize_google(audio)
        print(f"\nYou: {command}")
        return command.lower()
    except:
        return ""

print("Lakshu AI Started")

while True:
    print("Listening started")
    command = listen()
    print("Heard:", command)

    command = listen()

    print("Heard:", command)

    if not command:
        continue

    if "stop" in command or "exit" in command:

        speak("Goodbye")

        break

    elif "laksh" in command or "lakshmi" in command:

        speak("Hello Sai Kumar Raju")

    elif "time" in command:

        current_time = datetime.now().strftime("%I:%M %p")

        speak(f"The time is {current_time}")

    elif "date" in command:

        current_date = datetime.now().strftime("%d %B %Y")

        speak(f"Today is {current_date}")

    elif command.startswith("search "):

        query = command.replace(
            "search ",
            ""
        ).strip()

        speak(f"Searching {query}")

        webbrowser.open(
            "https://www.google.com/search?q="
            + quote_plus(query)
        )

    else:

        speak(command)