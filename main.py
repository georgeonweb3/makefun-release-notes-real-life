#!/usr/bin/env python3
"""Release Notes From Real Life — entry writer (round-3 cowardice line).

Writes the single entry line to entry.txt in the grader output dir.
Spec: one line, 1-160 chars, UTF-8, deterministic, no network.

Round-3 rebuild: the round-2 nap line ranked 1259/2750 in a crowded
sleep cluster. This line won a blind tournament against our proven
round-1 kettle line (248/1893) and the round-2 board lines above us:
one scene, one joke, the punch is the final word.
"""

import os

ENTRY_LINE = (
    "v3.2.1 — Fixed: replied 'haha' to a 3-paragraph text. "
    "Root cause: cowardice."
)

MIN_CHARS = 1
MAX_CHARS = 160


def output_dir() -> str:
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def validate(line: str) -> None:
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not (MIN_CHARS <= len(line) <= MAX_CHARS):
        raise ValueError(f"entry length {len(line)} outside {MIN_CHARS}-{MAX_CHARS}")
    # Anchor guard: the line's concrete beats must survive any future edit.
    for anchor in ("replied 'haha'", "3-paragraph text", "Root cause: cowardice"):
        if anchor not in line:
            raise ValueError(f"entry lost required anchor: {anchor!r}")


def write_entry(path: str, line: str) -> None:
    # Atomic write: stage in a sibling temp file, then rename into place so a
    # crashed run can never leave a truncated entry.txt behind.
    tmp_path = path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="") as fh:
        fh.write(line)
    os.replace(tmp_path, path)


def main() -> None:
    validate(ENTRY_LINE)
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    write_entry(path, ENTRY_LINE)
    # Read-back verification: the file on disk must equal the entry line.
    with open(path, encoding="utf-8") as fh:
        written = fh.read()
    assert written == ENTRY_LINE, "entry.txt read-back mismatch"
    validate(written)


if __name__ == "__main__":
    main()
