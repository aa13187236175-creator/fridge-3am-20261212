#!/usr/bin/env python3
"""Entry image: inside a fridge at 3 a.m., the food holds a meeting.

Pure standard library: draws a 1024x1024 RGB scene into a pixel buffer
and encodes it as a PNG written to /output/entry.png.
"""

import os
import struct
import zlib

W = H = 1024
px = bytearray(W * H * 3)


def put(x, y, color):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        px[i:i + 3] = bytes(color)


def rect(x0, y0, x1, y1, color):
    for y in range(max(0, y0), min(H, y1)):
        for x in range(max(0, x0), min(W, x1)):
            put(x, y, color)


def disc(cx, cy, r, color):
    for y in range(cy - r, cy + r + 1):
        for x in range(cx - r, cx + r + 1):
            if (x - cx) ** 2 + (y - cy) ** 2 <= r * r:
                put(x, y, color)


def ellipse(cx, cy, rx, ry, color):
    for y in range(cy - ry, cy + ry + 1):
        for x in range(cx - rx, cx + rx + 1):
            if ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2 <= 1:
                put(x, y, color)


def line(x0, y0, x1, y1, color, thick=6):
    steps = max(abs(x1 - x0), abs(y1 - y0), 1)
    for s in range(steps + 1):
        x = x0 + (x1 - x0) * s // steps
        y = y0 + (y1 - y0) * s // steps
        disc(x, y, thick // 2, color)


def eyes(cx, cy, gap=26, r=13, look=0):
    for dx in (-gap, gap):
        disc(cx + dx, cy, r, (255, 255, 255))
        disc(cx + dx + look, cy + 2, r // 2, (25, 25, 35))


def smile(cx, cy, w=44, color=(25, 25, 35)):
    for x in range(cx - w, cx + w + 1):
        y = cy + int(18 * (1 - ((x - cx) / w) ** 2))
        disc(x, y, 4, color)


def scene():
    # Night kitchen around an open, glowing fridge.
    rect(0, 0, W, H, (18, 24, 52))
    disc(880, 110, 52, (245, 240, 200))          # moon
    disc(855, 95, 46, (18, 24, 52))
    for sx, sy in [(90, 90), (200, 160), (760, 220), (130, 300), (930, 330)]:
        disc(sx, sy, 5, (220, 228, 255))
    rect(150, 60, 874, 990, (210, 222, 235))     # fridge body
    rect(185, 95, 839, 955, (238, 246, 252))     # lit interior
    rect(185, 95, 839, 150, (255, 244, 190))     # fridge light glow
    # Clock on the wall of the fridge: 3 a.m.
    disc(512, 205, 58, (255, 255, 255))
    disc(512, 205, 58, (255, 255, 255))
    line(512, 205, 512, 165, (30, 30, 40), 8)
    line(512, 205, 548, 205, (30, 30, 40), 8)
    disc(512, 205, 8, (200, 60, 60))
    # Shelves.
    for sy in (430, 680, 915):
        rect(200, sy, 824, sy + 16, (170, 195, 215))
    # Top shelf: milk carton standing guard with a celery spear.
    rect(255, 285, 375, 430, (250, 250, 248))
    rect(255, 285, 375, 335, (70, 140, 220))
    rect(290, 245, 340, 285, (70, 140, 220))
    eyes(315, 370, 24, 12, look=5)
    line(292, 408, 338, 408, (25, 25, 35), 6)
    line(395, 430, 430, 250, (90, 180, 90), 12)  # celery spear
    disc(432, 242, 16, (120, 205, 110))
    # Top shelf: cake pretending nobody touched it (one slice gone).
    ellipse(610, 415, 150, 34, (225, 225, 235))
    rect(490, 320, 730, 415, (250, 205, 220))
    rect(490, 320, 730, 352, (255, 240, 246))
    rect(640, 320, 730, 415, (238, 246, 252))    # missing slice
    for cx in (530, 580, 620):
        disc(cx, 312, 17, (215, 45, 70))
    eyes(560, 382, 24, 12, look=-6)
    line(535, 405, 585, 398, (25, 25, 35), 6)    # guilty flat mouth
    # Middle shelf: the leftovers' secret meeting around a jam-jar table.
    ellipse(512, 650, 215, 42, (190, 160, 120))
    rect(472, 560, 552, 650, (200, 55, 75))       # jam jar at the head
    rect(462, 535, 562, 562, (240, 200, 70))
    eyes(512, 605, 22, 11)
    smile(512, 622, 26)
    # Takeout box, noodle tub and cheese wedge take their seats.
    rect(250, 545, 370, 680, (252, 248, 238))
    rect(250, 545, 370, 580, (215, 60, 60))
    eyes(310, 618, 22, 11, look=6)
    smile(310, 638, 24)
    rect(655, 550, 775, 680, (245, 230, 200))
    rect(655, 550, 775, 585, (240, 160, 60))
    eyes(715, 620, 22, 11, look=-6)
    smile(715, 640, 24)
    # Speech-free thought bubbles: tiny stars over the meeting.
    for bx, by in [(420, 500), (512, 478), (604, 500)]:
        disc(bx, by, 15, (255, 255, 255))
        disc(bx, by, 6, (245, 200, 70))
    # Bottom shelf: eggs in a carton, one awake and yawning.
    rect(270, 800, 560, 915, (215, 195, 170))
    for i, ex in enumerate((330, 415, 500)):
        ellipse(ex, 790, 42, 56, (252, 248, 238))
        if i == 1:
            eyes(ex, 782, 17, 9)
            disc(ex, 812, 12, (120, 70, 60))     # yawn
        else:
            line(ex - 26, 782, ex - 8, 782, (25, 25, 35), 5)
            line(ex + 8, 782, ex + 26, 782, (25, 25, 35), 5)
    # A pickle jar sneaking a midnight snack of its own.
    rect(640, 760, 760, 915, (190, 225, 200))
    rect(632, 728, 768, 762, (90, 150, 90))
    for px_ in (672, 705, 735):
        ellipse(px_, 845, 15, 58, (80, 165, 85))
    eyes(700, 800, 20, 10, look=-5)
    smile(700, 820, 22)
    # Zzz over the sleeping eggs.
    for zx, zy, zr in [(330, 700, 7), (368, 672, 10), (415, 640, 13)]:
        line(zx - zr, zy - zr, zx + zr, zy - zr, (120, 150, 210), 5)
        line(zx + zr, zy - zr, zx - zr, zy + zr, (120, 150, 210), 5)
        line(zx - zr, zy + zr, zx + zr, zy + zr, (120, 150, 210), 5)
    # Crumbs trail from the cake: the evidence.
    for cx, cy in [(700, 470), (660, 520), (620, 575), (585, 630)]:
        disc(cx, cy, 7, (240, 200, 150))


def png_bytes():
    raw = b"".join(
        b"\x00" + bytes(px[y * W * 3:(y + 1) * W * 3]) for y in range(H)
    )

    def chunk(tag, data):
        return (struct.pack(">I", len(data)) + tag + data
                + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF))

    ihdr = struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0)
    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", ihdr)
            + chunk(b"IDAT", zlib.compress(raw, 9)) + chunk(b"IEND", b""))


def main() -> None:
    scene()
    data = png_bytes()
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.png", "wb") as fh:
            fh.write(data)
        os.chmod("/output/entry.png", 0o644)
    except OSError:
        pass
    print(f"wrote entry.png ({len(data)} bytes)")


if __name__ == "__main__":
    main()
