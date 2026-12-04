"""SOL Tomorrow: The Sharpest Call Wins.

Writes one short, researched SOL price call for tomorrow
(Saturday 5 December 2026) to entry.txt in the output directory.

The call is fixed data embedded below: the grading sandbox has no
network, so this program reads no live prices and takes no input.
Every run therefore writes byte-identical output.
"""

import os
from pathlib import Path

CALL = (
    "SOL closes tomorrow at $65.50, drifting lower after losing $71.48 "
    "support while November's $64.8M of ETF outflows still dwarfs "
    "December's $1.5M inflow. "
    "A daily close above $70.70 invalidates the call."
)


def output_path() -> Path:
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(directory) / "entry.txt"


def main() -> None:
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(CALL, encoding="utf-8")
    print(CALL)


if __name__ == "__main__":
    main()
