#!/usr/bin/env python3
"""Teal Terrace edition: Friday 4 December 2026 world news, 1024x1024."""
from PIL import Image, ImageDraw, ImageFont
import math, os, textwrap

W = H = 1024
INK = (16, 42, 46)
DEEP = (4, 47, 54)
TEAL = (8, 96, 104)
TEAL2 = (13, 128, 133)
AQUA = (64, 181, 173)
PALE = (214, 240, 236)
CREAM = (250, 246, 231)
PAPER = (255, 253, 246)
SAND = (238, 220, 178)
CORAL = (232, 93, 66)
AMBER = (240, 165, 40)
GOLD = (201, 138, 20)
GREY = (84, 104, 106)
WHITE = (255, 255, 255)

FB = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
FI = "/usr/share/fonts/truetype/liberation/LiberationSans-Italic.ttf"

def font(size, bold=False, italic=False):
    return ImageFont.truetype(FI if italic else FB if bold else FR, size)

img = Image.new("RGB", (W, H), PALE)
d = ImageDraw.Draw(img, "RGBA")

def rr(box, rad, fill, outline=None, width=1):
    d.rounded_rectangle(box, rad, fill=fill, outline=outline, width=width)

def wrap(text, fnt, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=fnt) <= width or not cur:
            cur = t
        else:
            lines.append(cur); cur = w
    if cur:
        lines.append(cur)
    return lines

def text_block(x, y, text, fnt, fill, width, leading, max_lines=9):
    for line in wrap(text, fnt, width)[:max_lines]:
        d.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y

def fit_font(text, width, start, bold=True):
    s = start
    while s > 8 and d.textlength(text, font=font(s, bold)) > width:
        s -= 1
    return font(s, bold)

# ---------- masthead ----------
d.rectangle([0, 0, W, 96], fill=DEEP)
for i in range(7):  # terrace steps on the masthead's right shoulder
    x0 = 742 + i * 40
    d.rectangle([x0, 96 - 10 - i * 9, x0 + 40, 96], fill=(10 + i * 6, 92 + i * 8, 98 + i * 7))
d.text((18, 8), "THE WORLD IN ONE DAY", font=font(17, True), fill=AQUA)
d.text((16, 28), "FRIDAY 4 DECEMBER 2026", font=fit_font("FRIDAY 4 DECEMBER 2026", 700, 47), fill=CREAM)
d.text((18, 76), "41 STORIES  ·  13 SCENES  ·  EVERY NUMBER DATED  ·  SOURCES ON EVERY CARD",
       font=font(13, True), fill=(168, 216, 208))
rr([806, 12, 1006, 62], 8, CORAL)
d.text((906, 18), "41 STORIES", font=font(24, True), fill=WHITE, anchor="ma")
d.text((906, 44), "13 MAIN + 28 ALSO", font=font(11, True), fill=(255, 224, 214), anchor="ma")

