"""One Line, No Mercy: Roast Your Wi-Fi — make.fun entry.

Writes the one-line entry (at most 180 characters) to
/output/entry.txt, or $MAKEFUN_OUTPUT_DIR/entry.txt outside the grader.
Deterministic, standard library only, no network.
"""

import os
from pathlib import Path

# Roasted at full signal strength, which is to say: barely.
LINE = (
    "My Wi-Fi has two speeds: 'buffering' and 'lying about buffering' — "
    "it drops the call, then asks if I want to reconnect to itself."
)


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
