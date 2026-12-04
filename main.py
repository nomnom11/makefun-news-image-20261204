"""Entrypoint: copy the pre-rendered entry image to the sandbox output dir.

The image (entry.png, PNG mode P, 1024x1024) is generated offline by
gen_image.py and committed alongside this file. This program only copies
bytes, so it is fully deterministic and needs no third-party modules.
"""
import os
import shutil

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")


def main():
    if not os.path.isfile(SRC):
        raise SystemExit("entry.png missing next to main.py")
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    tmp = dst + ".tmp"
    shutil.copyfile(SRC, tmp)
    os.replace(tmp, dst)  # atomic: readers never see a partial file


if __name__ == "__main__":
    main()
