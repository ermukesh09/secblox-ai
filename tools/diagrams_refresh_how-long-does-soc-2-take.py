"""Diagram for the 9 Dec 2026 refresh of 'How long does SOC 2 take'.
Run from the repo root: python3 tools/diagrams_refresh_how-long-does-soc-2-take.py  (writes PNG + WebP to assets/blog/)"""
# reuse the shared drawing helpers without re-rendering the other diagrams
src = open("tools/diagrams_2026_12_07_daily.py").read().split("# 1. SOC 2 cost")[0]
ns = {}; exec(compile(src, "helpers", "exec"), ns)
base, brand, header, save, card, arrow, f = ns["base"], ns["brand"], ns["header"], ns["save"], ns["card"], ns["arrow"], ns["f"]
TEAL, VIOLET, AMBER, TEXT, MUTED, RED = ns["TEAL"], ns["VIOLET"], ns["AMBER"], ns["TEXT"], ns["MUTED"], ns["RED"]
CARD, LINE = ns["CARD"], ns["LINE"]

W, H = 1200, 900; im, d = base(W, H)
header(d, "HOW LONG DOES SOC 2 TAKE", "From kickoff to a SOC 2 report", "Typical planning ranges; phases often overlap")
# horizontal timeline: staggered phase bars
phases = [("Readiness", "1–2 months", TEAL, 70, 300),
          ("Remediation", "1–6 months", VIOLET, 250, 560),
          ("Type 1 (optional)", "report as of one date", AMBER, 500, 760),
          ("Type 2 observation window", "commonly 3, 6 or 12 months", TEAL, 560, 1010),
          ("Fieldwork", "about 2–6 weeks", VIOLET, 830, 1130),
          ("Report", "draft ~3 wks, final 1–2 wks", RED, 830, 1130)]
y = 225
for i, (t, dur, c, x1, x2) in enumerate(phases):
    d.rounded_rectangle((x1, y, x2, y + 62), 14, fill=CARD, outline=LINE, width=2)
    d.rectangle((x1, y, x1 + 8, y + 62), fill=c)
    d.text((x1 + 22, y + 6), t, font=f("Inter-Bold", 21), fill=TEXT)
    d.text((x1 + 22, y + 34), dur, font=f("Inter-Medium", 18), fill=c)
    y += 76
# time axis
ay = 700
arrow(d, 70, ay, 1130, ay)
for x, lab in [(70, "Kickoff"), (560, "Controls running"), (1010, "Window closes")]:
    d.ellipse((x - 7, ay - 7, x + 7, ay + 7), fill=TEAL)
    tw = d.textlength(lab, font=f("Inter-SemiBold", 19))
    d.text((max(70, min(x - tw / 2, 1110 - tw)), ay + 16), lab, font=f("Inter-SemiBold", 19), fill=MUTED)
d.rounded_rectangle((70, 760, 1130, 812), 14, fill=(15, 45, 52))
d.text((96, 771), "Type 1: about 3–6 months  ·  first Type 2: about 6–12+ months", font=f("Inter-Bold", 24), fill=TEAL)
brand(im, d, W, H); save(im, "how-long-does-soc-2-take-timeline")
