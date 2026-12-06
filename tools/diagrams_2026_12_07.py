"""Diagrams for the 7 Dec 2026 refreshes (shadow AI, AI vendor tiering, SOC 2 LLM carve-out).
Run from the repo root: python3 tools/diagrams_2026_12_07.py  (writes PNG + WebP to assets/blog/)"""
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

# 1. Shadow AI governance cycle
W, H = 1200, 900; im, d = base(W, H)
header(d, "SHADOW AI GOVERNANCE", "Find it, decide, then keep watching", "A repeatable cycle, run at least quarterly")
steps = [("1  Discover", ["CASB, web gateway", "SSO and OAuth grants", "Browser extensions", "Expenses, survey"], TEAL),
         ("2  Assess", ["Which data goes in?", "Personal or company?", "Training, retention", "Access it needs"], VIOLET),
         ("3  Decide", ["Approve", "Approve with limits", "Swap for approved", "Block"], AMBER),
         ("4  Monitor", ["CASB alerts", "Monthly OAuth check", "Quarterly review", "Evidence for SOC 2"], TEAL)]
x = 70; bw = 245; gap = 27
for i, (t, items, c) in enumerate(steps):
    d.rounded_rectangle((x, 230, x+bw, 650), 18, fill=CARD, outline=LINE, width=2)
    d.rectangle((x, 230, x+bw, 238), fill=c)
    d.text((x+22, 262), t, font=f("Inter-Bold", 30), fill=TEXT)
    yy = 330
    for it in items:
        d.ellipse((x+24, yy+9, x+34, yy+19), fill=c)
        d.text((x+46, yy), it, font=f("Inter-Medium", 20), fill=MUTED); yy += 72
    if i < 3: arrow(d, x+bw+2, 440, x+bw+gap-2, 440)
    x += bw + gap
d.rounded_rectangle((70, 690, 1130, 770), 16, fill=(15, 45, 52))
d.text((100, 712), "Key rule: company data only goes into company-managed AI accounts", font=f("Inter-Bold", 26), fill=TEAL)
brand(im, d, W, H); save(im, "shadow-ai-governance-cycle")

# 2. AI vendor risk tiering matrix
W, H = 1200, 900; im, d = base(W, H)
header(d, "AI VENDOR RISK ASSESSMENT", "Tier vendors before you send questions", "Data sensitivity x business criticality decides review depth")
gx, gy, cw, ch = 310, 240, 273, 150
labels_y = ["Customer / regulated data", "Confidential data", "Public / internal data"]
labels_x = ["Low criticality", "Medium", "Core to product"]
tiers = [["Standard", "Full", "Full"], ["Light", "Standard", "Full"], ["Light", "Light", "Standard"]]
col = {"Light": (TEAL, "Light review: 5 questions"), "Standard": (AMBER, "Standard: data, security, incidents"), "Full": (RED, "Full: all 25 + report + contract")}
for r in range(3):
    d.text((70, gy + r*ch + 55), labels_y[r], font=f("Inter-SemiBold", 18), fill=MUTED)
    for c in range(3):
        t = tiers[r][c]; cc = col[t][0]; x0, y0 = gx + c*cw, gy + r*ch
        d.rounded_rectangle((x0+6, y0+6, x0+cw-6, y0+ch-6), 16, fill=CARD, outline=cc, width=3)
        tw = d.textlength(t, font=f("Inter-Bold", 30)); d.text((x0+cw/2-tw/2, y0+ch/2-20), t, font=f("Inter-Bold", 30), fill=cc)
for c in range(3):
    tw = d.textlength(labels_x[c], font=f("Inter-SemiBold", 18)); d.text((gx + c*cw + cw/2 - tw/2, gy + 3*ch + 8), labels_x[c], font=f("Inter-SemiBold", 18), fill=MUTED)
x = 70
for t in ["Light", "Standard", "Full"]:
    cc, desc = col[t]; d.ellipse((x, 751, x+16, 767), fill=cc); d.text((x+26, 745), desc, font=f("Inter-Medium", 19), fill=TEXT); x += d.textlength(desc, font=f("Inter-Medium", 19)) + 70
brand(im, d, W, H); save(im, "ai-vendor-risk-tiering")

# 3. SOC 2 carve-out for an LLM provider
W, H = 1200, 900; im, d = base(W, H)
header(d, "SOC 2 AND LLM VENDORS", "How a carved-out LLM provider fits", "Your report tests your controls; the provider is named but not tested")
d.rounded_rectangle((70, 220, 700, 720), 22, outline=TEAL, width=3, fill=(10, 18, 32))
d.text((100, 240), "Your SOC 2 system boundary (tested)", font=f("Inter-Bold", 24), fill=TEAL)
inner = [("Your app + AI feature", "Prompts, retrieval, output handling"),
         ("Your controls", "Access, keys, change mgmt, monitoring"),
         ("Vendor review of the provider", "Annual report review, contract terms")]
yy = 295
for t, s in inner:
    d.rounded_rectangle((100, yy, 670, yy+120), 16, fill=CARD, outline=LINE, width=2)
    d.text((125, yy+22), t, font=f("Inter-Bold", 26), fill=TEXT); d.text((125, yy+68), s, font=f("Inter-Medium", 20), fill=MUTED)
    yy += 140
d.rounded_rectangle((800, 330, 1130, 600), 22, outline=VIOLET, width=3, fill=CARD)
for i, line in enumerate(["LLM provider", "Subservice org", "CARVED OUT", "(not tested)"]):
    fnt = f("Inter-Bold", 28) if i in (0, 2) else f("Inter-Medium", 22)
    c = TEXT if i == 0 else (AMBER if i == 2 else MUTED)
    tw = d.textlength(line, font=fnt); d.text((965 - tw/2, 365 + i*52), line, font=fnt, fill=c)
arrow(d, 702, 420, 796, 420, TEAL)
d.line((704, 510, 796, 510), fill=VIOLET, width=4); d.polygon([(704, 510), (718, 501), (718, 519)], fill=VIOLET)
d.text((715, 380), "data", font=f("Inter-SemiBold", 18), fill=TEAL)
d.text((715, 520), "CSOCs", font=f("Inter-SemiBold", 18), fill=VIOLET)
d.rounded_rectangle((70, 745, 1130, 800), 14, fill=(15, 45, 52))
d.text((95, 757), "CSOCs = controls you rely on the provider for: no training, retention limits, security", font=f("Inter-SemiBold", 21), fill=TEAL)
brand(im, d, W, H); save(im, "soc-2-llm-carve-out")
print("ok")