# ---------- ALSO column, left ----------
ALSO = [
 (14, "OECD lifts world growth to 3.2% in 2026, 3.3% in 2027-28", "OECD / Reuters"),
 (15, "EU duties: China tyres 23.89-24.01%, thermal paper 28.8-70.5%, 5 yrs", "Reuters / MLex"),
 (16, "Mercosur leaders meet in Montevideo amid Milei-Lula tension", "Reuters / CNA"),
 (17, "Abby Choi ex-husband and 2 ex-in-laws jailed for life, Hong Kong", "AP / BBC"),
 (18, "Ethiopia parliament: amended constitution effective 8 Dec", "Abay Times / EBC"),
 (19, "France and UK lead Paris talks, ~40 states, on Russia shadow fleet", "Reuters / Le Monde"),
 (20, "Estonia: would close Baltic Sea to Russia if EU/NATO attacked", "RND / DW"),
 (21, "Kyiv mourning day; sometimes 700MW of 1,600MW needed", "Reuters / SRN"),
 (22, "Bodies of 4 Syrian officers home Fri; died Thu in Saudi Arabia", "SANA / MEE"),
 (23, "Trump: Putin not expected at G20 Florida 14-15 Dec", "AP / NY Post"),
 (24, "Bolton sentencing Fri 09:30 EST; prosecutors seek 5 yrs + $2.25m", "Reuters / AP"),
 (25, "Japan weighs 70tn yen ($439bn) 5-yr defence budget vs 43tn plan", "Reuters"),
 (26, "France to back Tesla assisted-driving approval in EU; vote 15 Dec", "Reuters"),
 (27, "Six EU public banks plan at least 500m euro defence funds", "Reuters / Euronext"),
 (28, "Tesla sends assisted-driving upgrade to some China models Fri", "Reuters / CarNewsChina"),
 (29, "Kioxia files US listing; buyback up to 25% for 2.2tn yen", "Reuters / Morningstar"),
 (30, "AirAsia carbon surcharge RM2-RM15 international from 15 Jan", "Reuters / AFP"),
 (31, "Sensex +429.57 (+0.52%) to 83,796.94; Nifty 25,698.90", "Hindu BusinessLine"),
 (32, "Europe STOXX 600 -0.25% to 654.91 at 08:00 GMT Fri", "Reuters / Sharecast"),
 (33, "Brent about $93, gold about $3,735/oz in Fri snapshot", "Moneycontrol / Hindu BL"),
 (34, "Verstappen fastest Abu Dhabi FP1 1:26.381; Leclerc +0.254", "BBC / F1i"),
 (35, "Real Madrid extend captain Valverde to 30 June 2031", "Real Madrid / Reuters"),
 (36, "Andhra chase 204/5, beat Punjab 203/8, first SMAT final", "IANS"),
 (37, "KL Rahul replaces Iyer as India ODI vice-captain v Sri Lanka", "Reuters / ESPNcricinfo"),
 (38, "Captain Amarinder Singh quits BJP, rejoins Congress after 5 yrs", "Hindu BusinessLine"),
 (39, "Esther Wanja Muthoni back in Kenya with baby Fri; sentence quashed 28 Nov", "People Daily"),
 (40, "M5.3 quake 12:47 UTC Fri, 113km NW of Lata, Solomon Is, 10km deep", "USGS"),
 (41, "Baroda beat Vidarbha by 7 wkts, 167/3 chasing 162; final v Andhra Sun", "Hollywoodbets"),
]
d.rectangle([0, 96, 296, 972], fill=(232, 244, 224))
d.rectangle([0, 96, 296, 122], fill=TEAL)
d.text((12, 100), "ALSO TODAY  14-41", font=font(16, True), fill=AMBER)
d.text((284, 102), "28", font=font(15, True), fill=AQUA, anchor="ra")
y = 125
for n, head, src in ALSO:
    d.ellipse([8, y + 1, 26, y + 19], fill=AMBER if n % 2 else AQUA)
    d.text((17, y + 3), str(n), font=font(10, True), fill=DEEP, anchor="ma")
    lines = wrap(head, font(10, True), 254)
    yy = y
    for line in lines[:2]:
        d.text((32, yy), line, font=font(10, True), fill=INK)
        yy += 10
    d.text((32, y + 21), src, font=font(8), fill=(70, 110, 104))
    y += 30
    d.line([10, y - 1, 286, y - 1], fill=(170, 205, 190), width=1)

# ---------- world map, right ----------
MX0, MY0, MX1, MY1 = 304, 104, 1016, 288
rr([MX0, MY0, MX1, MY1], 10, (7, 66, 84))
d.text((MX0 + 12, MY0 + 7), "WHERE IT HAPPENED", font=font(15, True), fill=AMBER)
d.text((MX1 - 12, MY0 + 9), "pins = card numbers", font=font(10.5), fill=(160, 210, 202), anchor="ra")
LAND = [
 [(0.02,0.34),(0.06,0.20),(0.14,0.12),(0.23,0.14),(0.29,0.24),(0.26,0.34),(0.21,0.40),(0.20,0.48),(0.15,0.54),(0.11,0.46),(0.05,0.44)],
 [(0.16,0.58),(0.23,0.56),(0.28,0.66),(0.25,0.84),(0.20,0.92),(0.17,0.76),(0.15,0.64)],
 [(0.43,0.50),(0.50,0.44),(0.57,0.48),(0.58,0.60),(0.54,0.78),(0.49,0.86),(0.45,0.70),(0.42,0.58)],
 [(0.43,0.30),(0.47,0.18),(0.53,0.16),(0.57,0.26),(0.54,0.38),(0.48,0.42),(0.44,0.38)],
 [(0.56,0.24),(0.66,0.12),(0.82,0.10),(0.92,0.18),(0.91,0.32),(0.85,0.44),(0.79,0.42),(0.76,0.58),(0.71,0.66),(0.68,0.50),(0.62,0.52),(0.58,0.42),(0.55,0.32)],
 [(0.79,0.68),(0.88,0.64),(0.93,0.72),(0.89,0.84),(0.80,0.82),(0.77,0.74)],
 [(0.89,0.54),(0.97,0.56),(0.96,0.65),(0.90,0.63)],
]
for poly in LAND:
    pts = [(MX0 + 14 + fx * (MX1 - MX0 - 28), MY0 + 34 + fy * (MY1 - MY0 - 52)) for fx, fy in poly]
    d.polygon(pts, fill=(38, 139, 132), outline=(110, 205, 190))
