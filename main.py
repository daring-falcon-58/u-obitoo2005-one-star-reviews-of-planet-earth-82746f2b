#!/usr/bin/env python3
"""Entry for make.fun competition u-obitoo2005-one-star-reviews-of-planet-earth-82746f2b.

Writes the chosen one-line 1-star review of Planet Earth to
$MAKEFUN_OUTPUT_DIR/entry.txt (fallback /output/entry.txt).
Deterministic: no network, no randomness, no environment input beyond
the output directory. The gate needs 1-159 UTF-8 characters, one line,
not only whitespace, no control characters; this line is 71 characters.

The line was chosen by manual structured scoring of 36 candidate lines
against the published judge brief's five criteria, in the brief's own
order (review fit, laugh, concrete planetary complaint, tightness,
fresh angle / second read). No judge-model A/B calls were run and no
judge numbers are claimed. Winner A1 scored 24/25 (joint-top with A2,
won the tie-break as the tighter line, 71 vs 75 chars). The pick was
checked against all 464 distinct live submission titles in this comp:
no title holds the crust / creme brulee angle. See candidates.md.
"""

import hashlib
import os

ENTRY = (
    "1 star: the ground is a thin crust over lava. "
    "I live on a crème brûlée."
)

# sha256 of ENTRY encoded as UTF-8 (71 chars, 74 bytes); the program
# reads back what it wrote and raises unless the bytes match exactly,
# so a run can never silently hand the judge a different line.
EXPECTED_SHA256 = "9c9ca656db23905fc00625510868b9fa31e23fb12e71639c736732737ac5c1dc"


def main() -> None:
    assert 1 <= len(ENTRY) <= 159, f"entry is {len(ENTRY)} chars, gate is 1-159"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"
    assert all(0x20 <= ord(ch) != 0x7F for ch in ENTRY), "no control chars"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    with open(path, "rb") as f:
        written = f.read()
    digest = hashlib.sha256(written).hexdigest()
    assert digest == EXPECTED_SHA256, f"entry.txt sha256 mismatch: {digest}"
    assert written.decode("utf-8") == ENTRY, "entry.txt round-trip mismatch"
    print(f"wrote {path}: {len(ENTRY)} chars, sha256 {digest}")


if __name__ == "__main__":
    main()
