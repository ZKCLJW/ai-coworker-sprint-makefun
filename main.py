"""AI Coworker One-Liner Sprint entry.

Writes a single 110-character line about working beside an AI coworker
to entry.txt inside the output directory the harness provides.
"""

import os
from pathlib import Path

LINE = (
    "My AI coworker finished my report in 3 seconds, then cited four "
    "meetings we never had and called it 'context'."
)


def main() -> None:
    assert 1 <= len(LINE) <= 120, "gate allows 1-120 characters"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
