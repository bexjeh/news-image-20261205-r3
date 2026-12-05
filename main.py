#!/usr/bin/env python3
"""News Image 20261205 r3: one image summing up Saturday 5 December 2026.

Pure-Python Pillow renderer. No network, no clock, no randomness: two runs
write identical bytes. Layout: navy masthead -> red ticker -> IN NUMBERS
strip -> day timeline strip -> 3 hero panels -> 10 numbered panels ->
world map + ALSO ON briefs -> DATE CHECK footer -> disclaimer -> navy
band. 27 dated stories, 6 regions, 13 drawn scenes. Text is rendered
from a real TTF (DejaVu Sans).
"""
import math
import os

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
OUT = "/output/entry.png"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

NAVY = (13, 32, 71)
NAVY2 = (22, 48, 94)
RED = (163, 18, 30)
GOLD = (232, 184, 64)
INK = (18, 24, 38)
PAPER = (255, 255, 255)
MUTE = (92, 102, 120)
LINE = (205, 212, 222)
SKY = (207, 228, 242)
LAND = (185, 217, 168)
GREEN = (31, 122, 76)
BLUE = (27, 90, 160)
SLATE = (84, 96, 116)

_fcache = {}


def fnt(bold, size):
    key = (bold, size)
    if key not in _fcache:
        _fcache[key] = ImageFont.truetype(SANS_B if bold else SANS, size)
    return _fcache[key]


def wrap(drw, text, font, max_w):
    """Greedy word wrap; returns a list of lines that fit max_w."""
    words = text.split()
    lines = []
    cur = ""
    for word in words:
        trial = word if not cur else cur + " " + word
        if drw.textlength(trial, font=font) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def fit(drw, text, font, max_w, max_lines):
    """Wrap and check the line budget; raises if the text does not fit."""
    lines = wrap(drw, text, font, max_w)
    if len(lines) > max_lines:
        raise ValueError("text overflows: %r -> %d lines" % (text, len(lines)))
    return lines


def text(drw, x, y, s, font, fill, anchor="la"):
    drw.text((x, y), s, font=font, fill=fill, anchor=anchor)


def centre(drw, cx, y, s, font, fill):
    text(drw, cx, y, s, font, fill, anchor="ma")


def pill_w(drw, label, size=11):
    return int(drw.textlength(label, font=fnt(True, size))) + 14


def pill(drw, x, y, label, colour, size=11):
    """Status badge; returns its width."""
    fo = fnt(True, size)
    w = pill_w(drw, label, size)
    drw.rounded_rectangle([x, y, x + w, y + 16], radius=8, fill=colour)
    text(drw, x + 7, y + 2, label, fo, PAPER)
    return w


# ---------------------------------------------------------------- scenes
# Every scene draws flat pictograms inside its box (x, y, w, h).

def sc_tunnel(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(96, 104, 116))
    d.pieslice([x + w * 0.30, y + h * 0.18, x + w * 0.70, y + h * 1.05],
               180, 360, fill=(30, 32, 38))
    d.rectangle([x, y + h - 14, x + w, y + h], fill=(52, 56, 64))
    d.polygon([(x + w * 0.36, y + h - 14), (x + w * 0.44, y + h * 0.52),
               (x + w * 0.52, y + h - 14)], fill=(242, 140, 32))
    d.polygon([(x + w * 0.56, y + h - 14), (x + w * 0.64, y + h * 0.62),
               (x + w * 0.72, y + h - 14)], fill=(247, 196, 66))
    d.rectangle([x + w * 0.46, y + h * 0.72, x + w * 0.54, y + h - 14],
                fill=(220, 224, 230))


