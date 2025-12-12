# segmentation.py
import numpy as np

def non_overlapping_segments(conf, window_size=128, hop_size=None):
    if hop_size is None:
        hop_size = window_size
    segments = []
    starts = []
    i = 0
    while i + window_size <= len(conf):
        seg = conf[i:i+window_size]
        # skip segments containing NaNs
        if not np.isnan(seg).any():
            segments.append(seg.copy())
            starts.append(i)
        i += hop_size
    return np.array(segments), np.array(starts)
