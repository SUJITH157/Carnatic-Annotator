# tonic_and_pitchclass.py
import numpy as np
import librosa

def find_tonic_from_audio(y, sr=44100):
    # compute STFT magnitude
    S = np.abs(librosa.stft(y))
    chroma = librosa.feature.chroma_stft(S=S, sr=sr)
    # sum energy per chroma bin
    sums = chroma.sum(axis=1)
    pitch_labels = ["C","C#","D","D#","E","F","F#","G","G#","A","A#","B"]
    tonic_idx = int(np.argmax(sums))
    return pitch_labels[tonic_idx]

def freq_to_pitchclass(freq_hz):
    if np.isnan(freq_hz) or freq_hz <= 0:
        return None
    midi = librosa.hz_to_midi(freq_hz)
    pc = int(round(midi)) % 12
    return pc  # 0=C, 1=C#, ..., 11=B

# Example usage:
# y, sr = librosa.load("some_vocal.wav", sr=44100)
# tonic = find_tonic_from_audio(y, sr)
# print("Tonic (approx, pitch class):", tonic)
