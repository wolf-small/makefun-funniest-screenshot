#!/usr/bin/env python3
"""Entry program: writes the pre-rendered screenshot to the output dir.

The image (entry.png, shipped in this repo) is a phone-screenshot-style
picture rendered at build time. This program copies it byte-for-byte to
<output>/entry.png with a fresh write so two runs are identical.
"""
import os
import sys


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    dst = os.path.join(out_dir, "entry.png")
    with open(src, "rb") as f:
        data = f.read()
    # Guard the gate's limits (whole PNG, <=1 MiB) before writing anything.
    if not data.startswith(b"\x89PNG\r\n\x1a\n") or len(data) > 1_048_576:
        return 1
    with open(dst, "wb") as f:
        f.write(data)
        f.flush()
        os.fsync(f.fileno())
    os.chmod(dst, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
