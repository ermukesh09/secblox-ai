"""Diagram for the 9 Dec 2026 refresh of /blog/ai-risk-assessment-template/ (assessment workflow).
Run from the repo root: python3 tools/diagrams_refresh_ai-risk-assessment-template.py  (writes PNG + WebP to assets/blog/)"""
# reuse the shared drawing helpers without re-rendering the other diagrams
src = open("tools/diagrams_2026_12_07_daily.py").read().split("# 1. SOC 2 cost")[0]
ns = {}; exec(compile(src, "helpers", "exec"), ns)
base, brand, header, save, card, arrow, f = ns["base"], ns["brand"], ns["header"], ns["save"], ns["card"], ns["arrow"], ns["f"]
TEAL, VIOLET, AMBER, TEXT, MUTED, CARD, LINE = ns["TEAL"], ns["VIOLET"], ns["AMBER"], ns["TEXT"], ns["MUTED"], ns["CARD"], ns["LINE"]

W, H = 1200, 900; im, d = base(W, H)
header(d, "AI RISK ASSESSMENT TEMPLATE", "Five steps, one risk register", "Run it per AI system, and again when the model, data or use changes")
steps = [("1  Inventory", TEAL, "Map", "List each AI system, its owner, purpose and data"),
         ("2  Identify risks", VIOLET, "Map", "Security, privacy, accuracy, fairness, vendor, legal"),
         ("3  Score", AMBER, "Measure", "Likelihood x impact on a 1-5 scale, from evidence"),
         ("4  Treat", TEAL, "Manage", "Controls, owner, due date, residual risk, decision"),
         ("5  Monitor", VIOLET, "Manage", "Metrics, review triggers, next review date")]
x0, y, rh, gap = 140, 212, 78, 14
for i, (t, c, fn, desc) in enumerate(steps):
    d.rounded_rectangle((x0, y, 1130, y + rh), 16, fill=CARD, outline=LINE, width=2)
    d.rectangle((x0, y, x0 + 8, y + rh), fill=c)
    d.text((x0 + 30, y + 12), t, font=f("Inter-Bold", 26), fill=TEXT)
    d.text((x0 + 30, y + 46), desc, font=f("Inter-Medium", 19), fill=MUTED)
    tw = d.textlength(fn, font=f("Inter-SemiBold", 20))
    d.rounded_rectangle((1110 - tw - 24, y + 22, 1110, y + 56), 14, outline=c, width=2)
    d.text((1110 - tw - 12, y + 27), fn, font=f("Inter-SemiBold", 20), fill=c)
    if i < 4: arrow(d, x0 + 60, y + rh + 1, x0 + 60, y + rh + gap - 1, c=MUTED)
    y += rh + gap
# loop from Monitor back to Inventory on the left
top_mid, bot_mid = 212 + rh // 2, 212 + 4 * (rh + gap) + rh // 2
d.line((x0 - 4, bot_mid, 95, bot_mid), fill=MUTED, width=4); d.line((95, bot_mid, 95, top_mid), fill=MUTED, width=4)
arrow(d, 95, top_mid, x0 - 4, top_mid)
d.rounded_rectangle((70, 705, 1130, 785), 16, fill=(15, 45, 52))
d.text((100, 727), "Same register feeds SOC 2, ISO 42001 and buyer questionnaires", font=f("Inter-Bold", 27), fill=TEAL)
brand(im, d, W, H); save(im, "ai-risk-assessment-template-workflow")