PINS = [(1,0.945,0.60),(2,0.60,0.27),(3,0.545,0.35),(4,0.558,0.47),(5,0.625,0.50),
        (6,0.505,0.31),(7,0.17,0.37),(8,0.685,0.53),(9,0.345,0.66),(10,0.095,0.42),
        (11,0.858,0.42),(12,0.872,0.35),(13,0.588,0.55)]
for n, fx, fy in PINS:
    cx = MX0 + 14 + fx * (MX1 - MX0 - 28)
    cy = MY0 + 34 + fy * (MY1 - MY0 - 52)
    d.ellipse([cx - 11, cy - 11, cx + 11, cy + 11], fill=CORAL if n in (1, 2, 5) else AMBER,
              outline=WHITE, width=2)
    d.text((cx, cy - 7), str(n), font=font(11, True), fill=WHITE if n in (1, 2, 5) else DEEP, anchor="ma")
d.text((MX0 + 12, MY1 - 20), "Papua 1  ·  Sarov 2  ·  Hormuz CLAIM 5  ·  Seoul 11-12  ·  US 7/10",
       font=font(10.5, True), fill=(190, 226, 218))

# ---------- timeline, middle ----------
TY0, TY1 = 294, 332
rr([304, TY0, 1016, TY1], 8, DEEP)
d.text((316, TY0 + 4), "TIMELINE", font=font(11, True), fill=AMBER)
d.line([392, TY0 + 19, 1002, TY0 + 19], fill=AQUA, width=3)
EVENTS = [("THU NIGHT", "Sarov blast, 5 dead"), ("OVERNIGHT", "Hormuz CLAIM, Ukraine hit"),
          ("FRI DATA", "Jobs -6,000 · RBI 6.00%"),
          ("12:47 UTC", "Solomon Is M5.3"), ("FRI", "Seoul court, markets")]
for i, (when, what) in enumerate(EVENTS):
    cx = 438 + i * 132
    d.ellipse([cx - 6, TY0 + 13, cx + 6, TY0 + 25], fill=AMBER, outline=WHITE, width=2)
    d.text((cx, TY0 + 2), when, font=font(9.5, True), fill=WHITE, anchor="ma")
    d.text((cx, TY1 - 13), what, font=fit_font(what, 128, 9, False), fill=(190, 226, 218), anchor="ma")

