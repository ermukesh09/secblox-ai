"""Diagram for the 9 Dec 2026 refresh of 'SOC 2 readiness assessment'.
Run from the repo root: python3 tools/diagrams_refresh_soc-2-readiness-assessment.py  (writes PNG + WebP to assets/blog/)"""
# reuse the shared drawing helpers without re-rendering the other diagrams
src = open("tools/diagrams_2026_12_07_daily.py").read().split("# 1. SOC 2 cost")[0]
ns = {}; exec(compile(src, "helpers", "exec"), ns)
base, brand, header, save, card, arrow, f = ns["base"], ns["brand"], ns["header"], ns["save"], ns["card"], ns["arrow"], ns["f"]
TEAL, VIOLET, AMBER, TEXT, MUTED, RED = ns["TEAL"], ns["VIOLET"], ns["AMBER"], ns["TEXT"], ns["MUTED"], ns["RED"]
CARD, LINE = ns["CARD"], ns["LINE"]

W, H = 1200, 900; im, d = base(W, H)
header(d, "SOC 2 READINESS ASSESSMENT", "What a readiness assessment produces", "Four deliverables you can act on before the audit")
outs = [("1  Scope", ["Criteria in scope", "Systems and vendors", "Type 1 or Type 2"], TEAL),
        ("2  Gap list", ["Mapped to criteria", "Status per control", "Evidence checked"], VIOLET),
        ("3  Roadmap", ["Risk-ranked", "Blockers first", "An owner per gap"], AMBER),
        ("4  Evidence plan", ["What auditors ask", "Where it comes from", "Ongoing collection"], RED)]
w, h, g = 245, 330, 26
for i, (t, items, c) in enumerate(outs):
    x = 70 + i * (w + g); y = 225
    d.rounded_rectangle((x, y, x + w, y + h), 18, fill=CARD, outline=LINE, width=2)
    d.rectangle((x, y, x + w, y + 8), fill=c)
    d.text((x + 20, y + 30), t, font=f("Inter-Bold", 25), fill=TEXT)
    yy = y + 100
    for it in items:
        d.ellipse((x + 22, yy + 9, x + 32, yy + 19), fill=c)
        d.text((x + 42, yy), it, font=f("Inter-Medium", 19), fill=MUTED); yy += 64
for i in range(4):
    cx = 70 + i * (w + g) + w // 2
    d.line((cx, 555, cx, 610), fill=MUTED, width=3)
d.line((70 + w // 2, 610, 70 + 3 * (w + g) + w // 2, 610), fill=MUTED, width=3)
d.polygon([(600, 668), (588, 648), (612, 648)], fill=MUTED); d.line((600, 610, 600, 650), fill=MUTED, width=3)
d.rounded_rectangle((70, 680, 1130, 760), 14, fill=(15, 45, 52))
d.text((96, 692), "Result: a realistic audit date", font=f("Inter-Bold", 26), fill=TEAL)
d.text((96, 728), "Readiness about 1–2 months  ·  remediation about 1–6 months", font=f("Inter-Medium", 20), fill=MUTED)
brand(im, d, W, H); save(im, "soc-2-readiness-assessment-outputs")
