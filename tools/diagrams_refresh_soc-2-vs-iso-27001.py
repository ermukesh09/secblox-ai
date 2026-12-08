"""Diagram for the 9 Dec 2026 refresh of SOC 2 vs ISO 27001.
Run from the repo root: python3 tools/diagrams_refresh_soc-2-vs-iso-27001.py  (writes PNG + WebP to assets/blog/)"""
# reuse the shared drawing helpers without re-rendering the other diagrams
src = open("tools/diagrams_2026_12_07_daily.py").read().split("# 1. SOC 2 cost")[0]
ns = {}; exec(compile(src, "helpers", "exec"), ns)
base, brand, header, save, card, arrow, f = ns["base"], ns["brand"], ns["header"], ns["save"], ns["card"], ns["arrow"], ns["f"]
TEAL, VIOLET, AMBER, TEXT, MUTED, RED = ns["TEAL"], ns["VIOLET"], ns["AMBER"], ns["TEXT"], ns["MUTED"], ns["RED"]

W, H = 1200, 900; im, d = base(W, H)
header(d, "SOC 2 VS ISO 27001", "Where the controls overlap", "One control set, two separate audits")
bw, gap, y0, h0 = 330, 35, 220, 450
cols = [("SOC 2 adds", "CPA report", VIOLET, ["System description", "Trust Services Criteria", "Type 2 window evidence", "Auditor's test results", "Optional criteria"]),
        ("Shared", "Build once", TEAL, ["Risk assessment", "Access control", "Change management", "Vendor management", "Incident response", "Logging, backups, BCP"]),
        ("ISO 27001 adds", "ISMS certificate", AMBER, ["ISMS scope", "Statement of Applicability", "Annex A control choices", "Internal audit", "Management review", "Continual improvement"])]
for i, (t, p, c, items) in enumerate(cols):
    x = 70 + i * (bw + gap)
    card(d, x, y0, bw, h0, c, t, p, items)
d.rounded_rectangle((70, 700, 1130, 780), 16, fill=(15, 45, 52))
d.text((100, 722), "Map each control to both, collect evidence once", font=f("Inter-Bold", 27), fill=TEAL)
brand(im, d, W, H); save(im, "soc-2-vs-iso-27001-overlap")
