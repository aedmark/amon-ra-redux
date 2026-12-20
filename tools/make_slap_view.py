#!/usr/bin/env python3
"""Build the 60s comic-style SLAP! starburst as a loose SCI1.1 VGA view patch."""

from __future__ import annotations

import argparse
import base64
import math
import struct
from pathlib import Path

from make_podium_view import PALETTE_B64


WIDTH = 62
HEIGHT = 38
TRANSPARENT = 255

# Palette 999 global color indices (0..63) from PALETTE_B64:
BLACK = 0     # (  0,   0,   0) outline & letter shadow
WHITE = 8     # (219, 227, 255) highlight flash
RED_DARK = 10 # (151,  27,  27) letter lower shade
RED = 12      # (219,  39,  39) bold comic lettering
YELLOW = 28   # (243, 243,  55) starburst fill
ORANGE = 31   # (227, 151,  83) starburst rim spikes


# Crisp 7-tall bitmap glyphs for bold comic "SLAP!"
GLYPHS: dict[str, list[str]] = {
    "S": [
        ".####.",
        "##..##",
        "##....",
        ".####.",
        "....##",
        "##..##",
        ".####.",
    ],
    "L": [
        "##...",
        "##...",
        "##...",
        "##...",
        "##...",
        "##...",
        "#####",
    ],
    "A": [
        "..##..",
        ".####.",
        "##..##",
        "##..##",
        "######",
        "##..##",
        "##..##",
    ],
    "P": [
        "#####.",
        "##..##",
        "##..##",
        "#####.",
        "##....",
        "##....",
        "##....",
    ],
    "!": [
        "##",
        "##",
        "##",
        "##",
        "..",
        "##",
        "##",
    ],
}


def point_in_poly(x: float, y: float, poly: list[tuple[float, float]]) -> bool:
    inside = False
    n = len(poly)
    for i in range(n):
        x1, y1 = poly[i]
        x2, y2 = poly[(i + 1) % n]
        if ((y1 > y) != (y2 > y)) and (x < (x2 - x1) * (y - y1) / (y2 - y1) + x1):
            inside = not inside
    return inside


