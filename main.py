"""Copy-only entry untuk Sum 31 slot 3.

Program ini hanya menyalin file entry.png yang berada di direktori yang
sama dengan main.py ke direktori output. Entry tersebut berisi 32 cerita
Jumat 4 Desember 2026 dengan ilustrasi 2D flat.

Tidak ada network, tidak ada jam/waktu, tidak ada randomness. Output
byte-identik dengan entry.png yang disalin.
"""

import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")

    if not os.path.isfile(src):
        print("error: entry.png tidak ditemukan di " + here, file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "./output"
    os.makedirs(out_dir, exist_ok=True)

    # Bersihkan ISI direktori output saja. Direktori output itu sendiri
    # tidak pernah dihapus, agar aman di bawah bind-mount (aturan S13).
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)

    shutil.copyfile(src, os.path.join(out_dir, "entry.png"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
