"""Diagram for the 9 Dec 2026 daily run (cloud security assessment cost).
Run from the repo root: python3 tools/diagrams_2026_12_09.py  (writes PNG + WebP to assets/blog/)"""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
F = "/usr/share/fonts/opentype/inter/"
def f(n, s): return ImageFont.truetype(F + n + ".otf", s)
BG=(7,11,20); CARD=(17,26,46); LINE=(31,42,68); TEXT=(231,236,245); MUTED=(154,166,191); TEAL=(62,230,196); VIOLET=(124,140,255); AMBER=(255,190,92)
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

def save(im, name):
    im.save(f"assets/blog/{name}.png", optimize=True)
    im.save(f"assets/blog/{name}.webp", "WEBP", quality=88, method=6)

W, H = 1200, 900; im, d = base(W, H)
d.text((70, 60), "CLOUD SECURITY ASSESSMENT COST", font=f("Inter-Bold", 24), fill=TEAL)
d.text((70, 98), "Scope sets the price, not headcount", font=f("InterDisplay-ExtraBold", 46), fill=TEXT)
d.text((70, 160), "Five drivers of a quote, and where common prices sit", font=f("Inter-Medium", 22), fill=MUTED)
drivers = [("Accounts and regions", "Each account, subscription or project"),
           ("Number of clouds", "AWS, Azure, Google Cloud: priced per provider"),
           ("Manual review depth", "Identity chains, pipelines, restore tests"),
           ("Compliance mapping", "Findings mapped to SOC 2 criteria"),
           ("Remediation help", "Report only, or hands-on fixes")]
y = 215; bh = 70; gap = 12
for i, (t, sub) in enumerate(drivers, 1):
    d.rounded_rectangle((70, y, 600, y+bh), 14, fill=CARD, outline=LINE, width=2)
    d.rectangle((70, y, 79, y+bh), fill=VIOLET)
    d.text((100, y+10), f"{i}  {t}", font=f("Inter-Bold", 23), fill=TEXT)
    d.text((100, y+42), sub, font=f("Inter-Medium", 17), fill=MUTED)
    y += bh + gap
# price column
px = 640; pw = 490
d.text((px, 215), "Where prices sit", font=f("Inter-Bold", 23), fill=TEXT)
rows = [("Native tools", "Free tiers and trials", TEAL),
        ("Secblox assessment", "From $1,500, by scope", TEAL),
        ("Published estimate", "~$5,000-$25,000 per provider", AMBER),
        ("Penetration test", "A separate job, priced on its own", VIOLET)]
y = 258
for t, sub, c in rows:
    d.rounded_rectangle((px, y, px+pw, y+80), 14, fill=CARD, outline=c, width=2)
    d.text((px+22, y+10), t, font=f("Inter-Bold", 23), fill=c)
    d.text((px+22, y+44), sub, font=f("Inter-Medium", 19), fill=TEXT)
    y += 92
d.rounded_rectangle((70, 650, 1130, 760), 16, fill=(40, 30, 20), outline=AMBER, width=2)
d.text((100, 668), "Compare like for like: scan, assessment and pen test are different jobs", font=f("Inter-Bold", 24), fill=AMBER)
d.text((100, 710), "Published estimate: SecurityBudget.com, Nov 2026. Secblox price depends on scope.", font=f("Inter-Medium", 19), fill=MUTED)
brand(im, d, W, H); save(im, "cloud-security-assessment-cost-drivers")
