"""Diagram for the 10 Dec 2026 daily run (AWS SOC 2 compliance: who proves what).
Run from the repo root: python3 tools/diagrams_2026_12_10.py  (writes PNG + WebP to assets/blog/)"""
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

def put(d, x, y, t, font, fill, maxw):
    assert d.textlength(t, font=font) <= maxw, f"overflow: {t}"
    d.text((x, y), t, font=font, fill=fill)

W, H = 1200, 900; im, d = base(W, H)
put(d, 70, 60, "AWS SOC 2 COMPLIANCE", f("Inter-Bold", 24), TEAL, 1060)
put(d, 70, 98, "Who proves what to your auditor", f("InterDisplay-ExtraBold", 46), TEXT, 1060)
put(d, 70, 160, "AWS has its own SOC 2 report. It stops where your setup starts.", f("Inter-Medium", 22), MUTED, 1060)
cols = [("AWS proves", "Covered by the AWS report", VIOLET,
         ["Data centres", "Hardware and hosts", "Core network", "Managed platforms", "AWS service changes"]),
        ("Shared", "Each side does its own part", AMBER,
         ["Patching", "Configuration", "Staff training"]),
        ("You prove", "Tested in your own audit", TEAL,
         ["Access, MFA and reviews", "Logs kept and checked", "Encryption settings", "Change approvals", "Restore tests", "Review of AWS's report"])]
bw, gap, y0, h0 = 330, 35, 220, 440
for i, (t, sub, c, items) in enumerate(cols):
    x = 70 + i*(bw+gap)
    d.rounded_rectangle((x, y0, x+bw, y0+h0), 18, fill=CARD, outline=c if i == 2 else LINE, width=3 if i == 2 else 2)
    d.rectangle((x+2, y0, x+bw-2, y0+8), fill=c)
    put(d, x+24, y0+28, t, f("InterDisplay-Bold", 32), c, bw-40)
    put(d, x+24, y0+74, sub, f("Inter-Medium", 19), MUTED, bw-40)
    yy = y0+126
    for it in items:
        d.ellipse((x+26, yy+9, x+36, yy+19), fill=c)
        put(d, x+50, yy, it, f("Inter-SemiBold", 21), TEXT, bw-66); yy += 48
d.rounded_rectangle((70, 690, 1130, 785), 16, fill=(15, 45, 52))
put(d, 100, 706, "Turn on a CloudTrail trail first", f("Inter-Bold", 25), TEAL, 1000)
put(d, 100, 744, "Default event history keeps 90 days. A Type 2 window can be longer.", f("Inter-Medium", 20), TEXT, 1000)
brand(im, d, W, H); save(im, "aws-soc-2-compliance-split")
