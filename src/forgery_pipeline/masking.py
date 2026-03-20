from __future__ import annotations

import numpy as np


def _clip_bbox(x1: int, y1: int, x2: int, y2: int, w: int, h: int) -> tuple[int, int, int, int]:
    x1 = max(0, min(x1, w))
    x2 = max(0, min(x2, w))
    y1 = max(0, min(y1, h))
    y2 = max(0, min(y2, h))
    return x1, y1, x2, y2


def mask_face_region(
    image: np.ndarray,
    bbox: tuple[int, int, int, int] | list[int],
    fill_value: int = 0,
) -> np.ndarray:
    """Return a copy of the image with the face bbox zeroed.

    bbox format: (x1, y1, x2, y2), where x2/y2 are exclusive upper bounds.
    """
    if image.ndim != 3:
        raise ValueError("Expected image shape (H, W, C).")
    if len(bbox) != 4:
        raise ValueError("bbox must have 4 values: (x1, y1, x2, y2).")

    h, w, _ = image.shape
    x1, y1, x2, y2 = (int(v) for v in bbox)
    x1, y1, x2, y2 = _clip_bbox(x1, y1, x2, y2, w, h)

    out = image.copy()
    if x2 > x1 and y2 > y1:
        out[y1:y2, x1:x2] = fill_value
    return out
