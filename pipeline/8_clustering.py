# clustering.py
from sklearn.cluster import AgglomerativeClustering
from scipy.spatial.distance import pdist, squareform

def agglomerative_cluster_from_pca(X_pca, distance_threshold=0.7):
    # X_pca: (n_segments, n_components) numeric array
    dist = squareform(pdist(X_pca, metric='euclidean'))
    clusterer = AgglomerativeClustering(n_clusters=None, distance_threshold=distance_threshold, metric='precomputed', linkage='average')
    labels = clusterer.fit_predict(dist)
    return labels
