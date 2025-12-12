# extract_motifs.py
def extract_motifs_for_song(tonic_norm_array, initial_window=128, decay=8, min_window=32, outlier_threshold=3, sim_thresh=0.7, pca_components=10):
    residual, removed_segments = extract_notes_from_conf_pca(
        tonic_norm_array,
        initial_window_size=initial_window,
        decay_size=decay,
        min_window_size=min_window,
        outlier_threshold=outlier_threshold,
        similarity_threshold=sim_thresh,
        pca_components=pca_components
    )
    return residual, removed_segments
