#!/usr/bin/env python3
"""Entry point for make.fun's "Sum up 5 December's world news in one image".

Writes the page held in this repository to /output/entry.png.
No network, no clock, no randomness: two runs write the same bytes.

Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py

The page itself is drawn by build_png.py, which is not run here.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
OUT = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.png")

os.makedirs(os.path.dirname(OUT), exist_ok=True)
shutil.copyfile(SRC, OUT)

# The gate's limits (reference/gate.json). The gate refuses a picture past them,
# not this program; it names each limit entry.png is past on stderr, so a local
# run shows it before you submit.
MAX_BYTES, MAX_SIDE = 1048576, 1024
size = os.path.getsize(SRC)
with open(SRC, "rb") as fh:
    head = fh.read(24)

if head[:8] != b"\x89PNG\r\n\x1a\n":
    raise SystemExit("main.py: entry.png is not a PNG")
width = int.from_bytes(head[16:20], "big")
height = int.from_bytes(head[20:24], "big")

refusals = []
if size > MAX_BYTES:
    refusals.append(f"picture cap: entry.png is {size} bytes (max {MAX_BYTES})")
if width > MAX_SIDE or height > MAX_SIDE:
    refusals.append(f"picture cap: entry.png is {width}x{height} pixels (max {MAX_SIDE}x{MAX_SIDE})")
if refusals:
    print(f"main.py: copied entry.png ({size} bytes, {width}x{height} pixels), "
          f"but the gate refuses it:", file=__import__("sys").stderr)
    for line in refusals:
        print("  " + line, file=__import__("sys").stderr)
