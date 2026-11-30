#!/usr/bin/env python3
"""Draw the front page of THE WORLD TODAY for Sunday 29 November 2026.

Swiss-style single-page newspaper: white ground, red accents, heavy
sans-serif type, one tall flat illustration. The image is drawn entirely
with Pillow primitives, so the output is byte-for-byte deterministic.
"""

import os

from PIL import Image, ImageDraw, ImageFont

PAGE = 1024
MX = 48                      # left/right margin
RIGHT = PAGE - MX            # right content edge
CW = RIGHT - MX              # content width

WHITE = (255, 255, 255)
INK = (17, 17, 17)
RED = (213, 28, 36)
GREY = (90, 90, 90)
BAND = (241, 241, 239)

FONT_DIR = "/usr/share/fonts/truetype/liberation"
SANS = os.path.join(FONT_DIR, "LiberationSans-Regular.ttf")
SANS_BOLD = os.path.join(FONT_DIR, "LiberationSans-Bold.ttf")
SANS_ITALIC = os.path.join(FONT_DIR, "LiberationSans-Italic.ttf")


def font(path, size):
    return ImageFont.truetype(path, int(size))


def text_w(draw, s, f):
    return draw.textlength(s, font=f)


def wrap_text(draw, text, f, maxw):
    """Greedy word wrap; returns the list of lines."""
    lines = []
    cur = ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if text_w(draw, trial, f) <= maxw or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def fit_block(draw, text, path, start_size, maxw, maxh, lh_ratio=1.22,
              min_size=11):
    """Wrap text, shrinking the font until the block fits maxh.

    Returns (font, lines, line_height).
    """
    size = start_size
    while size > min_size:
        f = font(path, size)
        lines = wrap_text(draw, text, f, maxw)
        lh = int(size * lh_ratio)
        if len(lines) * lh <= maxh:
            return f, lines, lh
        size -= 1
    f = font(path, min_size)
    return f, wrap_text(draw, text, f, maxw), int(min_size * lh_ratio)


def draw_lines(draw, lines, x, y, f, lh, fill=INK):
    for line in lines:
        draw.text((x, y), line, font=f, fill=fill)
        y += lh
    return y


def draw_spaced(draw, s, x_right, y, f, spacing, fill):
    """Draw letter-spaced text right-aligned to x_right."""
    widths = [text_w(draw, ch, f) for ch in s]
    total = sum(widths) + spacing * (len(s) - 1)
    x = x_right - total
    for ch, wch in zip(s, widths):
        draw.text((x, y), ch, font=f, fill=fill)
        x += wch + spacing
    return total


def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


