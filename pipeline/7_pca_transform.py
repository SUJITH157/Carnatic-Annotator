# pca_transform.py
from sklearn.decomposition import PCA
import numpy as np

def pca_transform_segments(segments, n_components=10):
    X = np.stack(segments)  # shape (n_segments, window_size)
    # optionally include derivative or demeaned shape
    X_shape = X - X.mean(axis=1, keepdims=True)
    X_combined = np.concatenate([X, X_shape], axis=1)
    pca = PCA(n_components=min(n_components, X_combined.shape[1]))
    X_pca = pca.fit_transform(X_combined)
    return X_pca, pca
