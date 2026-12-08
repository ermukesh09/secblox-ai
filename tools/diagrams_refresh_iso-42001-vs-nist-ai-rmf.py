"""Diagram for the 9 Dec 2026 refresh of 'ISO 42001 vs NIST AI RMF'.
Mappings follow the NIST AI RMF to ISO/IEC 42001 crosswalk listed on NIST's AI Resource Center.
Run from the repo root: python3 tools/diagrams_refresh_iso-42001-vs-nist-ai-rmf.py  (writes PNG + WebP to assets/blog/)"""
# reuse the shared drawing helpers without re-rendering the other diagrams
src = open("tools/diagrams_2026_12_07_daily.py").read().split("# 1. SOC 2 cost")[0]
ns = {}; exec(compile(src, "helpers", "exec"), ns)
base, brand, header, save, card, arrow, f = ns["base"], ns["brand"], ns["header"], ns["save"], ns["card"], ns["arrow"], ns["f"]
TEAL, VIOLET, AMBER, TEXT, MUTED, RED = ns["TEAL"], ns["VIOLET"], ns["AMBER"], ns["TEXT"], ns["MUTED"], ns["RED"]
CARD, LINE = ns["CARD"], ns["LINE"]

W, H = 1200, 900; im, d = base(W, H)
header(d, "ISO 42001 VS NIST AI RMF", "How the AI RMF maps onto an AIMS", "Main ISO 42001 clauses per function, from the crosswalk listed by NIST")
d.text((70, 208), "NIST AI RMF FUNCTION", font=f("Inter-Bold", 18), fill=MUTED)
d.text((470, 208), "ISO/IEC 42001 CLAUSES (AI MANAGEMENT SYSTEM)", font=f("Inter-Bold", 18), fill=MUTED)
rows = [("Govern", "Policy, accountability", TEAL, "Context, leadership, AI policy, roles (4, 5)", "Planning, support (6, 7) · management review (9.3)"),
        ("Map", "Context of each AI system", VIOLET, "Context and scope (4.1, 4.3) · AI objectives (6.2)", "AI system impact assessment (6.1.4) · documents (7.5)"),
        ("Measure", "Analyse, test, monitor", AMBER, "AI risk assessment (6.1.2, 8.2)", "Monitoring (9.1) · internal audit programme (9.2.2)"),
        ("Manage", "Act on risks, respond", RED, "AI risk treatment (6.1.3, 8.3)", "Review outputs (9.3) · corrective action (10.2)")]
y, rh = 240, 98
for name, sub, c, l1, l2 in rows:
    d.rounded_rectangle((70, y, 390, y + rh), 16, fill=CARD, outline=LINE, width=2)
    d.rectangle((70, y, 78, y + rh), fill=c)
    d.text((96, y + 16), name, font=f("Inter-Bold", 28), fill=c)
    d.text((96, y + 58), sub, font=f("Inter-Medium", 19), fill=MUTED)
    arrow(d, 398, y + rh // 2, 460, y + rh // 2, c)
    d.rounded_rectangle((470, y, 1130, y + rh), 16, fill=CARD, outline=LINE, width=2)
    d.text((494, y + 18), l1, font=f("Inter-SemiBold", 21), fill=TEXT)
    d.text((494, y + 56), l2, font=f("Inter-Medium", 19), fill=MUTED)
    y += rh + 16
d.rounded_rectangle((70, 708, 1130, 800), 16, fill=(15, 45, 52))
d.text((96, 720), "ISO 42001 adds the wrapper: scope, internal audit,", font=f("Inter-Bold", 24), fill=TEAL)
d.text((96, 760), "management review and an external certification audit", font=f("Inter-Medium", 20), fill=MUTED)
brand(im, d, W, H); save(im, "iso-42001-vs-nist-ai-rmf-mapping")
