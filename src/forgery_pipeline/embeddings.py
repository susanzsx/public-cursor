from __future__ import annotations

from dataclasses import dataclass

import numpy as np


@dataclass
class EmbeddingExtractor:
    """Lightweight embedding adapter.

    This is intentionally dependency-light for sandbox execution. In production,
    replace `extract` body with ONNX runtime inference.
    """

    output_dim: int = 512

    def extract(self, image: np.ndarray) -> np.ndarray:
        if image.ndim != 3:
            raise ValueError("Expected image shape (H, W, C).")
        vec = image.astype(np.float32).reshape(-1)
        if vec.size == 0:
            raise ValueError("Empty image.")
        base = np.array(
            [
                vec.mean(),
                vec.std(),
                vec.min(),
                vec.max(),
                np.median(vec),
            ],
            dtype=np.float32,
        )
        tiled = np.resize(base, self.output_dim).astype(np.float32)
        norm = np.linalg.norm(tiled)
        if norm == 0:
            return tiled
        return tiled / norm
