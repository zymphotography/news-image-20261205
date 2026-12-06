#!/usr/bin/env python3
"""Build a 1024x1024 newspaper-style infographic summing up one day's world news.

Usage: python3 build_image.py --day 2026-12-05 --out entry-20261205.png
       python3 build_image.py --day 2026-12-06 --out entry-20261206.png

Drawn with Pillow only; every headline and summary below was written from the
day's reporting (BBC, Reuters, NYT, Al Jazeera via the morning digests).
"""

import argparse
import textwrap

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
MARGIN = 46
PAPER = (246, 241, 229)
INK = (26, 26, 26)
RED = (179, 38, 30)
GREY = (96, 90, 80)
RULE = (26, 26, 26)

SERIF_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

DAYS = {
    "2026-12-05": {
        "date_line": "SATURDAY, 5 DECEMBER 2026",
        "stories": [
            ("SPACE",
             "China samples an asteroid",
             "Tianwen-2 grabs samples from Kamo\u2019oalewa, the smallest body ever "
             "sampled; they return to Earth in 2027."),
            ("HEALTH",
             "$40-a-year HIV drug reaches Zambia",
             "Generic lenacapavir, nearly 100% effective, arrives for some 190,000 "
             "people at about $40 per person a year."),
            ("USA",
             "U.S. jobs: 6,000 lost, rate 4.0%",
             "Payrolls flat in November as retirements and the immigration crackdown "
             "reshape the job market."),
            ("TECH",
             "Nvidia misses SEC filing deadline",
             "The chipmaker cites \u2018material weaknesses\u2019 as its chief faces "
             "Congress over China."),
            ("PAKISTAN",
             "Gunmen storm Reko Diq mine",
             "Five killed at the gold mine in Balochistan; foreign hostages held as "
             "a siege begins."),
            ("CHINA",
             "Tunnel fire kills 26 in Fujian",
             "A truck fire in an expressway tunnel kills 26 people; the driver is "
             "arrested."),
        ],
        "also": ("Blast at Russia\u2019s Sarov nuclear centre kills 5  \u2022  "
                 "Gambia votes in its marble-ballot election  \u2022  "
                 "Mike Waltz named White House press secretary"),
    },
    "2026-12-06": {
        "date_line": "SUNDAY, 6 DECEMBER 2026",
        "stories": [
            ("GAZA",
             "Israel says Hamas military chief killed",
             "Israeli forces say they killed Hamas\u2019s military-wing leader in an "
             "overnight raid in Gaza."),
            ("USA",
             "U.S. military executes Fort Hood gunman",
             "Nidal Hasan dies by firing squad \u2014 the first U.S. military "
             "execution since 1961."),
            ("PAKISTAN",
             "Eight hostages killed at mine siege",
             "The attack on the Reko Diq mine ends with eight hostages and all "
             "seven gunmen dead."),
            ("RIYADH",
             "Drone strikes Faisaliah Tower",
             "A drone hits Riyadh\u2019s landmark tower a day after the Houthis named "
             "it a target; no claim yet."),
            ("WASHINGTON",
             "Schumer to retire in 2028",
             "The Senate\u2019s top Democrat will not seek re-election, ending a "
             "near-50-year run in Congress."),
            ("GAMBIA",
             "Election count narrows to 4 points",
             "President Barrow leads challenger Darboe 39% to 35% with most votes "
             "counted; no winner yet."),
        ],
        "also": ("Russian strikes kill 12 in Ukraine  \u2022  "
                 "Gaia maps 2 billion stars  \u2022  "
                 "Australia\u2019s under-16 social-media ban hits 1.5M accounts"),
    },
}


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Greedy word wrap measured with the real font; returns list of lines."""
    lines, cur = [], ""
    for word in text.split():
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


def draw_block(draw, x, y, width, kicker, headline, summary):
    """One story block: red kicker, bold headline, plain summary."""
    kf = font(SANS_BOLD, 19)
    hf = font(SERIF_BOLD, 27)
    sf = font(SANS, 20)
    draw.text((x, y), kicker, font=kf, fill=RED)
    y += 28
    for line in wrap(draw, headline, hf, width):
        draw.text((x, y), line, font=hf, fill=INK)
        y += 34
    y += 4
    for line in wrap(draw, summary, sf, width):
        draw.text((x, y), line, font=sf, fill=INK)
        y += 27
    return y


def build(day, out_path):
    data = DAYS[day]
    img = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(img)

    # Masthead
    mast = font(SERIF_BOLD, 62)
    title = "THE WORLD TODAY"
    tw = draw.textlength(title, font=mast)
    draw.text(((W - tw) / 2, 34), title, font=mast, fill=INK)
    draw.rectangle([MARGIN, 118, W - MARGIN, 122], fill=RULE)
    draw.rectangle([MARGIN, 126, W - MARGIN, 128], fill=RULE)

    # Date line
    df = font(SANS_BOLD, 30)
    dline = data["date_line"]
    dw = draw.textlength(dline, font=df)
    draw.text(((W - dw) / 2, 146), dline, font=df, fill=RED)
    sub = font(SANS, 20)
    subline = "Six stories that defined the day \u2014 in one image"
    sw = draw.textlength(subline, font=sub)
    draw.text(((W - sw) / 2, 186), subline, font=sub, fill=GREY)

    # Story grid: 2 columns x 3 rows
    col_w = 454
    col_x = [MARGIN, MARGIN + col_w + 24]
    row_y = [232, 452, 672]
    for i, (kicker, headline, summary) in enumerate(data["stories"]):
        draw_block(draw, col_x[i % 2], row_y[i // 2], col_w,
                   f"{i + 1:02d}  \u00b7  {kicker}", headline, summary)
    for ry in (436, 656):
        draw.line([MARGIN, ry, W - MARGIN, ry], fill=(190, 182, 166), width=1)

    # Also-today strip
    draw.rectangle([MARGIN, 872, W - MARGIN, 876], fill=RULE)
    af = font(SANS_BOLD, 20)
    draw.text((MARGIN, 892), "ALSO TODAY", font=af, fill=RED)
    bf = font(SANS, 19)
    for line in wrap(draw, data["also"], bf, W - 2 * MARGIN):
        draw.text((MARGIN, 922), line, font=bf, fill=INK)
        break  # one line by design; strip text is short
    # second line of the strip if it wrapped
    lines = wrap(draw, data["also"], bf, W - 2 * MARGIN)
    if len(lines) > 1:
        draw.text((MARGIN, 948), lines[1], font=bf, fill=INK)

    # Footer
    ff = font(SANS, 15)
    foot = "Compiled from world reporting \u2014 BBC \u2022 Reuters \u2022 The New York Times \u2022 Al Jazeera"
    fw = draw.textlength(foot, font=ff)
    draw.text(((W - fw) / 2, 988), foot, font=ff, fill=GREY)

    img.save(out_path, "PNG")
    return out_path


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--day", required=True, choices=sorted(DAYS))
    ap.add_argument("--out", required=True)
    args = ap.parse_args()
    build(args.day, args.out)
    print(f"wrote {args.out}")


if __name__ == "__main__":
    main()
