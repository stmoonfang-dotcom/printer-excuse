#!/usr/bin/env python3
"""The Printer Excuse Open — make.fun entry.

Writes the one excuse for the moment the printer dies with a deadline
on the line, to ``$MAKEFUN_OUTPUT_DIR/entry.txt`` (default ``/output``).
Standard library only; no input files, no network.
"""

import os
from pathlib import Path

LINE = "The printer read the deadline, printed one page to prove it could, then went on strike."


def output_path() -> Path:
    """Resolve the entry file location, creating the directory if needed."""
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    return output_dir / "entry.txt"


def main() -> None:
    target = output_path()
    # Exactly one line, no trailing newline: the gate counts characters.
    target.write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
