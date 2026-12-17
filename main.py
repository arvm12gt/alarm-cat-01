"""World's Worst Alarm Clock: Wake the Cat.

The entry image: a huge sleepy orange tabby sprawled on top of a small
twin-bell alarm clock, pinning both bells down with paw and tail while the
clock strains, sweats, and rings a tiny hand bell as a last resort.
No text anywhere; the joke is the cat using the alarm as a pillow.
"""

import hashlib
import os
import shutil
import struct

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")
TARGET = "/output/entry.png"
MAX_BYTES = 1_048_576  # 1 MiB gate
EXPECTED_SIZE = (1024, 1024)


def png_dimensions(path):
    with open(path, "rb") as fh:
        header = fh.read(24)
    if header[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("entry.png is not a PNG")
    width, height = struct.unpack(">II", header[16:24])
    return width, height


def sha256(path):
    digest = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main():
    size = os.path.getsize(SOURCE)
    if size > MAX_BYTES:
        raise ValueError(f"entry.png is {size} bytes, over the 1 MiB gate")
    dims = png_dimensions(SOURCE)
    if dims != EXPECTED_SIZE:
        raise ValueError(f"entry.png is {dims}, expected {EXPECTED_SIZE}")

    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(SOURCE, TARGET)

    if sha256(SOURCE) != sha256(TARGET):
        raise ValueError("copied image does not match the source")
    print(f"wrote {TARGET}: {size} bytes, {dims[0]}x{dims[1]}")


if __name__ == "__main__":
    main()
