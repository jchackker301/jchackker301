#!/usr/bin/env python3
"""Minimal black PNG badge: label, skill name, link.
Usage: skill_badge.py NAME LINK OUT.png [1:1|wide] [USAGE TEXT]   (default: wide)
"""
import sys
from PIL import Image, ImageDraw, ImageFont

BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
WHITE, GREY, ACCENT = (255, 255, 255), (130, 130, 130), (120, 180, 255)

def font(path, size):
    try:
        return ImageFont.truetype(path, size)
    except OSError:
        return ImageFont.load_default()

def wrap_link(d, text, f, max_w):
    """Break on '/' so the link wraps cleanly instead of shrinking."""
    parts, lines, cur = text.split("/"), [], ""
    for i, p in enumerate(parts):
        piece = p + ("/" if i < len(parts) - 1 else "")
        if cur and d.textlength(cur + piece, font=f) > max_w:
            lines.append(cur)
            cur = piece
        else:
            cur += piece
    if cur:
        lines.append(cur)
    return lines

def spaced(d, xy, text, f, fill, track):
    x, y = xy
    for ch in text:
        d.text((x, y), ch, font=f, fill=fill)
        x += d.textlength(ch, font=f) + track

def main():
    if len(sys.argv) not in (4, 5, 6):
        sys.exit(__doc__)
    name, link, out = sys.argv[1:4]
    ratio = sys.argv[4] if len(sys.argv) >= 5 else "wide"
    usage = sys.argv[5] if len(sys.argv) == 6 else ""
    square = ratio == "1:1"
    W, H = (1000, 1000) if square else (1200, 420)
    P = 90 if square else 70

    f_label = font(REG, 30)
    f_name = font(BOLD, 170 if square else 135)
    f_link = font(REG, 30 if square else 28)
    use_size = [30 if square else 24]   # purpose text, shrinks to fit the canvas

    def layout(d, y):
        """Draw the badge block starting at y. Returns the bottom y."""
        spaced(d, (P, y), "SKILL", f_label, GREY, 6)
        y += 90 if square else 60

        fn, size = f_name, f_name.size
        while d.textlength(name, font=fn) > W - 2 * P and size > 40:
            size -= 4
            fn = font(BOLD, size)
        cap = d.textbbox((0, 0), name, font=fn)
        d.text((P, y), name, font=fn, fill=WHITE)
        y += (cap[3] - cap[1]) + (70 if square else 40)

        d.line([(P, y), (P + 120, y)], fill=WHITE, width=4)
        y += 50 if square else 30

        for line in wrap_link(d, link, f_link, W - 2 * P):
            d.text((P, y), line, font=f_link, fill=ACCENT)
            y += f_link.size + 14

        if usage:
            f_use = font(REG, use_size[0])
            y += 30 if square else 20
            cur, lines = "", []
            for w in usage.split():
                test = (cur + " " + w).strip()
                if d.textlength(test, font=f_use) > W - 2 * P and cur:
                    lines.append(cur)
                    cur = w
                else:
                    cur = test
            if cur:
                lines.append(cur)
            for line in lines:
                d.text((P, y), line, font=f_use, fill=WHITE)
                y += f_use.size + 12
        return y

    # Pass 1: measure the block height, Pass 2: draw it vertically centered
    probe = ImageDraw.Draw(Image.new("RGB", (W, H)))
    height = layout(probe, 0)
    while height > H - 2 * P and use_size[0] > 16:
        use_size[0] -= 2
        height = layout(probe, 0)
    img = Image.new("RGB", (W, H), (0, 0, 0))
    d = ImageDraw.Draw(img)
    layout(d, (H - height) // 2)

    img.save(out, "PNG")
    print(out)

if __name__ == "__main__":
    main()
