#!/usr/bin/env python3
"""Scan image directories for corrupt or unreadable files (Phase 1 QC)."""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

try:
    from PIL import Image
except ImportError:
    print("Install Pillow: pip install Pillow", file=sys.stderr)
    sys.exit(1)

EXTS = {".jpg", ".jpeg", ".png", ".webp", ".bmp"}


def validate_dir(root: Path, limit: int | None = None) -> list[tuple[Path, str]]:
    errors: list[tuple[Path, str]] = []
    count = 0
    for p in sorted(root.rglob("*")):
        if not p.is_file() or p.suffix.lower() not in EXTS:
            continue
        count += 1
        if limit is not None and count > limit:
            break
        try:
            with Image.open(p) as im:
                im.verify()
            with Image.open(p) as im:
                im.load()
        except Exception as e:  # noqa: BLE001 — surface any decode failure
            errors.append((p, str(e)))
    return errors


def main() -> None:
    ap = argparse.ArgumentParser(description="Validate images under a directory tree.")
    ap.add_argument("paths", nargs="+", type=Path, help="Directories to scan")
    ap.add_argument("--limit", type=int, default=None, help="Max files to check per root")
    args = ap.parse_args()
    any_err = False
    for root in args.paths:
        if not root.is_dir():
            print(f"Skip (not a dir): {root}", file=sys.stderr)
            continue
        bad = validate_dir(root, limit=args.limit)
        if bad:
            any_err = True
            for path, msg in bad:
                print(f"FAIL {path}: {msg}")
        else:
            print(f"OK {root}")
    sys.exit(1 if any_err else 0)


if __name__ == "__main__":
    main()
