"""Diagram for the 9 Dec 2026 refresh of 'How to choose a SOC 2 auditor'.
Run from the repo root: python3 tools/diagrams_refresh_how-to-choose-a-soc-2-auditor.py  (writes PNG + WebP to assets/blog/)"""
# reuse the shared drawing helpers without re-rendering the other diagrams
src = open("tools/diagrams_2026_12_07_daily.py").read().split("# 1. SOC 2 cost")[0]
ns = {}; exec(compile(src, "helpers", "exec"), ns)
base, brand, header, save, card, arrow, f = ns["base"], ns["brand"], ns["header"], ns["save"], ns["card"], ns["arrow"], ns["f"]
TEAL, VIOLET, AMBER, TEXT, MUTED, RED = ns["TEAL"], ns["VIOLET"], ns["AMBER"], ns["TEXT"], ns["MUTED"], ns["RED"]
CARD, LINE = ns["CARD"], ns["LINE"]

W, H = 1200, 900; im, d = base(W, H)
header(d, "HOW TO CHOOSE A SOC 2 AUDITOR", "Auditor selection scorecard", "Gate on the must-haves, then score each firm on fit")
# must-haves
d.text((70, 212), "MUST-HAVES  (fail one = drop the firm)", font=f("Inter-Bold", 20), fill=RED)
must = ["Licensed CPA firm", "Peer reviewed", "Independent of readiness"]
x = 70
for m in must:
    w = 340
    d.rounded_rectangle((x, 246, x + w, 304), 14, fill=CARD, outline=RED, width=2)
    d.text((x + 20, 262), "✓", font=f("Inter-Bold", 24), fill=RED)
    d.text((x + 52, 262), m, font=f("Inter-Bold", 22), fill=TEXT)
    x += w + 20
d.text((70, 330), "FIT  (score each firm 1–5)", font=f("Inter-Bold", 20), fill=TEAL)
fit = [("Startup experience", "SaaS clients at your size"),
       ("Cloud and AI familiarity", "AWS / Azure / Google Cloud, LLM carve-outs"),
       ("Type 1 and Type 2 options", "window lengths for a first Type 2"),
       ("Written scope and inclusions", "samples, retests, revisions spelled out"),
       ("Committed dates", "fieldwork, draft and final report"),
       ("Buyer acceptance", "reports accepted in your market")]
y = 364
for i, (t, s) in enumerate(fit):
    c = TEAL if i % 2 == 0 else VIOLET
    d.rounded_rectangle((70, y, 1130, y + 54), 12, fill=CARD, outline=LINE, width=2)
    d.rectangle((70, y, 78, y + 54), fill=c)
    d.text((96, y + 14), t, font=f("Inter-Bold", 21), fill=TEXT)
    d.text((440, y + 16), s, font=f("Inter-Medium", 19), fill=MUTED)
    for k in range(5):
        cx = 930 + k * 38
        d.ellipse((cx, y + 17, cx + 20, y + 37), outline=c, width=2)
    y += 62
brand(im, d, W, H); save(im, "how-to-choose-a-soc-2-auditor-scorecard")