def sc_jet(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(168, 205, 232))
    d.rectangle([x, y + h * 0.66, x + w, y + h], fill=(52, 110, 158))
    d.polygon([(x + w * 0.12, y + h * 0.42), (x + w * 0.55, y + h * 0.42),
               (x + w * 0.72, y + h * 0.52), (x + w * 0.55, y + h * 0.55),
               (x + w * 0.20, y + h * 0.55)], fill=(74, 82, 94))
    d.polygon([(x + w * 0.45, y + h * 0.42), (x + w * 0.52, y + h * 0.22),
               (x + w * 0.58, y + h * 0.42)], fill=(74, 82, 94))
    d.ellipse([x + w * 0.76, y + h * 0.10, x + w * 0.92, y + h * 0.30],
              fill=(255, 255, 255))
    d.line([x + w * 0.80, y + h * 0.30, x + w * 0.84, y + h * 0.52],
           fill=(255, 255, 255), width=2)
    d.line([x + w * 0.88, y + h * 0.30, x + w * 0.84, y + h * 0.52],
           fill=(255, 255, 255), width=2)
    d.rectangle([x + w * 0.60, y + h * 0.72, x + w * 0.86, y + h * 0.80],
                fill=(232, 184, 64))


def sc_mall(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(222, 226, 232))
    d.rectangle([x + w * 0.08, y + h * 0.34, x + w * 0.92, y + h],
                fill=(176, 148, 118))
    d.rectangle([x + w * 0.08, y + h * 0.34, x + w * 0.92, y + h * 0.44],
                fill=(140, 110, 84))
    for i in range(4):
        bx = x + w * (0.14 + i * 0.20)
        d.rectangle([bx, y + h * 0.52, bx + w * 0.12, y + h * 0.72],
                    fill=(40, 48, 60))
    d.ellipse([x + w * 0.55, y + h * 0.02, x + w * 0.75, y + h * 0.30],
              fill=(150, 158, 168))
    d.ellipse([x + w * 0.68, y + h * 0.00, x + w * 0.88, y + h * 0.22],
              fill=(170, 178, 188))
    d.rectangle([x + w * 0.10, y + h * 0.86, x + w * 0.46, y + h * 0.94],
                fill=(200, 40, 48))


def sc_mine(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(232, 214, 176))
    d.polygon([(x, y + h), (x + w * 0.35, y + h * 0.25),
               (x + w * 0.75, y + h * 0.45), (x + w, y + h)],
              fill=(146, 108, 66))
    d.ellipse([x + w * 0.38, y + h * 0.52, x + w * 0.58, y + h * 0.82],
              fill=(40, 36, 30))
    d.ellipse([x + w * 0.66, y + h * 0.18, x + w * 0.84, y + h * 0.40],
              fill=(247, 196, 66))
    d.rectangle([x + w * 0.66, y + h * 0.36, x + w * 0.84, y + h * 0.42],
                fill=(220, 170, 40))
    d.line([x + w * 0.12, y + h * 0.30, x + w * 0.30, y + h * 0.55],
           fill=(90, 70, 44), width=3)


def sc_crowd(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(214, 232, 214))
    d.rectangle([x, y + h * 0.62, x + w, y + h], fill=(120, 168, 110))
    for i, skin in enumerate([(232, 190, 150), (198, 150, 110),
                              (240, 205, 170), (180, 130, 95),
                              (226, 182, 140)]):
        cx = x + w * (0.12 + i * 0.19)
        d.ellipse([cx - 9, y + h * 0.34, cx + 9, y + h * 0.34 + 18],
                  fill=skin)
        d.pieslice([cx - 14, y + h * 0.56, cx + 14, y + h * 0.95],
                   180, 360, fill=(60, 70, 90))
    d.rectangle([x + w * 0.60, y + h * 0.10, x + w * 0.88, y + h * 0.26],
                fill=(200, 40, 48))
    d.rectangle([x + w * 0.74, y + h * 0.26, x + w * 0.76, y + h * 0.40],
                fill=(90, 70, 44))