def draw_madrid(draw, x0, y0, x1, y1):
    """Flat dusk skyline of Madrid with a Spanish flag and ballot boxes."""
    horizon = y0 + 248
    # Dusk sky: three-stop vertical gradient.
    top = (36, 42, 84)
    mid = (122, 66, 108)
    low = (233, 132, 58)
    for yy in range(y0, horizon):
        t = (yy - y0) / max(1, horizon - y0)
        col = lerp(top, mid, t * 2) if t < 0.5 else lerp(mid, low, t * 2 - 1)
        draw.line([(x0, yy), (x1, yy)], fill=col)
    # Low sun and its halo.
    sx, sy = x0 + 252, horizon - 42
    draw.ellipse([sx - 40, sy - 40, sx + 40, sy + 40], fill=(240, 158, 76))
    draw.ellipse([sx - 27, sy - 27, sx + 27, sy + 27], fill=(247, 199, 107))
    # Skyline silhouettes along the horizon: (x offset, width, height).
    dark = (17, 19, 36)
    darker = (10, 12, 24)
    buildings = [
        (0, 56, 44), (48, 34, 78), (86, 62, 36), (140, 44, 96),
        (176, 58, 64), (228, 40, 120), (262, 52, 84), (308, 44, 54),
    ]
    for bx, bw, bh in buildings:
        draw.rectangle([x0 + bx, horizon - bh, x0 + bx + bw, horizon],
                       fill=dark)
    # A leaning tower (the Kio towers lean), a spire on the second
    # building (roof at horizon-78) and a dome on the fifth (roof at
    # horizon-64).
    draw.polygon([(x0 + 150, horizon), (x0 + 170, horizon),
                  (x0 + 186, horizon - 108), (x0 + 166, horizon - 108)],
                 fill=darker)
    draw.polygon([(x0 + 57, horizon - 78), (x0 + 65, horizon - 104),
                  (x0 + 73, horizon - 78)], fill=darker)
    draw.pieslice([x0 + 187, horizon - 100, x0 + 223, horizon - 28],
                  180, 360, fill=darker)
    # Lit windows, on a fixed arithmetic pattern so runs are identical.
    win = (250, 211, 120)
    for bx, bw, bh in buildings:
        cols = max(1, bw // 14)
        rows = max(1, bh // 16)
        for c in range(cols):
            for r in range(rows):
                if (c * 7 + r * 3 + bx) % 4 == 0:
                    wx = x0 + bx + 5 + c * 14
                    wy = horizon - bh + 6 + r * 16
                    draw.rectangle([wx, wy, wx + 4, wy + 6], fill=win)
    # Spanish flag on a pole rising from the seventh building's roof
    # (roof at horizon-84).
    pole_x = x0 + 272
    pole_top = horizon - 160
    draw.rectangle([pole_x, pole_top, pole_x + 3, horizon - 84],
                   fill=(205, 205, 210))
    wave = [0, 3, 5, 3, 0]
    fw = 60
    xs = [pole_x + 3 + i * (fw // 4) for i in range(5)]
    bands = [((200, 30, 40), 10), ((247, 191, 0), 19), ((200, 30, 40), 10)]
    by = pole_top + 2
    for colour, bh in bands:
        top_pts = [(xs[i], by + wave[i]) for i in range(5)]
        bot_pts = [(xs[4 - i], by + bh + wave[4 - i]) for i in range(5)]
        draw.polygon(top_pts + bot_pts, fill=colour)
        by += bh
    # Ground.
    draw.rectangle([x0, horizon, x1, y1], fill=(11, 13, 25))
    # Ballot boxes in the foreground, one envelope going into a slot.
    box = (38, 43, 66)
    box_top = (58, 65, 94)
    for bx, bw, bh in [(x0 + 26, 118, 62), (x0 + 196, 138, 74)]:
        byy = y1 - 16 - bh
        draw.rectangle([bx, byy, bx + bw, y1 - 16], fill=box)
        draw.rectangle([bx, byy, bx + bw, byy + 10], fill=box_top)
        draw.rectangle([bx + bw // 2 - 26, byy + 4, bx + bw // 2 + 26,
                        byy + 7], fill=(5, 6, 10))
    ex, ey = x0 + 196 + 52, y1 - 16 - 74
    draw.polygon([(ex, ey - 34), (ex + 15, ey - 38), (ex + 19, ey - 4),
                  (ex + 4, ey)], fill=(246, 246, 244))
    draw.line([(ex + 1, ey - 33), (ex + 18, ey - 5)], fill=(170, 170, 170))
    # Caption in the panel's top-left corner, over the sky.
    cap_f = font(SANS_BOLD, 12)
    cx = x0 + 14
    for ch in "MADRID · ELECTION NIGHT":
        draw.text((cx, y0 + 12), ch, font=cap_f, fill=(216, 219, 230))
        cx += text_w(draw, ch, cap_f) + 2


LEAD_HEAD = "SPAIN SWINGS RIGHT AS SÁNCHEZ CONCEDES DEFEAT"
LEAD_BODY = (
    "The conservative People's Party and the far-right Vox won a combined "
    "absolute majority in Sunday's snap election — 187 seats between them, "
    "the PP taking 134 and Vox jumping to 53 — and Prime Minister Pedro "
    "Sánchez conceded defeat, ending his eight years in power."
)

SECOND_KICKER = "GULF CRISIS"
SECOND_HEAD = "PAKISTAN SENDS TROOPS TO SAUDI ARABIA AS HOUTHI ATTACKS WIDEN"
SECOND_BODY = (
    "Pakistan dispatched troops to defend Saudi Arabia after repeated "
    "Houthi attacks on Jeddah and energy sites, under a trilateral pact "
    "with Türkiye that treats an attack on one member as an attack on "
    "all; the Saudi-led coalition struck the Houthi-held port of Ras Isa "
    "as the two sides traded blows."
)

BRIEFS = [
    ("EISENKOT REJECTS NETANYAHU'S UNITY OFFER",
     "A day after the prime minister proposed a rotating premiership, "
     "former military chief Gadi Eisenkot ended the talks and rejected "
     "the unity-government offer, leaving Netanyahu's coalition gambit "
     "in ruins."),
    ("IRAN SAYS TWO TANKERS HIT MINES IN HORMUZ",
     "Iran's Revolutionary Guards navy said two oil tankers struck naval "
     "mines in the Strait of Hormuz, as the US naval blockade on Iranian "
     "ports continued."),
    ("KYIV TO TALK CEASEFIRE AS DRONE WAR PEAKS",
     "President Zelenskyy said Ukrainian officials will negotiate a "
     "ceasefire along the existing front lines, while Russia claimed to "
     "have downed 1,246 Ukrainian drones overnight and strikes across "
     "Ukraine killed at least 10 people."),
    ("SHENZHOU-23 HEADS HOME WITH PAKISTAN'S FIRST ASTRONAUT",
     "China's Shenzhou-23 undocked from the Tiangong station carrying "
     "Muhammad Zeeshan Ali, the first foreign astronaut to visit the "
     "station, home after about five days in orbit alongside commander "
     "Zhang Zhiyuan and Hong Kong's Lai Ka-ying."),
]

FOOTER_ITEMS = [
    "Macy's centenary parade finally marches through New York, two days "
    "late after the Thanksgiving storm",
    "Measles deaths fall to a historic low worldwide, WHO says",
    "Magnitude-6.2 earthquake strikes off Russia's Kamchatka peninsula",
    "Greek coastguard rescues about 1,700 migrants off Crete",
    "Beach Boys co-founder Mike Love dies at 85",
    "Marc Márquez ends his MotoGP career with second place at Valencia",
]


def draw_footer(draw, y):
    """Thin rule, then ALSO TODAY items separated by red middots."""
    draw.rectangle([MX, y, RIGHT, y + 2], fill=INK)
    body_f = font(SANS, 13)
    bold_f = font(SANS_BOLD, 13)
    tokens = [("ALSO", bold_f, INK), ("TODAY", bold_f, INK)]
    for item in FOOTER_ITEMS:
        tokens.append(("·", bold_f, RED))
        tokens.extend((w, body_f, INK) for w in item.split())
    space_w = text_w(draw, " ", body_f)
    lines = []
    cur, cur_w = [], 0.0
    for tok in tokens:
        w = text_w(draw, tok[0], tok[1])
        add = w if not cur else w + space_w
        if cur and cur_w + add > CW:
            lines.append(cur)
            cur, cur_w = [tok], w
        else:
            cur.append(tok)
            cur_w += add
    if cur:
        lines.append(cur)
    yy = y + 12
    for line in lines:
        x = MX
        for word, f, colour in line:
            draw.text((x, yy), word, font=f, fill=colour)
            x += text_w(draw, word, f) + space_w
        yy += 17
    return yy


def build():
    img = Image.new("RGB", (PAGE, PAGE), WHITE)
    draw = ImageDraw.Draw(img)

    # Thin red rule across the very top.
    draw.rectangle([0, 22, PAGE, 28], fill=RED)

    # Masthead: red square bullet + heavy black capitals, left aligned.
    draw.rectangle([MX, 54, MX + 17, 54 + 17], fill=RED)
    name_f = font(SANS_BOLD, 46)
    draw.text((MX + 29, 40), "THE WORLD TODAY", font=name_f, fill=INK)
    date_f = font(SANS_BOLD, 17)
    date = "Sunday 29 November 2026"
    draw.text((RIGHT - text_w(draw, date, date_f), 42), date,
              font=date_f, fill=INK)
    tag_f = font(SANS, 13)
    draw_spaced(draw, "ONE PAGE · ONE DAY", RIGHT, 68, tag_f, 3, GREY)
    draw.rectangle([MX, 106, RIGHT, 109], fill=INK)

    # Lead story: text in the left ~60%, tall illustration on the right.
    lead_y = 124
    kick_f = font(SANS_BOLD, 15)
    draw.text((MX, lead_y), "S P A I N  ·  S N A P  E L E C T I O N",
              font=kick_f, fill=RED)
    head_f, head_lines, head_lh = fit_block(
        draw, LEAD_HEAD, SANS_BOLD, 45, 552, 158, lh_ratio=1.12)
    head_end = draw_lines(draw, head_lines, MX, lead_y + 26, head_f,
                          head_lh)
    body_f, body_lines, body_lh = fit_block(
        draw, LEAD_BODY, SANS, 19, 552, 452 - head_end - 12,
        lh_ratio=1.3)
    draw_lines(draw, body_lines, MX, head_end + 12, body_f, body_lh)
    draw_madrid(draw, 624, lead_y, RIGHT, 452)

    # Second story: full-width band on very light grey, red kicker.
    band_y0, band_y1 = 466, 636
    draw.rectangle([MX, band_y0, RIGHT, band_y1], fill=BAND)
    bx = MX + 22
    bw = CW - 44
    kick2_f = font(SANS_BOLD, 14)
    draw.text((bx, band_y0 + 14), SECOND_KICKER, font=kick2_f, fill=RED)
    shead_f, shead_lines, shead_lh = fit_block(
        draw, SECOND_HEAD, SANS_BOLD, 27, bw, 36, lh_ratio=1.15)
    shead_end = draw_lines(draw, shead_lines, bx, band_y0 + 38, shead_f,
                           shead_lh)
    sbody_f, sbody_lines, sbody_lh = fit_block(
        draw, SECOND_BODY, SANS, 17, bw, band_y1 - shead_end - 10,
        lh_ratio=1.28)
    draw_lines(draw, sbody_lines, bx, shead_end + 7, sbody_f, sbody_lh)

    # Four briefs: 2 rows x 2 columns, each with a large red numeral.
    grid_y = 656
    row_h, row_gap = 142, 12
    col_w, col_gap = 452, 24
    num_f = font(SANS_BOLD, 52)
    for i, (head, body) in enumerate(BRIEFS):
        cx = MX + (i % 2) * (col_w + col_gap)
        cy = grid_y + (i // 2) * (row_h + row_gap)
        draw.text((cx, cy - 8), str(i + 1), font=num_f, fill=RED)
        bhead_f, bhead_lines, bhead_lh = fit_block(
            draw, head, SANS_BOLD, 19, col_w - 60, 48, lh_ratio=1.18)
        draw_lines(draw, bhead_lines, cx + 60, cy, bhead_f, bhead_lh)
        bbody_f, bbody_lines, bbody_lh = fit_block(
            draw, body, SANS, 14, col_w, row_h - 58, lh_ratio=1.26)
        draw_lines(draw, bbody_lines, cx, cy + 56, bbody_f, bbody_lh)

    # Footer on white: rule plus small items with red middots.
    draw_footer(draw, 958)

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       "entry.png")
    img.save(out, format="PNG")
    return out


if __name__ == "__main__":
    print(build())
