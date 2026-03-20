from __future__ import annotations

from dataclasses import dataclass

import numpy as np


def cosine_distance_matrix(x: np.ndarray) -> np.ndarray:
    x = np.asarray(x, dtype=np.float32)
    if x.ndim != 2:
        raise ValueError("Expected shape (N, D).")
    x_norm = np.linalg.norm(x, axis=1, keepdims=True)
    x_norm = np.maximum(x_norm, 1e-12)
    x = x / x_norm
    sim = x @ x.T
    sim = np.clip(sim, -1.0, 1.0)
    return 1.0 - sim


@dataclass(frozen=True)
class ClusterResult:
    labels: np.ndarray  # shape (N,)
    num_clusters: int
    num_noise: int


def dbscan_cosine(dist: np.ndarray, eps: float = 0.15, min_samples: int = 2) -> np.ndarray:
    """Simple DBSCAN over a precomputed distance matrix (cosine distances)."""
    dist = np.asarray(dist, dtype=np.float32)
    if dist.ndim != 2 or dist.shape[0] != dist.shape[1]:
        raise ValueError("dist must be square matrix (N, N).")
    n = dist.shape[0]
    labels = np.full((n,), -1, dtype=np.int32)
    visited = np.zeros((n,), dtype=bool)

    def region_query(i: int) -> np.ndarray:
        return np.where(dist[i] <= eps)[0]

    cluster_id = 0
    for i in range(n):
        if visited[i]:
            continue
        visited[i] = True
        neighbors = region_query(i)
        if neighbors.size < min_samples:
            labels[i] = -1
            continue
        labels[i] = cluster_id
        seeds = list(neighbors.tolist())
        while seeds:
            j = seeds.pop()
            if not visited[j]:
                visited[j] = True
                j_neighbors = region_query(j)
                if j_neighbors.size >= min_samples:
                    for k in j_neighbors.tolist():
                        if k not in seeds:
                            seeds.append(k)
            if labels[j] == -1:
                labels[j] = cluster_id
            if labels[j] < 0:
                labels[j] = cluster_id
        cluster_id += 1

    return labels


def run_clustering(embeddings: np.ndarray, eps: float = 0.15, min_samples: int = 2) -> ClusterResult:
    dist = cosine_distance_matrix(embeddings)
    labels = dbscan_cosine(dist, eps=eps, min_samples=min_samples)
    unique = sorted({int(x) for x in labels.tolist() if int(x) >= 0})
    num_clusters = len(unique)
    num_noise = int(np.sum(labels < 0))
    return ClusterResult(labels=labels, num_clusters=num_clusters, num_noise=num_noise)