def sc_chart(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(244, 246, 248))
    vals = [0.78, 0.62, 0.66, 0.44, 0.30]
    bw = w / 7.0
    for i, v in enumerate(vals):
        bx = x + bw * (0.7 + i * 1.2)
        d.rectangle([bx, y + h * (0.92 - v), bx + bw * 0.8, y + h * 0.92],
                    fill=(27, 90, 160))
    d.line([x + w * 0.08, y + h * 0.16, x + w * 0.88, y + h * 0.62],
           fill=(200, 40, 48), width=3)
    d.polygon([(x + w * 0.88, y + h * 0.62), (x + w * 0.80, y + h * 0.58),
               (x + w * 0.82, y + h * 0.70)], fill=(200, 40, 48))


def sc_court(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(226, 232, 238))
    d.polygon([(x + w * 0.08, y + h * 0.34), (x + w * 0.50, y + h * 0.08),
               (x + w * 0.92, y + h * 0.34)], fill=(120, 128, 140))
    for i in range(3):
        cx = x + w * (0.22 + i * 0.28)
        d.rectangle([cx - 7, y + h * 0.36, cx + 7, y + h * 0.84],
                    fill=(245, 245, 240))
    d.rectangle([x + w * 0.06, y + h * 0.84, x + w * 0.94, y + h * 0.92],
                fill=(150, 158, 168))


def sc_ballot(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(214, 232, 214))
    d.rectangle([x, y + h * 0.68, x + w, y + h], fill=(120, 168, 110))
    d.rectangle([x + w * 0.30, y + h * 0.40, x + w * 0.70, y + h * 0.86],
                fill=(250, 250, 248))
    d.rectangle([x + w * 0.42, y + h * 0.40, x + w * 0.58, y + h * 0.46],
                fill=(40, 44, 54))
    for i, col in enumerate([(46, 160, 90), (247, 196, 66), (200, 40, 48)]):
        cx = x + w * (0.16 + i * 0.12)
        d.ellipse([cx - 8, y + h * 0.16, cx + 8, y + h * 0.16 + 16], fill=col)
    d.polygon([(x + w * 0.82, y + h * 0.30), (x + w * 0.90, y + h * 0.12),
               (x + w * 0.98, y + h * 0.30)], fill=(232, 184, 64))


def sc_missile(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(190, 214, 234))
    d.polygon([(x + w * 0.18, y + h * 0.62), (x + w * 0.62, y + h * 0.18),
               (x + w * 0.70, y + h * 0.26), (x + w * 0.26, y + h * 0.70)],
              fill=(90, 98, 110))
    d.polygon([(x + w * 0.62, y + h * 0.18), (x + w * 0.74, y + h * 0.10),
               (x + w * 0.72, y + h * 0.28)], fill=(200, 40, 48))
    d.polygon([(x + w * 0.10, y + h * 0.62), (x + w * 0.20, y + h * 0.55),
               (x + w * 0.18, y + h * 0.72)], fill=(247, 196, 66))
    d.pieslice([x + w * 0.30, y + h * 0.55, x + w * 0.80, y + h * 1.15],
               180, 360, fill=(31, 122, 76))
    d.rectangle([x + w * 0.52, y + h * 0.55, x + w * 0.58, y + h * 0.86],
                fill=(255, 255, 255))


def sc_bitcoin(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(244, 246, 248))
    cx, cy, r = x + w * 0.34, y + h * 0.50, h * 0.36
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(242, 140, 32))
    text(d, cx, cy - r * 0.72, "B", fnt(True, int(r * 1.15)), PAPER,
         anchor="ma")
    pts = [(x + w * 0.60, y + h * 0.30), (x + w * 0.70, y + h * 0.42),
           (x + w * 0.80, y + h * 0.36), (x + w * 0.92, y + h * 0.62)]
    d.line(pts, fill=(200, 40, 48), width=3, joint="curve")


def sc_chip(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(38, 44, 56))
    d.rectangle([x + w * 0.28, y + h * 0.24, x + w * 0.72, y + h * 0.76],
                fill=(22, 26, 36), outline=(232, 184, 64), width=2)
    for i in range(4):
        yy = y + h * (0.30 + i * 0.14)
        d.line([x + w * 0.10, yy, x + w * 0.28, yy], fill=GOLD, width=2)
        d.line([x + w * 0.72, yy, x + w * 0.90, yy], fill=GOLD, width=2)
    d.rectangle([x + w * 0.42, y + h * 0.42, x + w * 0.58, y + h * 0.58],
                fill=GOLD)


