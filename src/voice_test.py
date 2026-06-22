from faster_whisper import WhisperModel

print("🚀 Loading model...")

model = WhisperModel(
    "small",
    compute_type="int8"
)

print("✅ Model loaded!")

segments, info = model.transcribe(
    "voice_195714.wav",
    language="en",
    beam_size=5
)

print("\n🎤 Detected text:")

full_text = ""

for segment in segments:
    full_text += segment.text

print(full_text.strip())

print("\n🌍 Language:", info.language)
print("🎯 Confidence:", round(info.language_probability, 2))