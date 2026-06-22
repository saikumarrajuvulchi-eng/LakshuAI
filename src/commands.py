import os

def execute(command):

    command = command.lower()

    if "chrome" in command:
        os.system('open -a "Google Chrome"')

    elif "whatsapp" in command:
        os.system('open -a "WhatsApp"')

    elif "vscode" in command:
        os.system('open -a "Visual Studio Code"')

    else:
        print("Command not found")