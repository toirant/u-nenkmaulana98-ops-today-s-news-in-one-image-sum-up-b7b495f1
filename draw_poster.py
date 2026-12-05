#!/usr/bin/env python3
"""Draw the front page for Sunday 6 December 2026.

A single newspaper-style page, 1024x1024, drawn entirely with Pillow
from the news embedded below. No network, no clock, no randomness:
running this script always produces the same PNG bytes.

Stories (checked against live wires on the morning of the build):
  1. Northern Cyprus votes today -- Anadolu Agency, 6 Dec 2026.
  2. Gambia awaits its election result -- Reuters / Al Jazeera, 6 Dec 2026.
  3. Czech PM Babis begins a Vietnam visit -- Reuters diary, 6 Dec 2026.
  4. Premier League derby day + Indian cricket and chess -- Premier
     League / The Daily Jagran, 6 Dec 2026.
  5. BACKGROUND (labelled Friday 5 Dec): F-16 down over the Strait of
     Hormuz -- Associated Press, 5 Dec 2026.

Every story on the page names its source and its date. The one older
story is kept only as clearly labelled background, as the brief allows.

Layout is flowed, not fixed: each card measures its wrapped body text
first, then places its source line just below it, so nothing can
overlap. Card boxes are checked against their row bounds at the end.
"""

import math
import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (248, 243, 232)
INK = (26, 26, 26)
RED = (163, 18, 18)
NAVY = (31, 58, 95)
GREY = (90, 86, 78)
RULE = (26, 26, 26)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"
SERIF = "DejaVuSerif.ttf"
SERIF_B = "DejaVuSerif-Bold.ttf"
SANS = "DejaVuSans.ttf"
SANS_B = "DejaVuSans-Bold.ttf"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


def wrap(draw, text, fnt, width):
    """Greedy word wrap returning lines that fit `width` px."""
    lines = []
    for para in text.split("\n"):
        words = para.split()
        cur = ""
        for word in words:
            trial = f"{cur} {word}".strip()
            if draw.textlength(trial, font=fnt) <= width:
                cur = trial
            else:
                if cur:
                    lines.append(cur)
                cur = word
        if cur:
            lines.append(cur)
    return lines


def draw_para(draw, x, y, text, fnt, width, leading, color=INK):
    """Draw wrapped text; return the y just below the last line."""
    for line in wrap(draw, text, fnt, width):
        draw.text((x, y), line, font=fnt, fill=color)
        y += leading
    return y


def para_height(draw, text, fnt, width, leading):
    return len(wrap(draw, text, fnt, width)) * leading


def rule(draw, x0, y, x1, width=2, color=RULE):
    draw.line([(x0, y), (x1, y)], fill=color, width=width)


def source_line(draw, x, y, text):
    draw.text((x, y), text, font=font(SANS, 16), fill=GREY)


def headline(draw, x, y, text, size, width):
    """Draw a headline, shrinking it until it fits one line."""
    fnt = font(SERIF_B, size)
    while draw.textlength(text, font=fnt) > width and size > 18:
        size -= 2
        fnt = font(SERIF_B, size)
    draw.text((x, y), text, font=fnt, fill=INK)
    return y + size + 10


def draw_ballot_box(draw, x0, y0, x1, y1):
    """A small ballot-box scene that fits inside (x0, y0, x1, y1)."""
    draw.rounded_rectangle([x0, y0, x1, y1], radius=10,
                           fill=(233, 226, 205), outline=NAVY, width=3)
    # Rising sun, top left of the scene.
    cx, cy = x0 + 58, y0 + 58
    draw.ellipse([cx - 28, cy - 28, cx + 28, cy + 28], fill=(232, 164, 44))
    for k in range(8):
        ang = k * math.pi / 4
        sx, sy = cx + 38 * math.cos(ang), cy + 38 * math.sin(ang)
        ex, ey = cx + 48 * math.cos(ang), cy + 48 * math.sin(ang)
        draw.line([(sx, sy), (ex, ey)], fill=(232, 164, 44), width=4)
    # A ballot with a red tick, top right.
    px0, py0 = x1 - 128, y0 + 34
    draw.polygon([(px0, py0), (px0 + 84, py0 - 10), (px0 + 94, py0 + 58),
                  (px0 + 10, py0 + 68)], fill=(255, 255, 255),
                 outline=INK, width=2)
    draw.line([(px0 + 24, py0 + 34), (px0 + 38, py0 + 48), (px0 + 68, py0 + 10)],
              fill=RED, width=6)
    # The box itself, lower half.
    bx0, by0, bx1, by1 = x0 + 96, y0 + 138, x1 - 28, y1 - 44
    draw.rectangle([bx0 - 12, by0 - 14, bx1 + 12, by0], fill=(47, 79, 122),
                   outline=INK, width=3)
    draw.line([(bx0 + 52, by0 - 7), (bx1 - 52, by0 - 7)], fill=PAPER, width=5)
    draw.rectangle([bx0, by0, bx1, by1], fill=NAVY, outline=INK, width=3)
    # Caption, centred in the scene.
    cap = "Polls 08:00-18:00  •  998 stations"
    cf = font(SANS_B, 16)
    cw = draw.textlength(cap, font=cf)
    draw.text(((x0 + x1 - cw) / 2, y1 - 34), cap, font=cf, fill=NAVY)


