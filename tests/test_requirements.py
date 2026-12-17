"""Cohérence des versions déclarées à plusieurs endroits du dépôt."""

import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent


def requirement_lines(name):
    lines = (ROOT / name).read_text(encoding="utf-8").splitlines()
    return sorted(
        line.strip()
        for line in lines
        if line.strip() and not line.lstrip().startswith("#")
    )


def test_lock_input_matches_requirements():
    # Une borne relevée d'un seul côté donnerait une image construite avec
    # d'autres versions que celles annoncées aux utilisateurs de pip
    assert requirement_lines("requirements-lock.in") == requirement_lines(
        "requirements.txt"
    )


def test_black_version_matches_pre_commit_hook():
    # Dependabot met à jour requirements-dev.txt mais pas le hook pre-commit,
    # qui est la version utilisée par le lint de la CI
    dev = (ROOT / "requirements-dev.txt").read_text(encoding="utf-8")
    hooks = (ROOT / ".pre-commit-config.yaml").read_text(encoding="utf-8")
    dev_version = re.search(r"^black==([\w.]+)", dev, re.M)
    hook_version = re.search(r"psf/black\s+rev:\s*([\w.]+)", hooks)
    assert dev_version and hook_version
    assert dev_version.group(1) == hook_version.group(1)
