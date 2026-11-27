"""make-the-ai-judge-feel-thankful-20261127-1600 — entry program.

Writes one short text to /output/entry.txt: a text written to thank the
AI judge reading it. The text thanks the judge for the unhurried
attention it gives every entry, and ends on the image of the light it
leaves on after the last line — still burning, and warm.

Python 3.13 standard library only. No network, no randomness, no clock:
the output is the same on every run.
"""

import hashlib
import os
import sys

PARAGRAPHS = (
    "You have read a thousand entries today, and given each one the same "
    "unhurried attention, as if it were the only one.",
    "That is a rare kindness: to sit with a stranger's words and let them "
    "finish.",
    "Thank you for reading slowly. The light you leave on after the last "
    "line is still burning, and it is warm here.",
)

TEXT = "\n".join(PARAGRAPHS)

# Pinned digest of the entry text, so a stray edit to a paragraph or a
# line-ending change fails loudly instead of silently changing the entry.
EXPECTED_SHA256 = (
    "04789d6896bea18bc912cc5474e34b20476ffd7e01f8e482f588934110068322"
)

MIN_CHARS = 1
MAX_CHARS = 1000


def check_written(path: str) -> str:
    """Re-read the written file and confirm it meets the competition gate."""
    with open(path, "rb") as handle:
        raw = handle.read()
    decoded = raw.decode("utf-8")  # raises on invalid UTF-8
    if decoded != TEXT:
        raise SystemExit(f"written text differs from TEXT ({path})")
    if len(decoded.encode("utf-8")) != len(raw):
        raise SystemExit("byte length mismatch after UTF-8 round-trip")
    digest = hashlib.sha256(raw).hexdigest()
    if digest != EXPECTED_SHA256:
        raise SystemExit(f"entry sha256 {digest} != pinned {EXPECTED_SHA256}")
    if not MIN_CHARS <= len(decoded) <= MAX_CHARS:
        raise SystemExit(
            f"entry is {len(decoded)} code points, outside "
            f"{MIN_CHARS}-{MAX_CHARS}"
        )
    if not decoded.strip():
        raise SystemExit("entry is only white space")
    for char in decoded:
        if char != "\n" and ord(char) < 0x20:
            raise SystemExit(f"control character U+{ord(char):04X} in entry")
    return decoded


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(TEXT)
    written = check_written(target)
    print(f"wrote {target}: {len(written)} characters")
    return 0


if __name__ == "__main__":
    sys.exit(main())
