"""Diagrams for the 7 Dec 2026 daily run (SOC 2 cost refresh, cloud security assessment checklist).
Run from the repo root: python3 tools/diagrams_2026_12_07_daily.py  (writes PNG + WebP to assets/blog/)"""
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
    d.text((x+24, y+30), title, font=f("Inter-Bold", 27), fill=TEXT)
    d.text((x+24, y+74), price, font=f("InterDisplay-Bold", 30), fill=c)
    yy = y+140
    for it in items:
        d.ellipse((x+26, yy+9, x+36, yy+19), fill=c)
        d.text((x+48, yy), it, font=f("Inter-Medium", 20), fill=MUTED); yy += 46

# 1. SOC 2 cost: who you pay
W, H = 1200, 900; im, d = base(W, H)
header(d, "SOC 2 COST FOR STARTUPS", "Who you pay, and for what", "Most early-stage startups: around $5K all-in, no hassle")
bw, gap, y0, h0 = 330, 35, 230, 440
card(d, 70, y0, bw, h0, TEAL, "Secblox", "from $2,500", ["Scoping and gap fixes", "Policies and evidence", "Pen test included", "Cloud security assessment", "Works with audit firm"])
card(d, 70+bw+gap, y0, bw, h0, VIOLET, "CPA audit firm", "$1,500 - $10K", ["Via firms we work with", "Paid to the firm directly", "Wider scope costs more", "Issues the SOC 2 report", "Annual renewal"])
card(d, 70+2*(bw+gap), y0, bw, h0, AMBER, "Your own costs", "varies", ["Team time", "Platform (optional)", "Missing security tools", "Cloud-native first", "Size it to headcount"])
arrow(d, 70+bw+2, 450, 70+bw+gap-2, 450); arrow(d, 70+2*bw+gap+2, 450, 70+2*(bw+gap)-2, 450)
d.rounded_rectangle((70, 705, 1130, 785), 16, fill=(15, 45, 52))
d.text((100, 727), "Startups: around $5K all-in, cloud assessment included", font=f("Inter-Bold", 27), fill=TEAL)
brand(im, d, W, H); save(im, "soc-2-cost-who-you-pay")

# 2. Cloud security assessment flow
W, H = 1200, 900; im, d = base(W, H)
header(d, "CLOUD SECURITY ASSESSMENT CHECKLIST", "Five steps, eight areas", "Works the same on AWS, Azure and Google Cloud")
steps = [("1 Scope", TEAL), ("2 Scan", VIOLET), ("3 Review", AMBER), ("4 Fix", TEAL), ("5 Evidence", VIOLET)]
x = 70; bw = 190; gap = 27
for i, (t, c) in enumerate(steps):
    d.rounded_rectangle((x, 220, x+bw, 310), 16, fill=CARD, outline=c, width=3)
    tw = d.textlength(t, font=f("Inter-Bold", 26)); d.text((x+(bw-tw)/2, 248), t, font=f("Inter-Bold", 26), fill=TEXT)
    if i < 4: arrow(d, x+bw+2, 265, x+bw+gap-2, 265)
    x += bw + gap
areas = ["Accounts and governance", "Identity and access", "Logging and monitoring", "Data protection",
         "Network exposure", "Workloads", "Backups and recovery", "Incident readiness"]
cols = [TEAL, VIOLET, AMBER, TEAL, VIOLET, AMBER, TEAL, VIOLET]
for i, a in enumerate(areas):
    cx = 70 + (i % 2) * 540; cy = 360 + (i // 2) * 82
    d.rounded_rectangle((cx, cy, cx+520, cy+66), 14, fill=CARD, outline=LINE, width=2)
    d.rectangle((cx, cy, cx+8, cy+66), fill=cols[i])
    d.text((cx+30, cy+18), a, font=f("Inter-SemiBold", 26), fill=TEXT)
d.rounded_rectangle((70, 705, 1130, 785), 16, fill=(15, 45, 52))
d.text((100, 727), "Every finding gets an owner, a fix date and a SOC 2 control", font=f("Inter-Bold", 27), fill=TEAL)
brand(im, d, W, H); save(im, "cloud-security-assessment-checklist-flow")
