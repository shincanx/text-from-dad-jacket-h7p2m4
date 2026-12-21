#!/usr/bin/env python3
"""Write the entry text for the make.fun Text From Dad bounty."""

import os
from pathlib import Path

TEXT = (
    "That jacket you left years ago is mine now. "
    "Pockets full of batteries, fits perfect, I look fantastic. "
    "Consider yourself inherited from."
)


def main() -> None:
    if not 1 <= len(TEXT) <= 160:
        raise ValueError(f"entry text must be 1-160 characters, got {len(TEXT)}")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TEXT, encoding="utf-8")
    print(f"wrote entry.txt ({len(TEXT)} characters)")


if __name__ == "__main__":
    main()