# ---------- 13 main cards, terrace rows ----------
CARDS = [
 (1, "INDONESIA · PAPUA", "62 dead in Papua + 2 in Kendari = 64",
  "Police Fri: 69 injured, 11,111 displaced; Wamena 39 dead. Unrest mainly 1-2 Dec.",
  "Reuters · AP — OFFICIAL", "peaks", CORAL),
 (2, "RUSSIA · SAROV", "5 workers die at Sarov arms centre",
  "Thu night 3 Dec, disclosed Fri. Gunpowder charge self-detonated; radiation normal, no public threat.",
  "Reuters · AP — OFFICIAL", "factory", CORAL),
 (3, "UKRAINE · WAR", "Ukraine hits Sverdlov explosives plant",
  "Overnight into Fri, Dzerzhinsk; 53rd GRAU Arsenal also targeted, 2 industrial sites damaged.",
  "Reuters · UA General Staff", "drone", TEAL2),
 (4, "GAZA · AID", "Gaza shelters are 'disaster zones'",
  "Winter committee Fri urges move to higher ground. 22,500 flooded/damaged tents announced Thu.",
  "Anadolu · ANTARA", "tents", TEAL2),
 (5, "IRAN · HORMUZ — CLAIM", "IRGC claims 3 tankers hit mines, burned",
  "CLAIM, unverified: 2 north of Khasab, 1 near Musandam, overnight. No names or casualties given.",
  "AP · Arab News — CLAIM", "tanker", CORAL),
 (6, "RUSSIA · UK/FRANCE", "Burnham-Macron transcript row deepens",
  "UK envoy Nigel Casey in Moscow calls it fake Fri; France summons senior Russian official in Paris.",
  "Reuters · AP — CONFIRMED", "bubbles", TEAL2),
 (7, "UNITED STATES · JOBS", "US payrolls fall 6,000 in November",
  "Far below +90,000 forecast; jobless 4.1% to 4.0% as workforce shrank. Oct revised +144,000.",
  "Reuters · BLS — OFFICIAL", "chart", GOLD),
 (8, "INDIA · RATES", "RBI hikes repo rate 50bp to 6.00%",
  "From 5.50%, MPC 5-1 Fri; Oct retail inflation 6.09%, above 6% cap. Calibrated tightening.",
  "RBI · Reuters — OFFICIAL", "percent", GOLD),
 (9, "MARKETS · CRYPTO", "Bitcoin tests $50,000, near $51,100",
  "Lowest since Aug 2024 (CoinDesk), Fri snapshot; US spot BTC ETFs lost $715.6m Thu.",
  "CoinDesk · Reuters — TODAY", "coin", GOLD),
 (10, "TECH · OPENAI", "OpenAI revenue about $50bn, flat 2 months",
  "WSJ Fri: year to Nov, about 20% below Q4 internal target; Nvidia fell about 4% early.",
  "WSJ · Investopedia", "chip", TEAL2),
 (11, "SOUTH KOREA · COURTS", "Yoon sentence cut 30 to 23 years",
  "Seoul appeals court Fri, drone-to-North case; Kim Yong-hyun 23 yrs, Yeo In-hyung 10 yrs.",
  "Reuters · Yonhap — CONFIRMED", "scales", TEAL2),
 (12, "NORTH KOREA · SUBMARINE", "N Korea nuclear sub nears final build",
  "S Korean intel Fri: 8,700-ton boat exterior in final stage; reactor fit, launch date unclear.",
  "Reuters · Yonhap", "sub", TEAL2),
 (13, "SAUDI ARABIA · HOUTHI", "Saudi intercepts Houthi cruise missile",
  "Toward Riyadh Fri, 2nd night running. Debris injuring 4 people was Thursday, not Friday.",
  "Al Jazeera · Gulf News/SPA", "shield", TEAL2),
]

