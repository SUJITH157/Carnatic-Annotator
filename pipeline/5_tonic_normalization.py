# tonic_normalize.py
import pandas as pd
from your_module import get_carnatic_frequencies  # or include function below
import librosa

def tonic_normalize_dataframe(df_master, out_csv="Master_Crepe_normalized.csv"):
    # expects df_master with columns: Index, AudioPath, Tonic, Time, Frequency, Confidence
    tonic_norms = []
    for tonic, freq in zip(df_master["Tonic"], df_master["Frequency"]):
        try:
            tonic_freq = librosa.note_to_hz(tonic)  # caution: tonic should be like 'C4' or 'C#3'
            norm = freq / tonic_freq if tonic_freq > 0 else None
        except Exception:
            norm = None
        tonic_norms.append(norm)
    df_master["Tonic_Normalized_Frequency"] = tonic_norms
    df_master.to_csv(out_csv, index=False)
    print("Saved normalized file:", out_csv)