def build_starburst(cx: float, cy: float, rx_out: float, ry_out: float, rx_in: float, ry_in: float, spikes: int) -> list[tuple[float, float]]:
    pts: list[tuple[float, float]] = []
    total = spikes * 2
    for i in range(total):
        angle = (2.0 * math.pi * i) / total - math.pi / 2.0
        # Slight alternating spike lengths for energetic 60s comic feel
        if i % 2 == 0:
            jitter = 1.0 + (0.09 if (i // 2) % 2 == 0 else -0.05)
            rx, ry = rx_out * jitter, ry_out * jitter
        else:
            rx, ry = rx_in, ry_in
        pts.append((cx + math.cos(angle) * rx, cy + math.sin(angle) * ry))
    return pts


def draw_slap() -> list[list[int]]:
    """Draw a 62x38 60s Batman comic starburst with bold red 'SLAP!' text."""
    grid = [[TRANSPARENT for _ in range(WIDTH)] for _ in range(HEIGHT)]

    cx, cy = (WIDTH - 1) / 2.0, (HEIGHT - 1) / 2.0
    outer = build_starburst(cx, cy, 30.0, 18.0, 20.0, 11.5, spikes=12)
    mid = build_starburst(cx, cy, 27.5, 16.0, 18.0, 10.2, spikes=12)
    inner = build_starburst(cx, cy, 24.5, 14.0, 16.0, 8.8, spikes=12)

    # Layer 1: jagged starburst (black outline -> orange rim -> yellow fill -> subtle white core)
    for y in range(HEIGHT):
        for x in range(WIDTH):
            if point_in_poly(x + 0.5, y + 0.5, outer):
                grid[y][x] = BLACK
            if point_in_poly(x + 0.5, y + 0.5, mid):
                grid[y][x] = ORANGE
            if point_in_poly(x + 0.5, y + 0.5, inner):
                grid[y][x] = YELLOW

    # Add a thin comic black border between yellow fill and orange rim for crispness
    ring_pixels: list[tuple[int, int]] = []
    for y in range(1, HEIGHT - 1):
        for x in range(1, WIDTH - 1):
            if grid[y][x] == BLACK:
                continue
            if grid[y][x] == YELLOW:
                neighbors = (grid[y - 1][x], grid[y + 1][x], grid[y][x - 1], grid[y][x + 1])
                if any(n == TRANSPARENT for n in neighbors):
                    ring_pixels.append((x, y))
    for x, y in ring_pixels:
        grid[y][x] = BLACK

    # Subtle bright white rays around center behind text
    for y in range(12, 26):
        for x in range(11, 51):
            if grid[y][x] == YELLOW and ((x - cx) ** 2 / 360.0 + (y - cy) ** 2 / 48.0) < 0.72:
                grid[y][x] = WHITE

    # Layer 2: render "SLAP!" scaled 1x horizontally & 2x vertically (29w x 14h)
    text = "SLAP!"
    glyph_w = [len(GLYPHS[ch][0]) for ch in text]
    spacing = 2
    total_w = sum(glyph_w) + spacing * (len(text) - 1)
    scale_y = 2  # 14 px tall
    start_x = (WIDTH - total_w) // 2
    start_y = (HEIGHT - 7 * scale_y) // 2 + 1

    # Build raw text mask with slight comic slant (-1 px per 6 rows)
    text_pixels: set[tuple[int, int]] = set()
    cur_x = start_x
    for ch in text:
        rows = GLYPHS[ch]
        for gy, row in enumerate(rows):
            for sy in range(scale_y):
                py = start_y + gy * scale_y + sy
                # Mild comic upward tilt on right side
                tilt_y = py - int((cur_x - start_x) * 0.08)
                for gx, c in enumerate(row):
                    if c == "#":
                        px = cur_x + gx
                        if 0 <= px < WIDTH and 0 <= tilt_y < HEIGHT:
                            text_pixels.add((px, tilt_y))
        cur_x += len(rows[0]) + spacing

    # Comic drop shadow (black, shifted +1,+1 and +2,+1)
    for px, py in text_pixels:
        for dx, dy in ((1, 1), (2, 1), (1, 2)):
            sx, sy = px + dx, py + dy
            if 0 <= sx < WIDTH and 0 <= sy < HEIGHT:
                grid[sy][sx] = BLACK

    # Thin black outline around letters
    for px, py in text_pixels:
        for dx, dy in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            ox, oy = px + dx, py + dy
            if 0 <= ox < WIDTH and 0 <= oy < HEIGHT and (ox, oy) not in text_pixels:
                grid[oy][ox] = BLACK

    # Fill letters bright red with darker bottom shade
    for px, py in text_pixels:
        grid[py][px] = RED_DARK if py > int(cy) + 2 else RED

    return grid


def encode_view(pixels: list[list[int]]) -> bytes:
    """Encode one loop/one cel using SCI1.1 split-RLE with row-bounded scanlines."""
    rle = bytes([WIDTH] * HEIGHT)
    literals = bytes(pixel for row in pixels for pixel in row)
    palette = base64.b64decode(PALETTE_B64)

    view_header_size = 18
    loop_header_size = 16
    cel_header_size = 36
    cel_header_offset = view_header_size + loop_header_size
    palette_offset = cel_header_offset + cel_header_size
    rle_offset = palette_offset + len(palette)
    literal_offset = rle_offset + len(rle)

    view_header = struct.pack(
        "<HBBBBHIBBHH",
        view_header_size - 2,
        1,  # loop count
        0,  # scalable
        1,
        0,  # 320x200 native resolution
        1,  # total non-mirrored cels
        palette_offset,
        loop_header_size,
        cel_header_size,
        0,
        0,
    )
    loop_header = struct.pack(
        "<BBBBIII",
        0xFF,
        0,
        1,
        0xFF,
        0x03FFFFFF,
        0,
        cel_header_offset,
    )
    cel_header = struct.pack(
        "<HHhhBBBBIIIIII",
        WIDTH,
        HEIGHT,
        0,
        0,
        TRANSPARENT,
        0x0A,
        0,
        0,
        len(rle) + len(literals),
        len(rle),
        0,
        rle_offset,
        literal_offset,
        0,
    )

    patch_header = bytes((0x80, 0x80)) + bytes(24)
    return patch_header + view_header + loop_header + cel_header + palette + rle + literals


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("LB2/729.V56"),
        help="loose view patch to create (default: LB2/729.V56)",
    )
    args = parser.parse_args()
    grid = draw_slap()
    data = encode_view(grid)
    args.output.write_bytes(data)
    print(f"built {args.output} ({len(data)} bytes, {WIDTH}x{HEIGHT})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
