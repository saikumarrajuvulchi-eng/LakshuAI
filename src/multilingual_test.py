from faster_whisper import WhisperModel

print("Loading model...")

model = WhisperModel(
    "base",
    compute_type="int8"
)

segments, info = model.transcribe(
    "voice.wav"
)

print("\nDetected text:")

for segment in segments:
    print(segment.text)

print("\nLanguage:", info.language)