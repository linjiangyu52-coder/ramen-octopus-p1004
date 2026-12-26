"""Eight Arms, One Ramen Pot — entry program.

Writes one square illustration to /output/entry.png: a focused octopus
chef in a white hachimaki headband running a busy ramen kitchen at
night. All eight tentacles work at once — lifting noodles from the big
pot, ladling golden broth, carrying a halved soft egg, sprinkling
scallions, checking the order pad, tasting the broth, ringing the
service bell and sliding a steaming bowl across the counter to a
delighted cat and an elderly customer under warm lantern light.

The illustration ships beside this program as entry.jpg (1024x1024
JPEG, well under the 1 MiB gate); this program validates it and copies
it to the output path the judge reads.
"""

import os
import shutil
import struct

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.jpg")
MAX_BYTES = 1_048_576  # the gate's 1 MiB limit
EXPECTED = (1024, 1024)


def jpeg_size(data: bytes) -> tuple[int, int]:
    """Read (width, height) from a JPEG's start-of-frame segment."""
    if data[:2] != b"\xff\xd8":
        raise ValueError("entry.jpg is not a JPEG file")
    pos = 2
    while pos + 4 <= len(data):
        if data[pos] != 0xFF:
            raise ValueError(f"corrupt JPEG segment at byte {pos}")
        marker = data[pos + 1]
        if marker in (0xC0, 0xC1, 0xC2):  # start of frame
            height, width = struct.unpack(">HH", data[pos + 5 : pos + 9])
            return width, height
        length = struct.unpack(">H", data[pos + 2 : pos + 4])[0]
        pos += 2 + length
    raise ValueError("no start-of-frame segment found in entry.jpg")


def main() -> None:
    with open(SOURCE, "rb") as fh:
        data = fh.read()
    assert len(data) <= MAX_BYTES, f"entry.jpg is {len(data)} bytes, over 1 MiB"
    size = jpeg_size(data)
    assert size == EXPECTED, f"entry.jpg is {size}, expected {EXPECTED}"

    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SOURCE, target)
    print(f"wrote {len(data)} bytes ({size[0]}x{size[1]}) to {target}")


if __name__ == "__main__":
    main()
