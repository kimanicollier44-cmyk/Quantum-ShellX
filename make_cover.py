#!/usr/bin/env python3
"""Quantum-ShellX cover: deterministic 2736x912 PNG.

Concentric shells: Device (inner) → Router → Internet/Cloud → Server,
inside one outer Quantum Shell ring. Regenerate: python3 make_cover.py
"""
import hashlib
import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 2736, 912
img = Image.new("RGB", (W, H), (6, 8, 20))
d = ImageDraw.Draw(img, "RGBA")
for x in range(0, W, 8):
    t = x / W
    d.line([(x, 0), (x, H)], fill=(6 + int(14 * t), 8 + int(18 * t), 20 + int(42 * t)))
for i in range(80):  # deterministic quantum dots
    h = hashlib.sha256(f"qdot-{i}".encode()).digest()
    cx, cy, r = h[0] * 10 % W, h[1] * 3 % H, 4 + h[2] % 10
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=(140, 160, 255, 110), width=2)
# concentric shell rings on the right
cx, cy = 2280, 456
for r, col in [(400, (142, 117, 178)), (310, (0, 102, 204)), (225, (36, 150, 237)), (145, (255, 190, 90))]:
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=col, width=10)
try:
    big = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 145)
    mid = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 56)
    small = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 40)
except Exception:
    big = mid = small = ImageFont.load_default()
d.text((90, 70), "QUANTUM-SHELLX", font=big, fill=(255, 255, 255))
d.text((90, 240), "The Nested Quantum Shell Network Framework", font=mid, fill=(160, 180, 255))
lines = [
    "1  DEVICE SHELL — computers - phones - IoT - sensors",
    "2  ROUTER SHELL — routing - switching - access - traffic control",
    "3  INTERNET / CLOUD SHELL — transit - DNS - CDN - cloud services",
    "4  SERVER SHELL — data - apps - AI - storage - processing",
]
for i, line in enumerate(lines):
    d.text((90, 370 + i * 62), line, font=small, fill=(225, 233, 246))
for i, (label, col) in enumerate([("PROCEED", (46, 160, 90)), ("CONDITIONAL", (200, 150, 40)), ("HOLD", (190, 60, 60))]):
    x = 90 + i * 540
    d.rounded_rectangle([x, 660, x + 480, 748], radius=26, fill=col)
    d.text((x + 32, 684), label, font=small, fill=(255, 255, 255))
d.text((90, 800), "4 shells - 24 nodes - 8 flows - sha256-sealed ledger - live calls = 0", font=small, fill=(170, 185, 205))
out = os.path.join(HERE, "assets", "cover.png")
os.makedirs(os.path.dirname(out), exist_ok=True)
img.save(out)
print(out, img.size)
