#!/usr/bin/env python3
"""Entrypoint for the news-image-20261206 make.fun entry.

Copies the pre-rendered front page ``entry.png`` next to this file into
the directory named by ``MAKEFUN_OUTPUT_DIR``, byte for byte. The image
itself is built by ``generate.py`` from ``stories.json``; nothing is
re-rendered at run time, so the output is fully deterministic.
"""
import os
import stat
import sys
from pathlib import Path

SOURCE_FILENAME = "entry.png"
OUTPUT_FILENAME = "entry.png"
OUTPUT_MODE = 0o644


def locate_source() -> Path:
    """Return the path of the image bundled with this entrypoint."""
    return Path(__file__).resolve().parent / SOURCE_FILENAME


def resolve_output_dir() -> Path:
    """Return the output directory from the environment, or fail loudly."""
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not raw:
        raise SystemExit("MAKEFUN_OUTPUT_DIR is not set")
    return Path(raw)


def write_verified(target: Path, payload: bytes) -> None:
    """Write ``payload`` to ``target`` and confirm it landed intact."""
    target.write_bytes(payload)
    os.chmod(target, OUTPUT_MODE)
    if target.read_bytes() != payload:
        raise SystemExit("output verification failed: bytes differ")
    if stat.S_IMODE(target.stat().st_mode) != OUTPUT_MODE:
        raise SystemExit("output verification failed: wrong file mode")


def main() -> int:
    payload = locate_source().read_bytes()
    output_dir = resolve_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)
    write_verified(output_dir / OUTPUT_FILENAME, payload)
    return 0


if __name__ == "__main__":
    sys.exit(main())
