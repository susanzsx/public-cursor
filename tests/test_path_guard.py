import os
import tempfile

import pytest

from atlas_safety import PathGuard, PathOutsideRootError


def test_allows_under_root() -> None:
    with tempfile.TemporaryDirectory() as d:
        g = PathGuard(d)
        p = os.path.join(d, "a", "b.txt")
        assert g.is_under_root(p)
        assert g.require_under_root(p, action="write").endswith("b.txt")


def test_denies_outside_root() -> None:
    with tempfile.TemporaryDirectory() as d, tempfile.TemporaryDirectory() as other:
        g = PathGuard(d)
        p = os.path.join(other, "x.txt")
        assert not g.is_under_root(p)
        with pytest.raises(PathOutsideRootError):
            g.require_under_root(p, action="delete")


def test_denies_symlink_escape() -> None:
    with tempfile.TemporaryDirectory() as d, tempfile.TemporaryDirectory() as other:
        g = PathGuard(d)
        link = os.path.join(d, "escape")
        target = os.path.join(other, "t")
        os.makedirs(target, exist_ok=True)
        os.symlink(target, link)
        escaped_path = os.path.join(link, "x.txt")
        assert not g.is_under_root(escaped_path)
        with pytest.raises(PathOutsideRootError):
            g.require_under_root(escaped_path, action="write")

