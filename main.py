"""Entry point for the news-image-20261128 submission.

Copies the prebuilt entry image (entry.png, sitting next to this file)
to the make.fun output directory. No network, no randomness: the same
input always produces the same output bytes.
"""
import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output/entry.png")
    if out_dir.endswith(".png"):
        out_path = out_dir
        os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)
    else:
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, out_path)
    print("wrote " + out_path)


if __name__ == "__main__":
    main()
