from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path

import numpy as np

from .clustering import run_clustering
from .embeddings import EmbeddingExtractor
from .masking import mask_face_region


def _load_npy(path: Path) -> np.ndarray:
    arr = np.load(str(path))
    if not isinstance(arr, np.ndarray):
        raise ValueError(f"Invalid npy file: {path}")
    return arr


def main() -> int:
    p = argparse.ArgumentParser(description="Doc-front face-masked embedding + clustering baseline.")
    p.add_argument("--images-npy", type=Path, required=True, help="Path to .npy array of images (N,H,W,C).")
    p.add_argument("--face-bboxes-json", type=Path, required=True, help="Path to JSON mapping idx->bbox.")
    p.add_argument("--eps", type=float, default=0.15, help="DBSCAN cosine eps.")
    p.add_argument("--min-samples", type=int, default=2, help="DBSCAN min_samples.")
    p.add_argument("--out-csv", type=Path, required=True, help="Output CSV with labels.")
    args = p.parse_args()

    images = _load_npy(args.images_npy)
    if images.ndim != 4:
        raise SystemExit("images must have shape (N,H,W,C)")

    with args.face_bboxes_json.open("r", encoding="utf-8") as f:
        bbox_map = json.load(f)

    extractor = EmbeddingExtractor(output_dim=512)
    embs = []
    for i in range(images.shape[0]):
        img = images[i]
        bbox = bbox_map.get(str(i)) or bbox_map.get(i)
        if bbox is not None:
            img = mask_face_region(img, bbox)
        embs.append(extractor.extract(img))
    embs = np.stack(embs, axis=0)

    res = run_clustering(embs, eps=args.eps, min_samples=args.min_samples)

    args.out_csv.parent.mkdir(parents=True, exist_ok=True)
    with args.out_csv.open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["index", "cluster_label"])
        for i, lbl in enumerate(res.labels.tolist()):
            w.writerow([i, int(lbl)])

    print(f"wrote={args.out_csv} N={len(res.labels)} clusters={res.num_clusters} noise={res.num_noise}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
