"""Copy the stored autocorrect-fail entry to the grader output directory.

Stdlib only. Deterministic: the output is a byte-for-byte copy of entry.txt.
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))

# Entry text, kept in parts so the assembled string stays reviewable.
PART_1 = "Can you grab me a coffin "
PART_2 = "on your way home? Large, "
PART_3 = "black, no sugar."
ENTRY_TEXT = PART_1 + PART_2 + PART_3


def write_entry(out_dir: str) -> None:
    """Write the entry text to out_dir/entry.txt, verifying it first."""
    assert 1 <= len(ENTRY_TEXT) <= 199, "entry length out of range"
    stored = open(os.path.join(HERE, "entry.txt"), encoding="utf-8").read()
    assert stored == ENTRY_TEXT, "stored entry differs from assembled text"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    write_entry(out_dir)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