def scene(kind, x, y, w, accent):
    d.rectangle([x, y, x + w, y + 36], fill=(222, 242, 238))
    cx, cy = x + w - 46, y + 18
    if kind == "peaks":
        d.polygon([(cx-42,cy+14),(cx-18,cy-14),(cx-2,cy+6),(cx+14,cy-10),(cx+40,cy+14)], fill=TEAL)
        d.ellipse([cx+24,cy-15,cx+38,cy-1], fill=AMBER)
    elif kind == "factory":
        d.rectangle([cx-38,cy-2,cx+30,cy+14], fill=TEAL)
        d.rectangle([cx+16,cy-16,cx+26,cy+2], fill=DEEP)
        d.polygon([(cx+21,cy-24),(cx+14,cy-14),(cx+28,cy-14)], fill=CORAL)
    elif kind == "drone":
        d.line([cx-34,cy-10,cx+34,cy+10], fill=DEEP, width=3)
        d.line([cx-34,cy+10,cx+34,cy-10], fill=DEEP, width=3)
        for px, py in [(cx-34,cy-10),(cx+34,cy-10),(cx-34,cy+10),(cx+34,cy+10)]:
            d.ellipse([px-7,py-4,px+7,py+4], outline=accent, width=3)
        d.ellipse([cx-8,cy-7,cx+8,cy+7], fill=accent)
    elif kind == "tents":
        for i, ox in enumerate((-36, -8, 20)):
            d.polygon([(cx+ox,cy+14),(cx+ox+14,cy-12),(cx+ox+28,cy+14)], fill=TEAL if i != 1 else accent)
        d.arc([cx-44,cy+8,cx+46,cy+24], 0, 180, fill=(40,120,190), width=3)
    elif kind == "tanker":
        d.polygon([(cx-44,cy+6),(cx+38,cy+6),(cx+28,cy+15),(cx-32,cy+15)], fill=DEEP)
        d.rectangle([cx-30,cy-4,cx+18,cy+6], fill=TEAL2)
        d.polygon([(cx+2,cy-18),(cx-6,cy-2),(cx+12,cy-2)], fill=CORAL)
        d.polygon([(cx+2,cy-11),(cx-2,cy-2),(cx+8,cy-2)], fill=AMBER)
    elif kind == "bubbles":
        rr([cx-44,cy-15,cx-4,cy+6], 7, WHITE, TEAL, 2)
        rr([cx+2,cy-4,cx+42,cy+16], 7, SAND, GOLD, 2)
        d.text((cx-24,cy-11), "FAKE?", font=font(10, True), fill=CORAL, anchor="ma")
        d.text((cx+22,cy), "PROTEST", font=font(8.5, True), fill=INK, anchor="ma")
    elif kind == "chart":
        pts = [(cx-42,cy-12),(cx-20,cy-4),(cx+2,cy-8),(cx+24,cy+8),(cx+42,cy+13)]
        d.line(pts, fill=CORAL, width=4)
        for px, py in pts: d.ellipse([px-4,py-4,px+4,py+4], fill=DEEP)
        d.text((cx-42,cy+2), "-6,000", font=font(11, True), fill=CORAL)
    elif kind == "percent":
        d.text((cx,cy-16), "6.00%", font=font(24, True), fill=DEEP, anchor="ma")
    elif kind == "coin":
        d.ellipse([cx-17,cy-17,cx+17,cy+17], fill=AMBER, outline=GOLD, width=3)
        d.text((cx,cy-13), "B", font=font(22, True), fill=DEEP, anchor="ma")
        d.line([cx-44,cy+12,cx-24,cy-2,cx+24,cy+10,cx+44,cy-8], fill=CORAL, width=3)
    elif kind == "chip":
        rr([cx-20,cy-15,cx+20,cy+15], 4, DEEP)
        rr([cx-10,cy-8,cx+10,cy+8], 3, AQUA)
        for i in range(-2, 3):
            d.line([cx+i*9,cy-15,cx+i*9,cy-20], fill=DEEP, width=3)
            d.line([cx+i*9,cy+15,cx+i*9,cy+20], fill=DEEP, width=3)
    elif kind == "scales":
        d.line([cx,cy-16,cx,cy+12], fill=DEEP, width=3)
        d.line([cx-34,cy-12,cx+34,cy-12], fill=DEEP, width=3)
        for sx in (cx-34, cx+34):
            d.line([sx,cy-12,sx-11,cy+4], fill=DEEP, width=2)
            d.line([sx,cy-12,sx+11,cy+4], fill=DEEP, width=2)
            d.arc([sx-13,cy-2,sx+13,cy+14], 0, 180, fill=accent, width=4)
    elif kind == "sub":
        d.rounded_rectangle([cx-44,cy-6,cx+40,cy+12], 9, DEEP)
        d.rectangle([cx-8,cy-16,cx+12,cy-5], fill=TEAL)
        d.polygon([(cx+40,cy+3),(cx+50,cy-6),(cx+50,cy+12)], fill=accent)
        for i in range(4): d.ellipse([cx-32+i*16,cy,cx-24+i*16,cy+8], fill=AQUA)
    elif kind == "shield":
        d.polygon([(cx,cy-17),(cx+22,cy-10),(cx+20,cy+8),(cx,cy+17),(cx-20,cy+8),(cx-22,cy-10)], fill=TEAL)
        d.line([cx-10,cy,cx-2,cy+9,cx+13,cy-8], fill=WHITE, width=4)
        d.line([cx-46,cy+14,cx-26,cy-12], fill=CORAL, width=3)

