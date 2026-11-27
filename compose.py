#!/usr/bin/env python3
"""Build the front page for Thursday 26 November 2026.

Draws a one-page newspaper front page (1024x1024 PNG) from three
illustrations generated in this session plus typeset headlines and
summaries. Deterministic: no timestamps, no randomness, fixed fonts.
"""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

W, H = 1024, 1024
PAPER = (247, 243, 234)
INK = (18, 18, 18)
NAVY = (20, 33, 61)
RULE = (120, 110, 95)
GREY = (90, 86, 78)
ACCENT = (158, 32, 24)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap returning a list of lines that fit max_w."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(draw, x, y, max_w, text, fnt, fill, leading):
    lines = wrap(draw, text, fnt, max_w)
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def cover(im, w, h):
    """Centre-crop an image to exactly w x h."""
    iw, ih = im.size
    scale = max(w / iw, h / ih)
    nw, nh = int(iw * scale + 0.5), int(ih * scale + 0.5)
    im = im.resize((nw, nh), Image.LANCZOS)
    left = (nw - w) // 2
    top = (nh - h) // 2
    return im.crop((left, top, left + w, top + h))


def kicker(draw, x, y, text):
    f = font(SANS_B, 15)
    draw.text((x, y), text, font=f, fill=ACCENT)
    return y + 21


def main():
    page = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(page)

    # ---- masthead -------------------------------------------------
    d.rectangle([0, 0, W, 118], fill=NAVY)
    d.text((512, 14), "THE WORLD", font=font(SERIF_B, 58),
           fill=(247, 243, 234), anchor="ma")
    d.text((512, 84), "Thursday 26 November 2026  ·  The day's world news in one page",
           font=font(SANS, 19), fill=(205, 198, 180), anchor="ma")
    d.line([28, 132, 996, 132], fill=RULE, width=2)

    # ---- lead story: Kuwait ---------------------------------------
    lx, lw = 28, 600
    kuwait = cover(Image.open(os.path.join(HERE, "assets", "kuwait.webp")), lw, 296)
    page.paste(kuwait, (lx, 146))
    y = kicker(d, lx, 452, "KUWAIT  ·  THE GULF")
    y = para(d, lx, y, lw,
             "Drones over Kuwait kill two Italians",
             font(SERIF_B, 31), INK, 36)
    y = para(d, lx, y + 4, lw,
             "Iranian drones struck an air-defence station, killing two "
             "Italian technicians and wounding two more. Kuwait and Italy "
             "blame Iran; Tehran denies any role.",
             font(SANS, 15), (52, 50, 46), 20)

    # ---- right column: ECB, then Cairo ----------------------------
    rx, rw = 652, 344
    ecb = cover(Image.open(os.path.join(HERE, "assets", "ecb.webp")), rw, 150)
    page.paste(ecb, (rx, 146))
    y = kicker(d, rx, 304, "EUROPE  ·  FRANKFURT")
    y = para(d, rx, y, rw,
             "Spain's de Cos to lead the ECB",
             font(SERIF_B, 22), INK, 26)
    y = para(d, rx, y + 3, rw,
             "EU leaders chose Pablo Hernández de Cos to succeed Christine "
             "Lagarde in February.",
             font(SANS, 13), (52, 50, 46), 17)

    cairo = cover(Image.open(os.path.join(HERE, "assets", "cairo.webp")), rw, 150)
    page.paste(cairo, (rx, 424))
    y = kicker(d, rx, 582, "EGYPT  ·  CAIRO")
    y = para(d, rx, y, rw,
             "31 die in Cairo tanker fire",
             font(SERIF_B, 22), INK, 26)
    y = para(d, rx, y + 3, rw,
             "A tanker crashed and exploded on Cairo's Ring Road, setting "
             "27 vehicles alight; 21 more were hurt.",
             font(SANS, 13), (52, 50, 46), 17)

    # ---- second row: three text stories ---------------------------
    d.line([28, 700, 996, 700], fill=RULE, width=2)
    cols = [
        ("MIDDLE EAST", "Gaza strikes and Houthi raids lift oil",
         "Israeli strikes in Gaza killed Hamas officials for a third "
         "night, as the Houthis said they hit two Saudi ports. Oil rose "
         "on supply fears."),
        ("UNITED STATES", "Storm halts Thanksgiving parade",
         "New York's Macy's Thanksgiving Day Parade was postponed for "
         "the first time in its 100-year history as a storm swept the "
         "north-east."),
        ("BRITAIN", "Migration falls to lowest since 1997",
         "UK net migration dropped to 77,000 in the year to June 2026, "
         "the lowest since 1997 outside the pandemic, official figures "
         "showed."),
    ]
    col_w, gap = 304, 28
    for i, (kick, head, body) in enumerate(cols):
        x = 28 + i * (col_w + gap)
        y = kicker(d, x, 716, kick)
        y = para(d, x, y, col_w, head, font(SERIF_B, 19), INK, 23)
        para(d, x, y + 3, col_w, body, font(SANS, 13), (52, 50, 46), 17)

    # ---- briefs ----------------------------------------------------
    d.line([28, 872, 996, 872], fill=RULE, width=2)
    d.text((28, 884), "ALSO TODAY", font=font(SANS_B, 14), fill=ACCENT)
    briefs = [
        "Ibiza — A diesel tanker carrying 7,000 tonnes capsized; one crew member died.",
        "Bangkok — Seven hurt, four critically, in a blast at an oil depot.",
        "Congo — Ebola cases pass 12,000, the second-largest outbreak on record.",
        "Ukraine — Russia fired ballistic missiles and drones overnight, killing at least three.",
    ]
    y = 904
    for b in briefs:
        d.text((48, y), "•", font=font(SANS_B, 13), fill=ACCENT)
        para(d, 66, y, 930, b, font(SANS, 13), (52, 50, 46), 16)
        y += 16

    d.text((512, 1000), "All events of Thursday 26 November 2026  ·  Reuters · AP · CNN · Al Jazeera",
           font=font(SANS, 11), fill=GREY, anchor="ma")

    page.save(OUT, "PNG", optimize=True)
    print("wrote", OUT, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    main()
