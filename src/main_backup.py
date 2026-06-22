import os
import subprocess

def speak(text):
    os.system(f'say "{text}"')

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

command = input("You: ").lower()

if command.startswith("open "):

    query = command.replace("open ", "").strip()

    found = None

    for app in apps:
        if query.lower() in app.lower():
            found = app
            break

    if found:
        print(f"Opening {found}")
        speak(f"Opening {found}")
        subprocess.run(["open", "-a", found])

    else:
        print("App not found")
        speak("App not found")