#!/usr/bin/env python3
"""GPS Gives Up -- make.fun "Where the GPS Finally Gives Up" entry (Account A).

Writes the one line a navigation device says out loud at the moment it
finally gives up on you, to $MAKEFUN_OUTPUT_DIR/entry.txt (default
/output).

The line: the device announces arrival, then calmly takes it back --
twice. It is the GPS speaking in its own flat voice, not a description
of a device, and it blames nobody but the road itself: the destination
was never there at all.

Deterministic, no network, no secrets, no input. The program refuses
to write anything that breaks the sealed gate (UTF-8 text, 1-200
characters, not only whitespace, a single line) and exits non-zero
instead.
"""

import os
import sys

LINE = "Your destination is on the right. It is not there. It was never there."


def gate_ok(line: str) -> bool:
    """Check the sealed gate: 1-200 chars, single non-blank line."""
    if not isinstance(line, str):
        return False
    if not line.strip():
        return False
    if "\n" in line or "\r" in line:
        return False
    if not 1 <= len(line) <= 200:
        return False
    if line != line.strip():
        return False
    return True


def main() -> int:
    if not gate_ok(LINE):
        print(f"gate failed for line of {len(LINE)} chars", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"wrote {len(LINE)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
