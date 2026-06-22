import os
import webbrowser
from datetime import datetime
from urllib.parse import quote_plus
import speech_recognition as sr

def speak(text):
    os.system(f'say "{text}"')

def listen():
    r = sr.Recognizer()

    with sr.Microphone() as source:

        print("🎤 Listening...")

        audio = r.listen(
            source,
            timeout=5,
            phrase_time_limit=5
        )

    try:

        text = r.recognize_google(audio)

        print("You:", text)

        return text.lower()

    except Exception as e:

        print("Error:", e)

        return ""


print("🚀 Lakshu AI V5 Started")

while True:

    print("\n🎤 Waiting for wake word...")

    wake = listen()

    if not wake:
        continue

    print("Wake:", wake)

    if (
        "laksh" in wake
        or "lakshmi" in wake
        or "lakshu" in wake
        or "laxmi" in wake
    ):

        speak(
            "Hello Sai Kumar Raju. How can I help you today?"
        )

        os.system(
            """osascript -e 'display notification "How can I help you today?" with title "Lakshu AI"'"""
        )

        print("\n🎤 Listening for command...")

        command = listen()

        if not command:
            continue

        print("Command:", command)

        if any(word in command for word in [
            "stop",
            "quit",
            "exit",
            "bye",
            "goodbye"
        ]):

            speak("Goodbye Sai Kumar Raju")

            break

        elif "time" in command:

            current_time = datetime.now().strftime("%I:%M %p")

            speak(
                f"The time is {current_time}"
            )

        elif "date" in command:

            current_date = datetime.now().strftime("%d %B %Y")

            speak(
                f"Today is {current_date}"
            )

        elif command.startswith("search "):

            query = command.replace(
                "search ",
                ""
            ).strip()

            speak(
                f"Searching {query}"
            )

            webbrowser.open(
                "https://www.google.com/search?q="
                + quote_plus(query)
            )

        elif "safari" in command:

            speak("Opening Safari")

            os.system(
                "open -a Safari"
            )

        elif "chrome" in command:

            speak("Opening Chrome")

            os.system(
                "open -a 'Google Chrome'"
            )

        else:

            speak(
                "Sorry, I did not understand the command"
            )

