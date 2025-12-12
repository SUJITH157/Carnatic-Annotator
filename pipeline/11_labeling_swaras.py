# labeling.py
import numpy as np
import pandas as pd
import ast
import librosa

def centroid_frequency_of_segmentlist(seg_list):
    arr = np.array(seg_list)
    arr = arr[~np.isnan(arr)]
    return arr.mean() if arr.size>0 else np.nan

def label_clusters_with_pitchclass(carva_csv, master_csv):
    df = pd.read_csv(carva_csv)
    cluster_groups = df.groupby('Second Labels')
    labels_map = {}
    for lbl, g in cluster_groups:
        freqs = []
        for seg_str in g['SegmentList'].dropna():
            seg = ast.literal_eval(seg_str)
            freqs.append(centroid_frequency_of_segmentlist(seg))
        centroid = np.nanmean(freqs)
        pitchclass = None
        if not np.isnan(centroid):
            midi = int(round(librosa.hz_to_midi(centroid)))
            pitchclass = midi % 12
        labels_map[lbl] = {"centroid_hz": float(centroid), "pitchclass": pitchclass}
    return labels_map
