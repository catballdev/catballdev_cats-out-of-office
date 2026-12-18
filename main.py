"""Entry emitter for the make.fun Cat's Out-of-Office competition.

Reads the single-line entry next to this script and writes it to ``entry.txt``
inside ``MAKEFUN_OUTPUT_DIR`` (defaulting to ``/output``) with mode ``0644``.
"""

import os
from pathlib import Path


def resolve_output_dir() -> Path:
    """Return the configured output directory path from the environment."""
    # Fall back to /output when MAKEFUN_OUTPUT_DIR is unset or empty.
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def main() -> None:
    """Read line.txt next to this script and write it verbatim to entry.txt."""
    # Resolve relative to __file__ so the grader can run main.py from any cwd.
    source_path = Path(__file__).resolve().parent / "line.txt"
    # Copy raw bytes verbatim to preserve exact UTF-8 encoding and trailing newline.
    entry_bytes = source_path.read_bytes()

    output_dir = resolve_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)

    output_path = output_dir / "entry.txt"
    output_path.write_bytes(entry_bytes)
    # Enforce world-readable permissions regardless of process umask.
    output_path.chmod(0o644)


if __name__ == "__main__":
    main()
