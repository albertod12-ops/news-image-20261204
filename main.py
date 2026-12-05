#!/usr/bin/env python3
"""Sum 31 slot 3 ILLUS3 — entry program (copy-only, stdlib only).

Copies the committed entry.png (the rendered Friday 4 December 2026
front page, ILLUSTRATION version 3: 12 drawn flat illustrations,
hero photo 124px, tag black pill, badge circle, masthead band
68px with clear gaps (kicker->date 7px, edition->count 8px)) into the output
directory. No rendering, no network, no clock, no randomness: the
bytes out are exactly the bytes committed, so two runs produce
identical output.

Section 13: never removes the output directory itself — it clears
only the directory's CONTENTS, so it is safe under a bind-mounted
output dir (the grader's setup).
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", os.path.join(HERE, "output"))
    os.makedirs(out, exist_ok=True)
    # Clear contents only — never the directory itself (bind-mount safe).
    for name in os.listdir(out):
        path = os.path.join(out, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)
    if not os.path.isfile(SRC):
        sys.stderr.write("missing entry.png next to main.py\n")
        return 1
    shutil.copyfile(SRC, os.path.join(out, "entry.png"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
