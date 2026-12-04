#!/usr/bin/env python3
"""news-image-20261204 entry program (Python 3.13, standard library only).

Copies the pre-rendered entry.png (1024x1024, 153,276 bytes) to the output
directory. No network, no clock, no randomness: both grader runs write
byte-identical output. Never deletes the output directory itself: it only
creates it and writes entry.png inside it.
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.join(HERE, "out")
    os.makedirs(out_dir, exist_ok=True)
    src = os.path.join(HERE, "entry.png")
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    os.chmod(dst, 0o644)
    # Fail loudly on a partial copy: the grader runs must be byte-identical.
    if os.path.getsize(dst) != os.path.getsize(src):
        raise SystemExit("entry.png copy incomplete: %s != %s"
                         % (os.path.getsize(dst), os.path.getsize(src)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