ROWS = [(0, 3), (3, 3), (6, 3), (9, 4)]
CARD_Y = 340
for r, (start, count) in enumerate(ROWS):
    off = [0, 22, 44, 22][r]
    avail = 1016 - 304 - off
    cw = (avail - (count - 1) * 8) / count
    ch = 124
    y = CARD_Y + r * (ch + 8)
    # terrace step shadow
    d.rectangle([304 + off - 10, y + ch - 6, 1016, y + ch], fill=(150, 205, 196))
    for i in range(count):
        n, tag, head, deck, src, kind, accent = CARDS[start + i]
        x = 304 + off + i * (cw + 8)
        bg = PAPER if (r + i) % 2 == 0 else (232, 246, 241)
        rr([x, y, x + cw, y + ch], 9, bg, (120, 180, 172), 1)
        scene(kind, x + 1, y + 1, cw - 2, accent)
        d.ellipse([x + 7, y + 6, x + 31, y + 30], fill=accent)
        d.text((x + 19, y + 9), str(n), font=font(13, True), fill=WHITE, anchor="ma")
        if cw < 200:
            d.rectangle([x + 34, y + 2, x + 114, y + 35], fill=(222, 242, 238))
            text_block(x + 36, y + 4, tag, font(9.5, True), DEEP, 76, 11, 2)
        else:
            d.text((x + 36, y + 9), tag, font=fit_font(tag, cw - 138, 12), fill=DEEP)
        hy = text_block(x + 9, y + 40, head, font(14.5 if cw > 200 else 13, True), INK,
                        cw - 18, 16 if cw > 200 else 15, 2)
        text_block(x + 9, hy + 1, deck, font(10.5 if cw > 200 else 10), (52, 74, 78),
                   cw - 18, 12.5, 3)
        d.text((x + 9, y + ch - 15), src, font=fit_font(src, cw - 18, 9.5, False), fill=GREY)

# ---------- DATE CHECK + key numbers strip ----------
rr([304, 868, 764, 966], 9, DEEP, AMBER, 2)
d.text((316, 874), "DATE CHECK — NOT FRIDAY NEWS, EXCLUDED OR DATED", font=font(13.5, True), fill=AMBER)
text_block(316, 894,
  "Sarov blast Thu 3 Dec, disclosed Fri · Gaza 22,500 tents Thu, drowned child Wed · "
  "Hormuz 1-tanker claim Thu, similar 3-tanker claim 1 Dec · Riyadh debris injuries Thu · "
  "Papua unrest mainly 1-2 Dec, toll announced Fri.",
  font(11.5), CREAM, 436, 14, 4)
d.text((316, 948), "Friday = happened or first reported Fri 4 Dec 2026. Claims labelled CLAIM.",
       font=font(10, True), fill=AQUA)
rr([772, 868, 1016, 966], 9, SAND)
KPIS = [("64", "Papua+Kendari dead"), ("11,111", "displaced"), ("-6,000", "US payrolls"), ("6.00%", "RBI repo rate")]
for i, (big, small) in enumerate(KPIS):
    kx = 788 + (i % 2) * 118
    ky = 874 + (i // 2) * 38
    d.text((kx, ky), big, font=fit_font(big, 104, 21), fill=DEEP)
    d.text((kx, ky + 24), small, font=font(9, True), fill=(92, 64, 20))
d.text((894, 948), "69 injured · Sarov 5 · BTC ~$51,100", font=font(10.5, True), fill=INK, anchor="ma")

# ---------- ticker strip, bottom ----------
d.rectangle([0, 972, W, H], fill=(3, 34, 40))
d.rectangle([0, 972, 118, H], fill=CORAL)
d.text((59, 982), "TICKER", font=font(19, True), fill=WHITE, anchor="ma")
d.text((59, 1004), "FRI 4 DEC", font=font(10, True), fill=(255, 224, 214), anchor="ma")
text_block(130, 978,
  "64 dead Papua+Kendari · 11,111 displaced · Sarov 5 (Thu) · Hormuz CLAIM 3 tankers · "
  "US -6,000 jobs · RBI 6.00% · BTC ~$51,100 · Brent ~$93 · Gold ~$3,735 · "
  "Sensex 83,796.94 · STOXX 654.91 · Verstappen 1:26.381 · Yoon 23 years",
  font(14.5, True), CREAM, 878, 18, 2)

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
img.save(out, optimize=True)
print(out, img.size, os.path.getsize(out))
