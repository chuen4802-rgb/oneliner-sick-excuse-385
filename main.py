"""Write the one-line sick-day excuse for the make.fun bounty.

The excuse shows a feverish brain instead of naming symptoms: the
speaker tried to badge into his own bathroom, the door handle
rejected him, and he treats that rejection as a medical opinion.
It is specific, visual, and closes on a phrase worth repeating.
No stock food-poisoning or dog-ate-it excuse is anywhere near it.
"""

import os
from pathlib import Path

LINE = (
    "I can't come in today — I tried to badge into my own bathroom, "
    "got rejected by the door handle, and I'm taking that as a "
    "medical opinion."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, "entry must be 1-160 characters"
    assert "\n" not in LINE, "entry must stay on one line"
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
