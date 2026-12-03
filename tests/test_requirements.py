"""Cohérence entre requirements.txt et l'entrée du lock de l'image."""

import pathlib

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
