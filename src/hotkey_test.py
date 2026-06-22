from pynput import keyboard

def on_activate():
    print("Lakshu AI Opened!")

hotkey = keyboard.HotKey(
    keyboard.HotKey.parse('<cmd>+l'),
    on_activate
)

def for_canonical(f):
    return lambda k: f(listener.canonical(k))

listener = keyboard.Listener(
    on_press=for_canonical(hotkey.press),
    on_release=for_canonical(hotkey.release)
)

listener.start()

print("Listening for Cmd + L...")

listener.join()