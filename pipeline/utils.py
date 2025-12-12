# main_pipeline.py (outline)
# 0. prerequisites: run download_youtube_audio.py -> outputs raw .mp3
# 1. run extract_vocals.py on downloaded folder -> outputs vocals .wav
# 2. run extract_crepe.py on vocals folder -> Master_Crepe.csv + log
# 3. run tonic_normalize -> Master_Crepe_normalized.csv
# 4. per song: load tonic_norm array -> segmentation -> pca -> clustering -> write carva csv
# 5. run second-phase clustering on carva -> add Second Labels
# 6. label clusters (pitch class or Carnatic swara) and save
# 7. visualize/play clusters

if __name__ == "__main__":
    # run the scripts in sequence (or call functions directly)
    pass
# utils.py
import numpy as np
import librosa

def hz_to_note_name(hz):
    if np.isnan(hz) or hz <= 0: return None
    name = librosa.hz_to_note(hz, octave=True)
    return name

def freq_to_midi(pc_hz):
    return librosa.hz_to_midi(pc_hz) if pc_hz>0 else None
