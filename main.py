"""One Line, One Excuse — writes the studio's single-sentence delay excuse.

The program/v1 harness runs this with no network and expects exactly one
text at /output/entry.txt (or $OUTPUT_DIR/entry.txt when OUTPUT_DIR is set).
"""

import os
from pathlib import Path

# The whole entry: one sentence, 154 characters, a polite studio
# announcement that quietly collapses into wounded pride.
EXCUSE = (
    "We are delaying the game because our lead designer beat the final boss "
    "in 11 seconds using only the fishing rod, and we are still not "
    "emotionally over it."
)


def main() -> None:
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    # Byte-exact: the sentence itself, no trailing newline, one line only.
    (out_dir / "entry.txt").write_text(EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    main()
