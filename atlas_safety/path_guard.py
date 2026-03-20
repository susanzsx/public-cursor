from __future__ import annotations

import os
from dataclasses import dataclass


class PathOutsideRootError(PermissionError):
    pass


@dataclass(frozen=True)
class PathGuard:
    """
    Server-side helper: allow reads anywhere, but restrict mutations to a project root.

    Important: use realpath to prevent symlink traversal.
    """

    project_root: str

    def __post_init__(self) -> None:
        root = os.path.realpath(self.project_root)
        object.__setattr__(self, "project_root", root)

    def real(self, path: str) -> str:
        if not path:
            raise ValueError("path is empty")
        # Resolve relative paths against current working directory. In a tool server,
        # you should instead resolve against a fixed project_dir.
        abs_path = os.path.abspath(path)
        return os.path.realpath(abs_path)

    def is_under_root(self, path: str) -> bool:
        rp = self.real(path)
        root = self.project_root
        # commonpath is safer than startswith for path prefix checks
        try:
            return os.path.commonpath([rp, root]) == root
        except ValueError:
            return False

    def require_under_root(self, path: str, *, action: str) -> str:
        rp = self.real(path)
        if not self.is_under_root(rp):
            raise PathOutsideRootError(
                f"Denied {action}: path outside project root. path={rp} root={self.project_root}"
            )
        return rp

