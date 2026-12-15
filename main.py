#!/usr/bin/env python3
"""Write the phone battery's one-line verdict on its owner."""

import os
from pathlib import Path

LINE = (
    "I'm at 4% in an airport holding your boarding pass, 2FA codes "
    "and alarm. Bold trust exercise."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
