import os
import subprocess
from datetime import datetime
import webbrowser
from urllib.parse import quote_plus
import pywhatkit

def speak(text):
    os.system(f'say "{text}"')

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

print("🚀 Lakshu AI Started")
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

    # PLAY SONG

    elif command.startswith("play "):

        song = command.replace(
            "play ",
            ""
        ).strip()

        speak(f"Playing {song}")

        pywhatkit.playonyt(song)

    # OPEN CHROME

    elif command == "open chrome":

        speak("Opening Chrome")

        subprocess.run([
            "open",
            "-a",
            "Google Chrome"
        ])

    # OPEN YOUTUBE

    elif command == "open youtube":

        speak("Opening YouTube")

        webbrowser.open(
            "https://youtube.com"
        )

    # OPEN CHATGPT

    elif command == "open chatgpt":

        speak("Opening ChatGPT")

        webbrowser.open(
            "https://chatgpt.com"
        )

    # OPEN GITHUB

    elif command == "open github":

        speak("Opening GitHub")

        webbrowser.open(
            "https://github.com"
        )

    # WHO IS

    elif command.startswith("who is "):

        person = command.replace(
            "who is ",
            ""
        ).strip()

        speak(f"Searching for {person}")

        image_url = (
            "https://www.google.com/search?tbm=isch&q="
            + quote_plus(person)
        )

        webbrowser.open(image_url)

        ask_ai(
            f"Who is {person}? Give a short answer in 2 sentences."
        )

    # ROUTE MAP

    elif "route map" in command and "from" in command:

        try:

            destination = command.split("for")[1].split("from")[0].strip()

            source = command.split("from")[1].strip()

            speak(
                f"Preparing route map from {source} to {destination}"
            )

            maps_url = (
                f"https://www.google.com/maps/dir/"
                f"{quote_plus(source)}/"
                f"{quote_plus(destination)}"
            )

            webbrowser.open(maps_url)

        except:

            speak("Please use route map command correctly")

    # AI MODE

    else:

        ask_ai(command)