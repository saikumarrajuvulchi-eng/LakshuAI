import os
from datetime import datetime
import webbrowser
from urllib.parse import quote_plus

def speak(text):

    os.system(f'say "{text}"')

print("Lakshu AI Started")

while True:

    command = input("\nYou: ").lower().strip()

    if command == "exit":

        speak("Goodbye")

        break

    elif command == "hey lakshu":

        speak("Hello Sai Kumar Raju")

    elif "time" in command:

        current_time = datetime.now().strftime("%I:%M %p")

        print(current_time)

        speak(f"The time is {current_time}")

    elif "date" in command:

        current_date = datetime.now().strftime("%d %B %Y")

        print(current_date)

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

        print(command)