# interpolate_to_specgrid.py
import numpy as np
import librosa
from scipy.interpolate import interp1d

def interp_crepe_to_spec(y, sr, crepe_time, crepe_freq, crepe_conf):
    S = librosa.stft(y)
    spec_time = librosa.times_like(S, sr=sr)
    interp_freq = interp1d(crepe_time, crepe_freq, kind='linear', fill_value='extrapolate', bounds_error=False)
    interp_conf = interp1d(crepe_time, crepe_conf, kind='linear', fill_value='extrapolate', bounds_error=False)
    new_freq = interp_freq(spec_time)
    new_conf = interp_conf(spec_time)
    return spec_time, new_freq, new_conf

mask = new_conf > 0.7
spec_time = spec_time[mask]
new_freq = new_freq[mask]
new_conf = new_conf[mask]
