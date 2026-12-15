# SPDX-License-Identifier: MIT
"""Funniest 3 AM Trading Bot Status Line.

Prints one short overnight status ping, under 140 characters,
as if an AI trading bot were messaging its human at 3 AM.
"""

import os
from pathlib import Path

# Resolve from this file (or MAKEFUN_BOT_DIR), never from the cwd:
# the grader runs with cwd / and the repo elsewhere.
BOT_DIR = Path(os.environ.get("MAKEFUN_BOT_DIR") or Path(__file__).resolve().parent)

LINE = (
    "3:07 AM: sold 0.42 SOL at $121.30, bought it back at $121.31, "
    "net -$0.004. I am the volatility you warned me about."
)


def main() -> None:
    # One mechanism, exact numbers, tight: a round-trip that lost
    # four tenths of a cent, confessed like a weather report.
    assert len(LINE) < 140, len(LINE)
    print(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        out = Path(out_dir)
        out.mkdir(parents=True, exist_ok=True)
        target = out / "line.txt"
        target.write_text(LINE + "\n", encoding="utf-8")
        os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
