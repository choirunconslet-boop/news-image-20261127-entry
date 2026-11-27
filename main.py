#!/usr/bin/env python3
"""News front page for Friday 27 November 2026.

Draws a 1024x1024 newspaper-style image summing up the day's world news.
No network, no randomness: every run writes identical bytes.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = "/output/entry.png"

BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def caption(draw, x, y_bottom, w, head, sub, head_size=30, sub_size=21):
    """Dark caption strip, bottom-aligned to y_bottom, headline + sub-lines."""
    hf, sf = font(BOLD, head_size), font(REG, sub_size)
    lines = wrap(draw, head, hf, w - 24)
    subs = wrap(draw, sub, sf, w - 24)
    hh = len(lines) * (head_size + 6) + len(subs) * (sub_size + 5) + 22
    y = y_bottom - hh
    draw.rectangle([x, y, x + w, y_bottom], fill=(12, 12, 16))
    cy = y + 10
    for ln in lines:
        draw.text((x + 12, cy), ln, font=hf, fill=(255, 255, 255))
        cy += head_size + 6
    for ln in subs:
        draw.text((x + 12, cy), ln, font=sf, fill=(210, 210, 210))
        cy += sub_size + 5
    return hh


def main():
    img = Image.new("RGB", (W, H), (245, 242, 235))
    d = ImageDraw.Draw(img)

    # ---- Masthead ----
    d.rectangle([0, 0, W, 112], fill=(18, 28, 54))
    d.rectangle([0, 112, W, 118], fill=(198, 32, 32))
    d.text((20, 14), "THE WORLD TODAY", font=font(BOLD, 62),
           fill=(255, 255, 255))
    d.text((20, 82), "FRIDAY, 27 NOVEMBER 2026  •  THE DAY IN FIVE STORIES",
           font=font(BOLD, 22), fill=(255, 214, 90))

    # ---- LEAD: Mount Mayon eruption, Philippines ----
    x0, y0, pw, ph = 20, 130, 984, 330
    for i in range(ph):  # dusk sky gradient
        r = int(58 + (214 - 58) * i / ph)
        g = int(52 + (110 - 52) * i / ph)
        b = int(74 + (52 - 74) * i / ph)
        d.line([(x0, y0 + i), (x0 + pw, y0 + i)], fill=(r, g, b))
    # ash plume: wide layered cloud above the crater
    d.ellipse([400, 150, 624, 236], fill=(120, 112, 108))
    d.ellipse([440, 128, 584, 208], fill=(150, 142, 138))
    d.ellipse([470, 118, 554, 176], fill=(180, 172, 168))
    d.polygon([(440, 190), (584, 190), (556, 232), (468, 232)],
              fill=(150, 142, 138))
    # volcano cone
    d.polygon([(330, 460), (512, 210), (694, 460)], fill=(52, 40, 36))
    d.polygon([(470, 262), (512, 210), (554, 262), (530, 300), (494, 300)],
              fill=(230, 90, 30))  # glowing crater
    d.polygon([(494, 300), (530, 300), (560, 380), (540, 380)],
              fill=(240, 120, 40))  # lava flow
    d.polygon([(470, 262), (512, 210), (554, 262), (530, 300), (494, 300)],
              outline=(255, 180, 60), width=2)
    # ground + tiny houses
    d.rectangle([x0, 440, x0 + pw, y0 + ph], fill=(38, 52, 34))
    for hx in (90, 150, 830, 890):
        d.rectangle([hx, 424, hx + 34, 440], fill=(220, 200, 150))
        d.polygon([(hx - 4, 424), (hx + 17, 410), (hx + 38, 424)],
                  fill=(150, 50, 40))
    d.rectangle([x0, y0, x0 + pw, y0 + ph], outline=(18, 28, 54), width=3)
    caption(d, x0, y0 + ph, pw,
                    "MAYON ERUPTS IN THE PHILIPPINES",
                    "Volcano sends ash 3,000 metres into the sky; "
                    "warnings of a larger eruption to come.",
                    head_size=34, sub_size=22)

    # ---- Row 2 ----
    y2, rh = 478, 216
    # Cairo tanker fire
    cx, cw = 20, 484
    d.rectangle([cx, y2, cx + cw, y2 + rh], fill=(24, 16, 14))
    for fx, fh, col in [(60, 90, (240, 110, 20)), (130, 120, (250, 170, 30)),
                        (210, 80, (240, 110, 20)), (300, 110, (250, 170, 30)),
                        (380, 75, (240, 110, 20))]:
        d.polygon([(cx + fx, y2 + rh - 70), (cx + fx + 28, y2 + rh - 70 - fh),
                   (cx + fx + 56, y2 + rh - 70)], fill=col)
    d.rectangle([cx, y2 + rh - 70, cx + cw, y2 + rh], fill=(40, 26, 20))
    for bx in (40, 150, 260, 370):
        d.rectangle([cx + bx, y2 + rh - 108, cx + bx + 70, y2 + rh - 70],
                    fill=(70, 70, 78))
        d.rectangle([cx + bx + 8, y2 + rh - 100, cx + bx + 26, y2 + rh - 88],
                    fill=(255, 200, 90))
    d.rectangle([cx, y2, cx + cw, y2 + rh], outline=(18, 28, 54), width=3)
    caption(d, cx, y2 + rh, cw,
            "CAIRO FIRE: 31 KILLED",
            "Fuel truck overturns on a packed highway and bursts into flames.",
            head_size=27, sub_size=20)

    # North Korea nuclear expansion
    nx = 520
    d.rectangle([nx, y2, nx + cw, y2 + rh], fill=(58, 16, 20))
    d.ellipse([nx + 150, y2 + 30, nx + 330, y2 + 130], fill=(210, 190, 150))
    d.polygon([(nx + 232, y2 + 34), (nx + 252, y2 + 34), (nx + 252, y2 + 96),
               (nx + 232, y2 + 96)], fill=(200, 200, 205))
    d.polygon([(nx + 232, y2 + 34), (nx + 242, y2 + 14), (nx + 252, y2 + 34)],
              fill=(220, 60, 50))
    d.polygon([(nx + 226, y2 + 96), (nx + 232, y2 + 96), (nx + 226, y2 + 112)],
              fill=(220, 60, 50))
    d.polygon([(nx + 252, y2 + 96), (nx + 258, y2 + 96), (nx + 258, y2 + 112)],
              fill=(220, 60, 50))
    d.rectangle([nx, y2 + rh - 56, nx + cw, y2 + rh], fill=(40, 30, 26))
    d.rectangle([nx, y2, nx + cw, y2 + rh], outline=(18, 28, 54), width=3)
    caption(d, nx, y2 + rh, cw,
            "KIM VOWS MORE NUKES",
            "North Korea to expand its arsenal and deploy more tactical warheads.",
            head_size=27, sub_size=20)

    # ---- Row 3 ----
    y3 = 712
    # Ukraine prisoner swap + F-16 sale
    ux = 20
    d.rectangle([ux, y3, ux + cw, y3 + rh], fill=(36, 90, 160))
    d.rectangle([ux, y3, ux + cw, y3 + 108], fill=(52, 120, 200))
    d.rectangle([ux, y3 + 108, ux + cw, y3 + rh], fill=(245, 205, 60))
    # prisoner swap: two big opposing arrows (exchange)
    d.polygon([(ux + 90, y3 + 16), (ux + 330, y3 + 16), (ux + 330, y3 + 6),
               (ux + 394, y3 + 26), (ux + 330, y3 + 46), (ux + 330, y3 + 36),
               (ux + 90, y3 + 36)], fill=(255, 255, 255))
    d.polygon([(ux + 154, y3 + 52), (ux + 394, y3 + 52), (ux + 394, y3 + 72),
               (ux + 154, y3 + 72), (ux + 154, y3 + 82), (ux + 90, y3 + 62),
               (ux + 154, y3 + 42)], fill=(18, 28, 54))
    d.rectangle([ux, y3, ux + cw, y3 + rh], outline=(18, 28, 54), width=3)
    caption(d, ux, y3 + rh, cw,
            "UKRAINE PRISONER SWAP 'SHORTLY'",
            "US envoy signals the war's biggest exchange; US clears a $622m F-16 sale.",
            head_size=26, sub_size=19)

    # Gaza strikes
    gx = 520
    d.rectangle([gx, y3, gx + cw, y3 + rh], fill=(196, 168, 120))
    for bx, by, bw, bh in [(gx + 30, y3 + 60, 90, 60), (gx + 150, y3 + 40, 110, 80),
                           (gx + 300, y3 + 70, 100, 50)]:
        d.rectangle([bx, by, bx + bw, by + bh], fill=(150, 128, 92))
        for wy in range(3):
            d.rectangle([bx + 12, by + 10 + wy * 20, bx + bw - 12, by + 18 + wy * 20],
                        fill=(60, 52, 44))
    # smoke plume rising over the buildings
    d.ellipse([gx + 300, y3 + 8, gx + 380, y3 + 62], fill=(120, 112, 108))
    d.ellipse([gx + 330, y3 - 2, gx + 396, y3 + 44], fill=(150, 142, 138))
    d.rectangle([gx, y3 + rh - 56, gx + cw, y3 + rh], fill=(120, 100, 70))
    d.rectangle([gx, y3, gx + cw, y3 + rh], outline=(18, 28, 54), width=3)
    caption(d, gx, y3 + rh, cw,
            "GAZA STRIKES KILL SEVEN",
            "Israeli fire kills seven Palestinians, including a deputy education minister.",
            head_size=26, sub_size=19)

    # ---- Footer ticker ----
    d.rectangle([0, 946, W, H], fill=(18, 28, 54))
    d.text((20, 958),
           "ALSO TODAY:  SpaceX cleared for up to 1m satellites  •  Thanksgiving storm",
           font=font(BOLD, 21), fill=(255, 255, 255))
    d.text((20, 986),
           "disrupts Macy's parade  •  Indonesia mine flood: 14 dead, 12 missing",
           font=font(BOLD, 21), fill=(255, 214, 90))

    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    img.save(OUT, "PNG", optimize=True)


if __name__ == "__main__":
    main()
