from __future__ import annotations

import argparse
import json
from pathlib import Path

from .pipeline import run_pipeline


def main() -> None:
    p = argparse.ArgumentParser(description="Detect card template reuse from doc_front images.")
    p.add_argument("--csv", required=True, type=Path, help="Input CSV path.")
    p.add_argument("--image-root", required=True, type=Path, help="Root dir for image paths in CSV.")
    p.add_argument("--out-dir", required=True, type=Path, help="Output report directory.")
    p.add_argument("--eps", type=float, default=0.12, help="DBSCAN eps on cosine distance.")
    p.add_argument("--min-samples", type=int, default=2, help="DBSCAN min_samples.")
    args = p.parse_args()

    stats = run_pipeline(
        csv_path=args.csv,
        image_root=args.image_root,
        out_dir=args.out_dir,
        eps=args.eps,
        min_samples=args.min_samples,
    )
    print(json.dumps(stats, indent=2))


if __name__ == "__main__":
    main()

