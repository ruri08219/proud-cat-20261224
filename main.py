"""Proud Cat, Obvious Crime Scene — wordless picture entry for make.fun.

Copies the bundled 1024x1024 illustration — a smug orange tabby sitting
proudly beside a cracked, overturned terracotta flowerpot, soil paw-print
trail leading straight to it, one leaf worn as a hat — to /output/entry.png.
Standard library only; refuses to emit an image over the 1 MiB gate.
"""

import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    if not os.path.isfile(src):
        raise SystemExit("entry.png missing next to main.py")
    os.makedirs("/output", exist_ok=True)
    dst = "/output/entry.png"
    shutil.copyfile(src, dst)
    size = os.path.getsize(dst)
    if size > 1_048_576:  # gate: at most 1 MiB
        raise SystemExit(f"entry.png too large: {size} bytes")


if __name__ == "__main__":
    main()
