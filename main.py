#!/usr/bin/env python3
"""news-image-20261204 v3 — copy the pre-rendered front page to the output dir.

The image (entry.png, 1024x1024) is committed beside this program; the
program only copies it into MAKEFUN_OUTPUT_DIR and makes it readable.
Python 3.13, standard library only, no network, no writes outside the
output directory. Both grader runs write byte-identical output.

Section 13: this program never deletes the output directory itself — the
grader bind-mounts /output, and deleting a mount point fails. It only
creates the directory and writes entry.png inside it.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SRC, dst)
    os.chmod(dst, 0o644)


if __name__ == "__main__":
    main()
