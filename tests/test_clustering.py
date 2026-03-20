import numpy as np

from forgery_pipeline.clustering import run_clustering


def test_run_clustering_groups_similar_vectors():
    a1 = np.array([1.0, 0.0, 0.0], dtype=np.float32)
    a2 = np.array([0.99, 0.01, 0.0], dtype=np.float32)
    b1 = np.array([0.0, 1.0, 0.0], dtype=np.float32)
    b2 = np.array([0.0, 0.99, 0.01], dtype=np.float32)
    embs = np.stack([a1, a2, b1, b2], axis=0)

    result = run_clustering(embs, eps=0.02, min_samples=2)
    labels = result.labels
    assert labels[0] == labels[1]
    assert labels[2] == labels[3]
    assert labels[0] != labels[2]
    assert result.num_clusters == 2
