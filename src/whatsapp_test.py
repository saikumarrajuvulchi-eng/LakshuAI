import subprocess
import time
import pyautogui

contact = input("Contact Name: ")

# Open WhatsApp
subprocess.run(["open", "-a", "WhatsApp"])

time.sleep(5)

# Open search
pyautogui.hotkey("command", "f")

time.sleep(1)

# Clear search box
pyautogui.hotkey("command", "a")

time.sleep(0.5)

pyautogui.press("backspace")

time.sleep(0.5)

# Type contact once
pyautogui.write(contact)

time.sleep(2)

# Select first result
pyautogui.press("down")

time.sleep(1)

pyautogui.press("enter")

print("Contact opened")