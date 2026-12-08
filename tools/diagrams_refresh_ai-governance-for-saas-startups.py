"""Diagram for the 9 Dec 2026 refresh of /blog/ai-governance-for-saas-startups/ (suggested 90-day starter plan).
Run from the repo root: python3 tools/diagrams_refresh_ai-governance-for-saas-startups.py  (writes PNG + WebP to assets/blog/)"""
# reuse the shared drawing helpers without re-rendering the other diagrams
src = open("tools/diagrams_2026_12_07_daily.py").read().split("# 1. SOC 2 cost")[0]
ns = {}; exec(compile(src, "helpers", "exec"), ns)
base, brand, header, save, card, arrow, f = ns["base"], ns["brand"], ns["header"], ns["save"], ns["card"], ns["arrow"], ns["f"]
TEAL, VIOLET, AMBER, RED, TEXT, MUTED, CARD, LINE = ns["TEAL"], ns["VIOLET"], ns["AMBER"], ns["RED"], ns["TEXT"], ns["MUTED"], ns["CARD"], ns["LINE"]

W, H = 1200, 900; im, d = base(W, H)
header(d, "AI GOVERNANCE FOR STARTUPS", "A suggested 90-day starter plan", "Four phases, mapped to the NIST AI RMF functions")
bw, gap, y0, h0 = 245, 27, 220, 440
cols = [("Weeks 1-3", "Map", TEAL, ["AI inventory", "Named owners", "Shadow AI check", "Data per system"]),
        ("Weeks 4-6", "Govern", VIOLET, ["AI policy", "Acceptable use", "Approval path", "Staff training"]),
        ("Weeks 7-9", "Measure", AMBER, ["Risk assessment", "Vendor reviews", "Test AI features", "Risk register"]),
        ("Weeks 10-13", "Manage", TEAL, ["Priority controls", "Monitoring", "AI incidents", "Leadership review"])]
for i, (t, p, c, items) in enumerate(cols):
    x = 70 + i * (bw + gap)
    card(d, x, y0, bw, h0, c, t, p, items)
    if i < 3: arrow(d, x + bw + 3, y0 + h0 // 2, x + bw + gap - 3, y0 + h0 // 2)
d.text((70, 680), "Govern runs across all phases. A plan to adapt, not a fixed sequence", font=f("Inter-Medium", 20), fill=MUTED)
d.rounded_rectangle((70, 720, 1130, 800), 16, fill=(15, 45, 52))
d.text((100, 742), "Build on SOC 2: one control set, one evidence trail", font=f("Inter-Bold", 27), fill=TEAL)
brand(im, d, W, H); save(im, "ai-governance-for-saas-startups-90-day-plan")