def sc_greenland(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(190, 214, 234))
    d.polygon([(x + w * 0.10, y + h * 0.75), (x + w * 0.30, y + h * 0.30),
               (x + w * 0.62, y + h * 0.22), (x + w * 0.90, y + h * 0.45),
               (x + w * 0.72, y + h * 0.80), (x + w * 0.38, y + h * 0.88)],
              fill=(238, 244, 248))
    d.line([x + w * 0.58, y + h * 0.22, x + w * 0.58, y + h * 0.72],
           fill=(90, 80, 70), width=2)
    d.rectangle([x + w * 0.58, y + h * 0.22, x + w * 0.86, y + h * 0.34],
                fill=(200, 40, 48))
    d.rectangle([x + w * 0.58, y + h * 0.34, x + w * 0.86, y + h * 0.40],
                fill=(255, 255, 255))


def sc_sun(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(247, 224, 160))
    cx, cy, r = x + w * 0.68, y + h * 0.36, h * 0.26
    for k in range(8):
        a = k * math.pi / 4.0
        d.line([cx + (r + 2) * math.cos(a), cy + (r + 2) * math.sin(a),
                cx + (r + 10) * math.cos(a), cy + (r + 10) * math.sin(a)],
               fill=(232, 140, 32), width=2)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(242, 140, 32))
    d.rectangle([x, y + h * 0.72, x + w, y + h], fill=(70, 76, 88))
    for i, bh in enumerate([0.16, 0.26, 0.20, 0.30]):
        bx = x + w * (0.08 + i * 0.20)
        d.rectangle([bx, y + h * (0.72 - bh), bx + w * 0.13,
                     y + h * 0.72], fill=(44, 50, 62))
    d.rounded_rectangle([x + w * 0.10, y + h * 0.10, x + w * 0.22,
                         y + h * 0.62], radius=6, fill=(255, 255, 255),
                        outline=(200, 40, 48), width=2)
    d.ellipse([x + w * 0.12, y + h * 0.50, x + w * 0.20, y + h * 0.60],
              fill=(200, 40, 48))


SCENES = {"tunnel": sc_tunnel, "jet": sc_jet, "mall": sc_mall,
          "mine": sc_mine, "crowd": sc_crowd, "chart": sc_chart,
          "court": sc_court, "ballot": sc_ballot, "missile": sc_missile,
          "bitcoin": sc_bitcoin, "chip": sc_chip, "greenland": sc_greenland,
          "sun": sc_sun}

# ---------------------------------------------------------------- data
# All 27 stories happened, or were first reported, on 5 December 2026.

HEROES = [
    {"n": 1, "region": "ASIA \u2022 FUJIAN", "badge": ("CONFIRMED", BLUE),
     "scene": "tunnel",
     "head": "Truck fire kills 26 in Fujian tunnel",
     "body": "A truck caught fire at midnight in a highway tunnel; the toll is 26.",
     "src": "One Turn / Horizon"},
    {"n": 2, "region": "MIDDLE EAST \u2022 STRAIT", "badge": ("CONFIRMED", BLUE),
     "scene": "jet",
     "head": "F-16 down near Hormuz; pilot rescued",
     "body": "Jet down on Friday; a US drone boat pulled the pilot from the sea.",
     "src": "One Turn / US Navy"},
    {"n": 3, "region": "EUROPE \u2022 KYIV", "badge": ("REPORTED", SLATE),
     "scene": "mall",
     "head": "Russian missile hits Kyiv mall; 4 killed",
     "body": "Oasis mall hit on Friday evening; 12 wounded, rescuers search on.",
     "src": "One Turn / Kyiv Independent"},
]

