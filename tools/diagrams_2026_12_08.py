"""Diagram for the 8 Dec 2026 daily run (cloud security assessment tools).
Run from the repo root: python3 tools/diagrams_2026_12_08.py  (writes PNG + WebP to assets/blog/)"""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
F = "/usr/share/fonts/opentype/inter/"
def f(n, s): return ImageFont.truetype(F + n + ".otf", s)
BG=(7,11,20); CARD=(17,26,46); LINE=(31,42,68); TEXT=(231,236,245); MUTED=(154,166,191); TEAL=(62,230,196); VIOLET=(124,140,255); AMBER=(255,190,92); RED=(255,110,110)
LOGO = Image.open("assets/logo.png").convert("RGBA")

def base(W, H):
    im = Image.new("RGB", (W, H), BG); glow = Image.new("RGB", (W, H), BG); g = ImageDraw.Draw(glow)
    g.ellipse((W-500, -300, W+300, 400), fill=(20, 60, 70)); g.ellipse((-400, H-400, 500, H+400), fill=(30, 32, 80))
    im = Image.blend(im, glow.filter(ImageFilter.GaussianBlur(170)), 0.55); d = ImageDraw.Draw(im)
    for x in range(0, W, 50): d.line((x, 0, x, H), fill=(11, 17, 30))
    for y in range(0, H, 50): d.line((0, y, W, y), fill=(11, 17, 30))
    return im, d

def brand(im, d, W, H):
    lg = LOGO.resize((38, 38)); im.paste(lg, (70, H-78), lg)
    d.text((118, H-76), "Secblox", font=f("InterDisplay-Bold", 28), fill=TEXT)
    t = "secblox.io"; fw = d.textlength(t, font=f("Inter-SemiBold", 24)); d.text((W-70-fw, H-72), t, font=f("Inter-SemiBold", 24), fill=TEAL)

def header(d, kicker, title, sub=None):
    d.text((70, 60), kicker, font=f("Inter-Bold", 24), fill=TEAL)
    d.text((70, 98), title, font=f("InterDisplay-ExtraBold", 46), fill=TEXT)
    if sub: d.text((70, 160), sub, font=f("Inter-Medium", 22), fill=MUTED)

def save(im, name):
    im.save(f"assets/blog/{name}.png", optimize=True)
    im.save(f"assets/blog/{name}.webp", "WEBP", quality=88, method=6)

def arrow(d, x1, y1, x2, y2, c=MUTED):
    d.line((x1, y1, x2, y2), fill=c, width=4)
    if x2 > x1: d.polygon([(x2, y2), (x2-14, y2-9), (x2-14, y2+9)], fill=c)
    else: d.polygon([(x2, y2), (x2-9, y2-14), (x2+9, y2-14)], fill=c)

def card(d, x, y, w, h, c, title, price, items):
    d.rounded_rectangle((x, y, x+w, y+h), 18, fill=CARD, outline=LINE, width=2)
    d.rectangle((x, y, x+w, y+8), fill=c)

# Cloud security assessment tools: layers, cheapest first
W, H = 1200, 900; im, d = base(W, H)
header(d, "CLOUD SECURITY ASSESSMENT TOOLS", "Free first, then pay for what's missing", "Each layer adds coverage; a person reviews every layer")
layers = [
    ("1  Free benchmarks", "CIS Foundations Benchmarks for AWS, Azure, Google Cloud", "Free", TEAL),
    ("2  Native posture tools", "Security Hub CSPM, Defender for Cloud, Security Command Center", "Free options", TEAL),
    ("3  Specialist scanners", "Infrastructure as code, images and VMs, identity and access", "Some free", VIOLET),
    ("4  Multi-cloud platform", "One view across clouds, attack paths, risk ranking", "Paid", AMBER),
]
y = 225; bh = 92; gap = 16
for t, sub, cost, c in layers:
    d.rounded_rectangle((70, y, 900, y+bh), 16, fill=CARD, outline=LINE, width=2)
    d.rectangle((70, y, 80, y+bh), fill=c)
    d.text((104, y+14), t, font=f("Inter-Bold", 27), fill=TEXT)
    d.text((104, y+54), sub, font=f("Inter-Medium", 19), fill=MUTED)
    d.rounded_rectangle((920, y+22, 1130, y+bh-22), 24, fill=(15, 45, 52) if c == TEAL else CARD, outline=c, width=2)
    tw = d.textlength(cost, font=f("Inter-Bold", 21)); d.text((1025-tw/2, y+33), cost, font=f("Inter-Bold", 21), fill=c)
    y += bh + gap
d.rounded_rectangle((70, y+8, 1130, y+98), 16, fill=(40, 30, 20), outline=AMBER, width=2)
d.text((100, y+22), "Human review on top: business context, real exposure, fix order", font=f("Inter-Bold", 25), fill=AMBER)
d.text((100, y+60), "Tools list findings. Someone has to decide which ones matter.", font=f("Inter-Medium", 20), fill=MUTED)
brand(im, d, W, H); save(im, "cloud-security-assessment-tools-layers")
