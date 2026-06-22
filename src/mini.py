import os
from datetime import datetime
import webbrowser
from urllib.parse import quote_plus

def speak(text):
    os.system(f'say "{text}"')

print("Lakshu AI Started")

while True:
    command = input("You: ").lower()

    if command == "exit":
        break

    elif command == "maps":

        speak("Opening Maps")

        webbrowser.open("https://maps.google.com")

    elif command == "hey lakshu":

        speak("Hello Sai Kumar Raju")

    elif "time" in command:

        speak(
            "The current time is "
            + datetime.now().strftime("%I:%M %p")
        )

    elif "date" in command:

        speak(
            "Today's date is "
            + datetime.now().strftime("%d %B %Y")
        )

    elif command.startswith("search "):

        query = command.replace(
            "search ",
            ""
        ).strip()

        speak("Searching " + query)

        webbrowser.open(
            "https://www.google.com/search?q=" + query
        )

    elif command.startswith("route "):

        place = command.replace(
            "route ",
            ""
        ).strip()

        speak("Opening route")

        webbrowser.open(
            "https://www.google.com/maps/search/" + place
        )

    else:

        speak(command)