PANELS = [
    {"n": 4, "region": "ASIA \u2022 PAKISTAN", "badge": ("REPORTED", SLATE),
     "scene": "mine",
     "head": "30 hostages taken at Reko Diq",
     "body": "30 taken at Reko Diq mine; two Australian.",
     "src": "AP / Reuters"},
    {"n": 5, "region": "ASIA \u2022 PAPUA", "badge": ("OFFICIAL", GREEN),
     "scene": "crowd",
     "head": "Papua unrest toll reaches 62",
     "body": "Police count 62 dead, most civilians.",
     "src": "Police / AP"},
    {"n": 6, "region": "N. AMERICA \u2022 JOBS", "badge": ("OFFICIAL", GREEN),
     "scene": "chart",
     "head": "US payrolls fall 6,000",
     "body": "Payrolls fell vs +90,000; jobless 4.0%.",
     "src": "BLS / Reuters"},
    {"n": 7, "region": "AMERICA \u2022 LAW", "badge": ("CONFIRMED", BLUE),
     "scene": "court",
     "head": "Bolton jailed six months over files",
     "body": "Ex-adviser sentenced over classified files.",
     "src": "AP / Inshorts"},
    {"n": 8, "region": "AFRICA \u2022 VOTE", "badge": ("TODAY", (176, 124, 22)),
     "scene": "ballot",
     "head": "Gambia votes with marbles",
     "body": "Marble votes; Barrow seeks a third term.",
     "src": "IEC / Reuters"},
    {"n": 9, "region": "GULF \u2022 RIYADH", "badge": ("REPORTED", SLATE),
     "scene": "missile",
     "head": "Houthi missile hits Farasan pier",
     "body": "Missile hit the Saudi pier; Riyadh one downed.",
     "src": "Reuters / Inshorts"},
    {"n": 10, "region": "MARKETS \u2022 BTC", "badge": ("CONFIRMED", BLUE),
     "scene": "bitcoin",
     "head": "Bitcoin below $43,000 in a day",
     "body": "Coin drops 16% in a day as AI fears hit markets.",
     "src": "WSJ / SimpleLife"},
    {"n": 11, "region": "MARKETS \u2022 TECH", "badge": ("REPORTED", SLATE),
     "scene": "chip",
     "head": "Nvidia delays filing in probe",
     "body": "Filing postponed as the board probes the CEO.",
     "src": "SEC / Inshorts"},
    {"n": 12, "region": "EUROPE \u2022 NUUK", "badge": ("CONFIRMED", BLUE),
     "scene": "greenland",
     "head": "Denmark backs Greenland deal",
     "body": "Approved unanimously; PM criticises Trump trips.",
     "src": "Folketing / Nexus"},
    {"n": 13, "region": "OCEANIA \u2022 HEAT", "badge": ("CONFIRMED", BLUE),
     "scene": "sun",
     "head": "Sydney hits 40\u00b0C in heatwave",
     "body": "Fire bans; libraries open as cool hubs.",
     "src": "BOM / Reuters"},
]

BRIEFS = [
    (14, "ABU DHABI", "Talks end, no deal", "Reuters"),
    (15, "CUBA", "Leaflet plane over Havana", "AP"),
    (16, "TUNISIA", "23 migrants dead off coast", "AP"),
    (17, "HONG KONG", "Life for Choi murder trio", "BBC"),
    (18, "INDIA\u2013EU", "Modi to travel for signing", "Reuters"),
    (19, "MINERALS", "$5B compact", "World Bank"),
    (20, "BEIRUT", "Protests turn tense", "Al Jazeera"),
    (21, "FORT HOOD", "Execution goes ahead", "AP"),
    (22, "MERCOSUR", "Lula warns of \u2018red line\u2019", "Reuters"),
    (23, "SPACE", "China fires satellite weapon", "Reuters"),
    (24, "SENKAKUS", "Japan scrambles jets", "Kyodo"),
    (25, "FINLAND", "Russia adds border sites", "Reuters"),
    (26, "CYBER", "AI hackers hit CIA, FBI", "NYT"),
    (27, "GAZA", "Floods swamp tent camps", "UN"),
]

