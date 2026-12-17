#!/usr/bin/env python3
"""First Loaf, Full Heart.

A tiny, earnest kitchen robot dusted in flour proudly hugs a
hilariously lopsided sourdough loaf bigger than itself. The program
writes the finished 1024x1024 picture to /output/entry.png.

Deterministic: the output is a pure copy of the bundled artwork
asset, so two runs write identical bytes. Standard library only.
"""

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ASSET = os.path.join(HERE, "assets", "entry.png")


def output_path():
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return os.path.join(env_dir, "entry.png")
    if os.path.isdir("/output") or os.access("/", os.W_OK):
        return "/output/entry.png"
    return os.path.join("output", "entry.png")


def main():
    if not os.path.isfile(ASSET):
        sys.stderr.write("missing artwork asset: %s\n" % ASSET)
        return 1
    dest = output_path()
    os.makedirs(os.path.dirname(dest) or ".", exist_ok=True)
    shutil.copyfile(ASSET, dest)
    sys.stderr.write("wrote %s (%d bytes)\n" % (dest, os.path.getsize(dest)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
