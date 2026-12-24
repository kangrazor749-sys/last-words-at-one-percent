"""Write the dying phone's excuse to /output/entry.txt.

One funny line, under the gate's 140-character cap.
MAKEFUN_OUTPUT_DIR stands in for /output outside the grader.
"""

import os
from pathlib import Path

OUT = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
LINE = (
    "I held on through 47 tabs and your ex's profile at 3am. "
    "Tell the charger I loved her. *dies dramatically*"
)


def main() -> None:
    if not 1 <= len(LINE) <= 140:
        raise SystemExit(f"excuse is {len(LINE)} characters, over the cap")
    # Same bytes on both grader runs: one fixed line, nothing generated.
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "entry.txt").write_text(LINE, encoding="utf-8")
    print(f"last words: {LINE}")


if __name__ == "__main__":
    main()
