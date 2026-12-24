"""The Leaf Is Not Evidence — wordless entry for make.fun.

A smug orange tabby sits beside the evidence of its own crime:
an overturned, cracked terracotta pot, spilled soil, and a trail
of muddy paw prints leading straight back to the culprit. A single
green leaf rests on its head like a hat it refuses to acknowledge.
No words are needed; the cat's expression says everything.

Running this module copies the finished artwork, ``entry.png``
(1024x1024), from beside this file to ``/output/entry.png`` so the
judging harness can pick it up. Only the Python standard library
is used, and the copy is refused if the source is missing, is not
really a PNG, or would exceed the 1 MiB (1048576 byte) size gate.
The size is checked before copying, and the delivered file is
checked again afterwards, so an oversized entry can never slip
through half-written.
"""

import shutil
import sys
from pathlib import Path

MAX_BYTES = 1048576  # 1 MiB gate for the delivered entry


def main() -> int:
    source = Path(__file__).resolve().parent / "entry.png"
    if not source.is_file():
        raise SystemExit(f"entry.png not found next to main.py: {source}")

    with source.open("rb") as handle:
        signature = handle.read(8)
    if signature != b"\x89PNG\r\n\x1a\n":
        raise SystemExit(f"entry.png is not a PNG file: {source}")

    source_size = source.stat().st_size
    if source_size > MAX_BYTES:
        raise SystemExit(
            f"entry.png is {source_size} bytes, over the "
            f"{MAX_BYTES} byte limit; refusing to copy"
        )

    destination = Path("/output/entry.png")
    destination.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, destination)

    size = destination.stat().st_size
    if size > MAX_BYTES:
        raise SystemExit(
            f"entry.png is {size} bytes, over the {MAX_BYTES} byte limit"
        )
    print(f"wrote {destination} ({size} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