NUMBERS = [
    ("26", "killed in Fujian fire"),
    ("62", "dead in Papua unrest"),
    ("30", "hostages at Reko Diq"),
    ("-16%", "Bitcoin in one day"),
    ("-1.47%", "S&P 500 on Friday"),
    ("40\u00b0C", "Sydney heat, fire bans"),
]

TICKER = ("Fujian fire kills 26  \u2022  F-16 down near Hormuz  \u2022  "
           "Kyiv mall hit  \u2022  Papua toll 62  \u2022  Bitcoin -16%")

DATECHECK = ("Sarov blast (4 Dec)  \u2022  Kyiv embassy hit (2 Dec)  \u2022  El Ni\u00f1o warning (3 Dec)  \u2022  "
             "Ethiopia overhaul approved (3 Dec)  \u2022  Horn of Africa $2.8bn "
             "appeal (2 Dec)  \u2022  Epstein bill (2 Dec)  \u2022  FBI rate 6.00% (4 Dec)")

TIMELINE = ("THE DAY  \u2014  midnight: Fujian fire  \u2022  morning: Gambia"
            " polls open  \u2022  midday: US jobs report  \u2022  evening:"
            " Kyiv mall hit")

# Pin positions on the map, as fractions of the map box.
PINS = [(0.82, 0.45), (0.60, 0.44), (0.53, 0.30), (0.68, 0.50),
        (0.88, 0.62), (0.22, 0.34), (0.26, 0.44), (0.44, 0.55),
        (0.56, 0.56), (0.10, 0.30), (0.08, 0.46), (0.36, 0.14),
        (0.88, 0.74)]


def draw_number(d, x, y, n):
    d.ellipse([x - 10, y - 10, x + 10, y + 10], fill=RED,
              outline=PAPER, width=2)
    text(d, x, y - 8, str(n), fnt(True, 12), PAPER, anchor="ma")


def draw_map(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=SKY, outline=LINE, width=1)
    text(d, x + 8, y + 6, "THE DAY ON THE MAP", fnt(True, 13), NAVY)
    text(d, x + w - 8, y + 7, "pins = scene numbers", fnt(False, 11),
         MUTE, anchor="ra")
    land = [
        [(0.06, 0.28), (0.22, 0.16), (0.34, 0.22), (0.31, 0.48),
         (0.19, 0.56), (0.09, 0.46)],
        [(0.23, 0.58), (0.33, 0.58), (0.31, 0.82), (0.25, 0.86),
         (0.21, 0.68)],
        [(0.49, 0.20), (0.57, 0.16), (0.60, 0.32), (0.53, 0.38),
         (0.48, 0.30)],
        [(0.50, 0.42), (0.61, 0.42), (0.62, 0.66), (0.56, 0.74),
         (0.50, 0.60)],
        [(0.61, 0.18), (0.92, 0.14), (0.96, 0.42), (0.84, 0.52),
         (0.70, 0.48), (0.62, 0.34)],
        [(0.82, 0.72), (0.94, 0.72), (0.93, 0.86), (0.83, 0.86)],
        [(0.35, 0.08), (0.41, 0.08), (0.40, 0.16), (0.36, 0.16)],
    ]
    for poly in land:
        pts = [(x + px * w, y + 22 + py * (h - 22)) for px, py in poly]
        d.polygon(pts, fill=LAND, outline=(120, 150, 110))
    for i, (fx, fy) in enumerate(PINS, start=1):
        draw_number(d, x + fx * w, y + 22 + fy * (h - 22), i)


