#!/usr/bin/env python3
"""Planet Earth v2.0 Patch Notes.

Writes one patch-note line (max 180 chars) to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Deterministic, stdlib only.
"""

import os

LINE = "v2.0: Fixed tides arriving 6 minutes late; ocean now syncs on schedule. Known issue: Mondays still ship unpatched."

# Line is 114 chars, inside the 1-180 gate.


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
