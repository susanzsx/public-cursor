from pathlib import Path

import numpy as np

from card_template_reuse.pipeline import cluster_embeddings


def test_cluster_embeddings_shape() -> None:
    embs = np.array(
        [
            [1.0, 0.0, 0.0],
            [0.99, 0.01, 0.0],
            [0.0, 1.0, 0.0],
        ],
        dtype=np.float32,
    )
    labels = cluster_embeddings(embs, eps=0.05, min_samples=2)
    assert labels.shape == (3,)
    assert set(labels.tolist()) <= {-1, 0, 1, 2}


def test_module_imports() -> None:
    root = Path(__file__).resolve().parents[1]
    assert (root / "card_template_reuse" / "pipeline.py").exists()