def draw_hero(d, x, y, w, h, item):
    d.rectangle([x, y, x + w, y + h], fill=PAPER, outline=LINE, width=1)
    SCENES[item["scene"]](d, x + 1, y + 1, w - 2, 72)
    cy = y + 80
    text(d, x + 8, cy, item["region"], fnt(True, 12), RED)
    bw = pill_w(d, item["badge"][0])
    pill(d, x + w - 8 - bw, cy - 1, item["badge"][0], item["badge"][1])
    assert (d.textlength(item["region"], font=fnt(True, 12)) + bw + 24
            <= w), "hero kicker overlaps badge"
    cy += 19
    for ln in fit(d, item["head"], fnt(True, 23), w - 16, 2):
        text(d, x + 8, cy, ln, fnt(True, 23), INK)
        cy += 26
    cy += 3
    for ln in fit(d, item["body"], fnt(False, 17), w - 16, 2):
        text(d, x + 8, cy, ln, fnt(False, 17), (48, 56, 72))
        cy += 20
    text(d, x + 8, cy + 2, item["src"], fnt(False, 11), MUTE)
    assert cy + 14 <= y + h, "hero text overflows panel"


def draw_panel(d, x, y, w, h, item):
    d.rectangle([x, y, x + w, y + h], fill=PAPER, outline=LINE, width=1)
    SCENES[item["scene"]](d, x + 1, y + 1, w - 2, 54)
    cy = y + 60
    text(d, x + 7, cy, item["region"], fnt(True, 10), RED)
    bw = pill_w(d, item["badge"][0], 10)
    pill(d, x + w - 8 - bw, cy - 1, item["badge"][0], item["badge"][1], 10)
    assert (d.textlength(item["region"], font=fnt(True, 10)) + bw + 22
            <= w), "panel kicker overlaps badge"
    cy += 17
    for ln in fit(d, item["head"], fnt(True, 18), w - 14, 2):
        text(d, x + 7, cy, ln, fnt(True, 18), INK)
        cy += 21
    cy += 1
    for ln in fit(d, item["body"], fnt(False, 14), w - 14, 2):
        text(d, x + 7, cy, ln, fnt(False, 14), (48, 56, 72))
        cy += 17
    text(d, x + 7, cy + 2, item["src"], fnt(False, 10), MUTE)
    assert cy + 13 <= y + h, "panel text overflows panel"


def draw_brief(d, x, y, w, num, place, text_s, src):
    """One ALSO ON line: red number, bold place, regular text, muted
    source in parentheses -- every brief carries its source."""
    fo_n = fnt(True, 13)
    fo_b = fnt(False, 13)
    fo_s = fnt(False, 11)
    npart = "%d. " % num
    rpart = " \u2014 " + text_s
    spart = " (" + src + ")"
    total = (d.textlength(npart, font=fo_n)
             + d.textlength(place, font=fo_n)
             + d.textlength(rpart, font=fo_b)
             + d.textlength(spart, font=fo_s))
    if total > w:
        raise ValueError("brief overflows: %d. %s" % (num, place))
    text(d, x, y, npart, fo_n, RED)
    nx = x + int(d.textlength(npart, font=fo_n))
    text(d, nx, y, place, fo_n, INK)
    rx = nx + int(d.textlength(place, font=fo_n))
    text(d, rx, y, rpart, fo_b, INK)
    sx = rx + int(d.textlength(rpart, font=fo_b))
    text(d, sx, y + 1, spart, fo_s, MUTE)


