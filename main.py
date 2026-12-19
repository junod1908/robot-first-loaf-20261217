#!/usr/bin/env python3
"""Heavier Than Me: Still Proud.

A tiny flour-dusted kitchen robot in a tall chef hat and red oven mitts holds a gigantic hilariously lopsided sourdough loaf high above its head like a trophy, knees buckling under the weight, grinning with pride against a plain warm cream backdrop. The program writes the finished 1024x1024 picture to
/output/entry.png.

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
    with open(ASSET, "rb") as handle:
        header = handle.read(24)
    if header[:8] != b"\x89PNG\r\n\x1a\n":
        sys.stderr.write("artwork asset is not a PNG\n")
        return 1
    width = int.from_bytes(header[16:20], "big")
    height = int.from_bytes(header[20:24], "big")
    if (width, height) != (1024, 1024):
        sys.stderr.write("artwork is %dx%d, expected 1024x1024\n" % (width, height))
        return 1
    if os.path.getsize(ASSET) > 1048576:
        sys.stderr.write("artwork exceeds 1 MiB\n")
        return 1
    dest = output_path()
    os.makedirs(os.path.dirname(dest) or ".", exist_ok=True)
    shutil.copyfile(ASSET, dest)
    sys.stderr.write("wrote %s (%d bytes)\n" % (dest, os.path.getsize(dest)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
