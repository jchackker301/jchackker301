#!/usr/bin/env python3
"""Render a black PNG box showing a skill name and its link.
Usage: skill_badge.py NAME LINK OUT.png [1:1|wide]  (default wide)
"""
import sys
from PIL import Image, ImageDraw, ImageFont

FONT_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT_R = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

def font(path, size):
    try:
        return ImageFont.truetype(path, size)
    except OSError:
        return ImageFont.load_default()

def main():
    if len(sys.argv) not in (4, 5):
        sys.exit(__doc__)
    name, link, out = sys.argv[1:4]
    ratio = sys.argv[4] if len(sys.argv) == 5 else "wide"
    W, H, PAD = (1000, 1000, 60) if ratio == "1:1" else (900, 260, 40)
    img = Image.new("RGB", (W, H), (0, 0, 0))
    d = ImageDraw.Draw(img)
    d.rectangle([4, 4, W - 5, H - 5], outline=(255, 255, 255), width=3)
    f_name = font(FONT_B, 110 if ratio == "1:1" else 64)
    size = 44 if ratio == "1:1" else 30
    while size > 12 and d.textlength(link, font=font(FONT_R, size)) > W - 2 * PAD:
        size -= 1
    f_link = font(FONT_R, size)
    if ratio == "1:1":
        d.text((W // 2, H // 2 - 60), name, font=f_name, fill=(255, 255, 255), anchor="mm")
        d.text((W // 2, H // 2 + 60), link, font=f_link, fill=(120, 180, 255), anchor="mm")
    else:
        d.text((PAD, 60), name, font=f_name, fill=(255, 255, 255))
        d.text((PAD, 160), link, font=f_link, fill=(120, 180, 255))
    img.save(out, "PNG")
    print(out)

if __name__ == "__main__":
    main()