def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    mx = 10
    cw = W - 2 * mx
    y = 0

    # Masthead.
    d.rectangle([0, y, W, y + 92], fill=NAVY)
    text(d, mx, y + 8, "THE WORLD ON SATURDAY", fnt(True, 15), GOLD)
    text(d, W - mx, y + 9, "27 STORIES \u2022 6 REGIONS \u2022 13 DRAWN SCENES",
         fnt(True, 13), PAPER, anchor="ra")
    centre(d, W // 2, y + 28, "Saturday 5 December 2026", fnt(True, 54),
           PAPER)
    d.rectangle([0, y + 89, W, y + 92], fill=GOLD)
    y += 92

    # Lead ticker.
    d.rectangle([0, y, W, y + 27], fill=RED)
    centre(d, W // 2, y + 5, TICKER, fnt(True, 16), PAPER)
    y += 27

    # IN NUMBERS strip.
    d.rectangle([0, y, W, y + 56], fill=NAVY2)
    cell = cw / 6.0
    for i, (num, label) in enumerate(NUMBERS):
        cx = mx + cell * i
        centre(d, int(cx + cell / 2), y + 4, num, fnt(True, 28), GOLD)
        for j, ln in enumerate(fit(d, label, fnt(False, 12), cell - 10, 1)):
            centre(d, int(cx + cell / 2), y + 34 + j * 13, ln,
                   fnt(False, 12), PAPER)
        if i:
            d.line([cx, y + 6, cx, y + 50], fill=(90, 110, 150), width=1)
    y += 56

    # Day timeline strip (gold): the day, hour by hour.
    d.rectangle([0, y, W, y + 24], fill=GOLD)
    centre(d, W // 2, y + 5, TIMELINE, fnt(True, 12), NAVY)
    y += 24

    # Hero panels.
    gap = 8
    hw = (cw - 2 * gap) // 3
    for i, item in enumerate(HEROES):
        draw_hero(d, mx + i * (hw + gap), y, hw, 208, item)
        draw_number(d, mx + i * (hw + gap) + 12, y + 12, item["n"])
    y += 208

    # Numbered panels: 2 rows x 5.
    pw = (cw - 4 * 6) // 5
    for row in range(2):
        for col in range(5):
            item = PANELS[row * 5 + col]
            px = mx + col * (pw + 6)
            py = y + row * 168
            draw_panel(d, px, py, pw, 168, item)
            draw_number(d, px + 12, py + 12, item["n"])
    y += 336

    # Map + ALSO ON.
    map_w = 300
    draw_map(d, mx, y, map_w, 154)
    ax = mx + map_w + 10
    aw = W - mx - ax
    text(d, ax, y + 2, "ALSO ON SATURDAY 5 DECEMBER \u2014 14 MORE STORIES",
         fnt(True, 15), RED)
    d.line([ax, y + 22, ax + aw, y + 22], fill=RED, width=2)
    bx, by = ax, y + 26
    col_w = (aw - 12) // 2
    for i, (num, place, txt, src) in enumerate(BRIEFS):
        cx = bx + (i // 7) * (col_w + 12)
        cy = by + (i % 7) * 18
        draw_brief(d, cx, cy, col_w, num, place, txt, src)
    y += 154

    # DATE CHECK footer.
    d.rectangle([mx, y, W - mx, y + 56], outline=RED, width=3)
    text(d, mx + 8, y + 4, "DATE CHECK \u2014 NOT 5 DECEMBER, LEFT OUT:",
         fnt(True, 15), RED)
    for j, ln in enumerate(fit(d, DATECHECK, fnt(False, 14), cw - 16, 2)):
        text(d, mx + 8, y + 22 + j * 15, ln, fnt(False, 14), INK)
    y += 56

    # Disclaimer.
    disc = ("Every story above happened or was first reported on Saturday "
            "5 December 2026 (any time zone). Scenes drawn, not photographs. "
            "OFFICIAL: an authority's word \u2022 CONFIRMED: 2+ major outlets "
            "\u2022 REPORTED: one outlet \u2022 TODAY: scheduled for 5 Dec.")
    for j, ln in enumerate(fit(d, disc, fnt(False, 11), cw, 2)):
        text(d, mx, y + 2 + j * 12, ln, fnt(False, 11), MUTE)
    y += 26

    # Bottom band.
    d.rectangle([0, y, W, y + 45], fill=NAVY)
    centre(d, W // 2, y + 6, "THE WORLD IN ONE DAY", fnt(True, 19), GOLD)
    centre(d, W // 2, y + 27,
           "All stories dated 5 December 2026 at their source \u2014 "
           "see the date check above.", fnt(False, 12), PAPER)
    y += 45
    assert y == H, "layout height %d != %d" % (y, H)
    return img


def main():
    img = build()
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    img.save(OUT, format="PNG")
    print("wrote %s %dx%d" % (OUT, W, H))


if __name__ == "__main__":
    main()
