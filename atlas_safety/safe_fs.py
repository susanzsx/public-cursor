from __future__ import annotations

import os
import shutil
from typing import Optional

from .path_guard import PathGuard


def safe_mkdirp(guard: PathGuard, path: str) -> str:
    rp = guard.require_under_root(path, action="mkdir")
    os.makedirs(rp, exist_ok=True)
    return rp


def safe_write_bytes(
    guard: PathGuard, path: str, data: bytes, *, overwrite: bool = False
) -> str:
    rp = guard.require_under_root(path, action="write")
    if (not overwrite) and os.path.exists(rp):
        raise FileExistsError(rp)
    parent = os.path.dirname(rp)
    os.makedirs(parent, exist_ok=True)
    with open(rp, "wb") as f:
        f.write(data)
    return rp


def safe_unlink(guard: PathGuard, path: str, *, missing_ok: bool = True) -> None:
    rp = guard.require_under_root(path, action="delete")
    try:
        os.unlink(rp)
    except FileNotFoundError:
        if not missing_ok:
            raise


def safe_rmtree(guard: PathGuard, path: str) -> None:
    rp = guard.require_under_root(path, action="rmtree")
    shutil.rmtree(rp)


def safe_copy_into_root(
    guard: PathGuard, src: str, dst_under_root: str, *, overwrite: bool = False
) -> str:
    dst_rp = guard.require_under_root(dst_under_root, action="copy")
    if (not overwrite) and os.path.exists(dst_rp):
        raise FileExistsError(dst_rp)
    os.makedirs(os.path.dirname(dst_rp), exist_ok=True)
    return shutil.copy2(src, dst_rp)

