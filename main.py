#!/usr/bin/env python3
"""One Line, One Whole Story — make.fun entry.

Writes the one-line story to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).

The story: Mara, a daughter who has kept a hopeless ritual, dials her
dead mother's number one last time on the night the town's last phone
booth is torn down — and someone picks up. Character (Mara), turn (a
final goodbye becomes an impossible answer), and an ending that lands
("someone picked up" reframes everything before it).
"""

import os
import sys

ENTRY = (
    "The night they tore down the town's last phone booth, Mara "
    "dialled her dead mother's number one last time — and someone "
    "picked up."
)


def main() -> int:
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

    # Input dir is not needed for this entry, but honour the contract.
    if not os.path.isdir(input_dir):
        print(f"note: input dir {input_dir!r} does not exist; continuing",
              file=sys.stderr)

    # This bounty's gate: entry.txt must be 1-240 UTF-8 characters.
    if not 1 <= len(ENTRY) <= 240:
        print(f"error: entry is {len(ENTRY)} chars, must be 1-240",
              file=sys.stderr)
        return 1

    # One line, one sentence: no newline, exactly one terminal full
    # stop (the em dash is a pause inside the sentence, not an ending).
    if "\n" in ENTRY or ENTRY.count(".") != 1 or not ENTRY.endswith("."):
        print("error: entry must be a single sentence on one line",
              file=sys.stderr)
        return 1

    # A whole tiny story needs someone in it, something changing, and
    # an ending that lands. The "before" is the hopeless ritual (one
    # last call to a dead mother); the "after" is the impossible
    # answer (someone picks up) that reframes it.
    if "Mara" not in ENTRY:
        print("error: entry names no character", file=sys.stderr)
        return 1
    if "one last time" not in ENTRY or "picked up" not in ENTRY:
        print("error: entry has no turn from ritual to answer",
              file=sys.stderr)
        return 1
    if "—" not in ENTRY:
        print("error: entry has no turn marker", file=sys.stderr)
        return 1

    os.makedirs(output_dir, exist_ok=True)
    out_path = os.path.join(output_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {out_path} ({len(ENTRY)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
