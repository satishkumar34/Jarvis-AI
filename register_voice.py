from resemblyzer import VoiceEncoder, preprocess_wav
import numpy as np
import sounddevice as sd
from scipy.io.wavfile import write

print("Recording your voice for 5 seconds...")

fs = 16000
seconds = 5

recording = sd.rec(int(seconds * fs), samplerate=fs, channels=1)
sd.wait()

write("my_voice.wav", fs, recording)

print("Voice recorded.")

encoder = VoiceEncoder()
wav = preprocess_wav("my_voice.wav")
embedding = encoder.embed_utterance(wav)

np.save("voice_embedding.npy", embedding)

print("Voice registered successfully!")
