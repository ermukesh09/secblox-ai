"""Diagram for the 9 Dec 2026 refresh of /blog/nist-ai-rmf-explained/ (Govern-Map-Measure-Manage cycle).
Run from the repo root: python3 tools/diagrams_refresh_nist-ai-rmf-explained.py  (writes PNG + WebP to assets/blog/)"""
# reuse the shared drawing helpers without re-rendering the other diagrams
src = open("tools/diagrams_2026_12_07_daily.py").read().split("# 1. SOC 2 cost")[0]
ns = {}; exec(compile(src, "helpers", "exec"), ns)
base, brand, header, save, card, arrow, f = ns["base"], ns["brand"], ns["header"], ns["save"], ns["card"], ns["arrow"], ns["f"]
TEAL, VIOLET, AMBER, TEXT, MUTED, CARD, LINE = ns["TEAL"], ns["VIOLET"], ns["AMBER"], ns["TEXT"], ns["MUTED"], ns["CARD"], ns["LINE"]

W, H = 1200, 900; im, d = base(W, H)
header(d, "NIST AI RMF 1.0", "Govern, Map, Measure, Manage", "Govern runs across everything; the other three repeat for each AI system")
# Govern: cross-cutting bar
d.rounded_rectangle((70, 215, 1130, 310), 18, fill=CARD, outline=TEAL, width=3)
d.text((100, 232), "Govern", font=f("Inter-Bold", 30), fill=TEAL)
d.text((100, 272), "Policies, owners, risk tolerance, AI vendors, training", font=f("Inter-Medium", 22), fill=MUTED)
bw, gap, y0, h0 = 320, 50, 350, 290
cols = [("Map", "context", VIOLET, ["AI inventory and owners", "Data, users, impacts", "What could go wrong"]),
        ("Measure", "test", AMBER, ["Evals and red teaming", "Metrics and baselines", "Monitor in production"]),
        ("Manage", "act", TEAL, ["Treat, accept or avoid", "Third-party AI risk", "Incidents and fixes"])]
for i, (t, p, c, items) in enumerate(cols):
    x = 70 + i * (bw + gap)
    arrow(d, x + bw // 2, 312, x + bw // 2, y0 - 4, c=TEAL)
    card(d, x, y0, bw, h0, c, t, p, items)
    if i < 2: arrow(d, x + bw + 4, y0 + h0 // 2, x + bw + gap - 4, y0 + h0 // 2)
# loop back from Manage to Map
lx1, lx2, ly = 70 + 2 * (bw + gap) + bw // 2, 70 + bw // 2, 672
d.line((lx1, y0 + h0 + 4, lx1, ly), fill=MUTED, width=4); d.line((lx1, ly, lx2, ly), fill=MUTED, width=4)
d.line((lx2, ly, lx2, y0 + h0 + 16), fill=MUTED, width=4)
d.polygon([(lx2, y0 + h0 + 4), (lx2 - 9, y0 + h0 + 18), (lx2 + 9, y0 + h0 + 18)], fill=MUTED)
t = "repeat as systems change"; tw = d.textlength(t, font=f("Inter-Medium", 20))
d.rectangle((600 - tw / 2 - 12, ly - 14, 600 + tw / 2 + 12, ly + 14), fill=(7, 11, 20))
d.text((600 - tw / 2, ly - 12), t, font=f("Inter-Medium", 20), fill=MUTED)
d.rounded_rectangle((70, 705, 1130, 785), 16, fill=(15, 45, 52))
d.text((100, 727), "Voluntary, no certification: evidence it, then map to SOC 2", font=f("Inter-Bold", 27), fill=TEAL)
brand(im, d, W, H); save(im, "nist-ai-rmf-explained-cycle")
