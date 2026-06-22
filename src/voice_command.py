import sounddevice as sd
from scipy.io.wavfile import write
import whisper

fs = 44100

print("Speak now...")

recording = sd.rec(int(5 * fs), samplerate=fs, channels=1)
sd.wait()

write("voice.wav", fs, recording)

print("Audio recorded")