#!/usr/bin/env python3
"""Two Hours Late, One Perfect Excuse — a sub-25-word excuse entry."""

import os
from pathlib import Path

EXCUSE = (
    "Sorry I'm two hours late, my GPS said 'recalculating' so many "
    "times I assumed it was having a breakdown and stayed to support it."
)


def output_dir() -> Path:
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main() -> None:
    print(EXCUSE)
    try:
        out = output_dir()
        out.mkdir(parents=True, exist_ok=True)
        (out / "entry.txt").write_text(EXCUSE + "\n", encoding="utf-8")
    except OSError:
        pass


if __name__ == "__main__":
    main()
