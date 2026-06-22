import whisper

print("Loading model...")

model = whisper.load_model("base")

result = model.transcribe("voice.wav")

print("\nYou said:")
print(result["text"])