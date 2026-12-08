"""Diagram for the 9 Dec 2026 refresh of 'SOC 2 Type 1 vs Type 2'.
Run from the repo root: python3 tools/diagrams_refresh_soc-2-type-1-vs-type-2.py  (writes PNG + WebP to assets/blog/)"""
# reuse the shared drawing helpers without re-rendering the other diagrams
src = open("tools/diagrams_2026_12_07_daily.py").read().split("# 1. SOC 2 cost")[0]
ns = {}; exec(compile(src, "helpers", "exec"), ns)
base, brand, header, save, card, arrow, f = ns["base"], ns["brand"], ns["header"], ns["save"], ns["card"], ns["arrow"], ns["f"]
TEAL, VIOLET, AMBER, TEXT, MUTED, RED = ns["TEAL"], ns["VIOLET"], ns["AMBER"], ns["TEXT"], ns["MUTED"], ns["RED"]
CARD, LINE = ns["CARD"], ns["LINE"]

W, H = 1200, 900; im, d = base(W, H)
header(d, "SOC 2 TYPE 1 VS TYPE 2", "A single date vs a period of time", "Both are SOC 2 reports; Type 2 adds operating effectiveness")

def lane(y, title, sub, c):
    d.rounded_rectangle((70, y, 1130, y + 230), 18, fill=CARD, outline=LINE, width=2)
    d.rectangle((70, y, 78, y + 230), fill=c)
    d.text((100, y + 22), title, font=f("Inter-Bold", 28), fill=TEXT)
    d.text((100, y + 62), sub, font=f("Inter-Medium", 20), fill=MUTED)
    ly = y + 150
    d.line((110, ly, 1090, ly), fill=MUTED, width=3)
    return ly

# Type 1 lane: one point in time
ly = lane(215, "Type 1", "Is the control design suitable as of one date?", AMBER)
x = 600
d.ellipse((x - 16, ly - 16, x + 16, ly + 16), fill=AMBER)
lab = "Report date"; tw = d.textlength(lab, font=f("Inter-SemiBold", 20))
d.text((x - tw / 2, ly + 26), lab, font=f("Inter-SemiBold", 20), fill=AMBER)

# Type 2 lane: observation window then fieldwork
ly = lane(475, "Type 2", "Did controls operate effectively throughout the period?", TEAL)
d.rounded_rectangle((150, ly - 18, 760, ly + 18), 12, fill=(15, 60, 62), outline=TEAL, width=2)
d.text((172, ly - 13), "Observation window: commonly 3, 6 or 12 months", font=f("Inter-Bold", 19), fill=TEAL)
d.rounded_rectangle((800, ly - 18, 1060, ly + 18), 12, fill=(30, 34, 80), outline=VIOLET, width=2)
d.text((822, ly - 13), "Fieldwork + report", font=f("Inter-Bold", 19), fill=VIOLET)
d.text((150, ly + 30), "Auditor samples evidence from across the whole window", font=f("Inter-Medium", 19), fill=MUTED)

d.rounded_rectangle((70, 735, 1130, 795), 14, fill=(15, 45, 52))
d.text((96, 748), "Most enterprise buyers ultimately ask for the Type 2", font=f("Inter-Bold", 25), fill=TEAL)
brand(im, d, W, H); save(im, "soc-2-type-1-vs-type-2-timeline")
