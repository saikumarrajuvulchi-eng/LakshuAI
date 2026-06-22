import speech_recognition as sr

recognizer = sr.Recognizer()

try:
    with sr.Microphone() as source:
        print("🎤 Listening...")
        recognizer.adjust_for_ambient_noise(source, duration=1)

        audio = recognizer.listen(source)

        print("⏳ Processing...")

        text = recognizer.recognize_google(audio)

        print("You said:", text)

except Exception as e:
    print("Error:", e)