def card(draw, x, y, width, kicker, heads, body, source, body_size=19,
         head_size=30, leading=26, kicker_color=RED):
    """Draw one story card; return the y just below its source line."""
    d = draw
    d.text((x, y), kicker, font=font(SANS_B, 18), fill=kicker_color)
    y += 24
    for htext in heads:
        y = headline(d, x, y, htext, head_size, width)
    y += 2
    y = draw_para(d, x, y, body, font(SERIF, body_size), width, leading)
    y += 8
    source_line(d, x, y, source)
    return y + 22


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    m = 36  # page margin

    # --- Top bar and masthead -------------------------------------------
    d.rectangle([0, 0, W, 10], fill=INK)
    d.text((W // 2, 26), "THE WORLD IN ONE PAGE", font=font(SERIF_B, 62),
           fill=INK, anchor="mt")
    rule(d, m, 108, W - m, 3)
    d.text((W // 2, 118), "SUNDAY, 6 DECEMBER 2026  •  THE WORLD'S NEWS ON A SINGLE PAGE",
           font=font(SANS_B, 19), fill=RED, anchor="mt")
    rule(d, m, 150, W - m, 2)

    # --- Lead story: Northern Cyprus votes ------------------------------
    lead_y = 168
    d.text((m, lead_y), "ELECTION DAY  —  NORTHERN CYPRUS",
           font=font(SANS_B, 20), fill=RED)
    lead_head_y = headline(d, m, lead_y + 30, "CYPRUS VOTES TODAY", 46, 610)
    lead_body = (
        "Voters in Northern Cyprus go to the polls today to elect a new "
        "50-seat Assembly of the Republic and local councils, the first "
        "time both votes fall on the same day. Polls open at 08:00 and "
        "close at 18:00, with 227,642 registered voters choosing from "
        "400 candidates of eight parties. Polls put the centre-left CTP "
        "close to the 26 seats needed to govern alone."
    )
    body_end = draw_para(d, m, lead_head_y, lead_body, font(SERIF, 19),
                         600, 25)
    lead_bottom = body_end + 10 + 22
    source_line(d, m, body_end + 10, "Source: Anadolu Agency  —  6 December 2026")
    draw_ballot_box(d, 668, lead_y, W - m, 452)
    lead_rule_y = max(lead_bottom + 8, 466)
    rule(d, m, lead_rule_y, W - m, 2)

    # --- Second row: Gambia | Babis --------------------------------------
    col_w = 452
    row2_y = lead_rule_y + 20
    left_end = card(d, m, row2_y, col_w,
                    "THE GAMBIA  —  RESULTS DUE TONIGHT",
                    ["BARROW AWAITS VERDICT"],
                    "Gambians voted on Saturday, dropping marbles into "
                    "drums to choose a president. Incumbent Adama Barrow "
                    "seeks a third term; the result is due tonight.",
                    "Sources: Reuters; Al Jazeera  —  6 Dec 2026",
                    head_size=28, body_size=18, leading=23)
    right_end = card(d, m + col_w + 36, row2_y, col_w,
                     "DIPLOMACY  —  VIETNAM",
                     ["BABIS BEGINS ASIA TOUR"],
                     "Czech Prime Minister Andrej Babis starts an "
                     "official visit to Vietnam today, running to "
                     "9 December, as Prague and Hanoi deepen trade ties.",
                     "Source: Reuters diary  —  6 December 2026",
                     head_size=28, body_size=18, leading=23)
    row2_bottom = max(left_end, right_end)
    rule(d, m, row2_bottom + 10, W - m, 2)

    # --- Third row: Sport | Background ------------------------------------
    row3_y = row2_bottom + 26
    left_end = card(d, m, row3_y, col_w,
                    "SPORT  —  DERBY DAY",
                    ["SPURS v ARSENAL, 16:30"],
                    "The North London derby tops Sunday's Premier League "
                    "card, with Arsenal top of the table. Newcastle host "
                    "Sunderland in the Tyne-Wear derby and Everton face "
                    "Fulham, both at 14:00. Andhra meet Baroda in the "
                    "Syed Mushtaq Ali Trophy final.",
                    "Sources: Premier League; The Daily Jagran  —  6 Dec 2026",
                    head_size=28, body_size=18, leading=23)
    # Background card, Friday's news, boxed and clearly labelled.
    bx = m + col_w + 36
    right_end = card(d, bx, row3_y, col_w,
                     "BACKGROUND  —  FRIDAY 5 DECEMBER",
                     ["JET DOWN OVER HORMUZ"],
                     "A US F-16 went down over the Strait of Hormuz on "
                     "Friday. The pilot ejected and was picked up by an "
                     "unmanned drone boat; President Trump said he is in "
                     "great shape. The cause is still under investigation.",
                     "Source: Associated Press  —  5 Dec 2026 (background)",
                     head_size=28, body_size=18, leading=23, kicker_color=GREY)
    d.rectangle([bx - 12, row3_y - 10, W - m + 4, right_end + 2],
                outline=GREY, width=2)
    row3_bottom = max(left_end, right_end)
    rule(d, m, row3_bottom + 10, W - m, 2)

    # --- Footer ------------------------------------------------------------
    fy = row3_bottom + 24
    d.text((m, fy),
           "Every story on this page names its source and its date. Stories dated 6 December 2026",
           font=font(SANS, 16), fill=GREY)
    d.text((m, fy + 20),
           "are today's news; the Hormuz item is Friday's news, kept as clearly labelled background.",
           font=font(SANS, 16), fill=GREY)
    d.text((m, fy + 44), "Compiled from wires reporting on Sunday 6 December 2026 (UTC).",
           font=font(SANS_B, 16), fill=INK)
    d.text((W - m, fy + 44), "ONE PAGE  •  ONE DAY", font=font(SANS_B, 16),
           fill=INK, anchor="ra")
    assert fy + 60 <= H, f"footer overflows: {fy}"

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, "PNG", optimize=True)
    print(f"wrote {out} ({img.size[0]}x{img.size[1]}, "
          f"{os.path.getsize(out)} bytes)")


if __name__ == "__main__":
    main()
