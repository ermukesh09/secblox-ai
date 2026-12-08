"""Diagram for the 9 Dec 2026 refresh of the SOC 2 Trust Services Criteria post.
Run from the repo root: python3 tools/diagrams_refresh_soc-2-trust-services-criteria.py  (writes PNG + WebP to assets/blog/)"""
# reuse the shared drawing helpers without re-rendering the other diagrams
src = open("tools/diagrams_2026_12_07_daily.py").read().split("# 1. SOC 2 cost")[0]
ns = {}; exec(compile(src, "helpers", "exec"), ns)
base, brand, header, save, card, arrow, f = ns["base"], ns["brand"], ns["header"], ns["save"], ns["card"], ns["arrow"], ns["f"]
TEAL, VIOLET, AMBER, TEXT, MUTED, RED = ns["TEAL"], ns["VIOLET"], ns["AMBER"], ns["TEXT"], ns["MUTED"], ns["RED"]
CARD, LINE = ns["CARD"], ns["LINE"]

W, H = 1200, 900; im, d = base(W, H)
header(d, "SOC 2 TRUST SERVICES CRITERIA", "Security first, then add on demand", "Four optional categories sit on top of the required common criteria")
bw, gap, y0, h0 = 245, 27, 220, 300
cols = [("Availability", "A1", TEAL, ["Optional", "Uptime, capacity", "Backup, recovery"]),
        ("Processing", "integrity PI1", AMBER, ["Optional", "Complete, valid,", "accurate output"]),
        ("Confidentiality", "C1", VIOLET, ["Optional", "Confidential data", "kept and disposed"]),
        ("Privacy", "P1 to P8", RED, ["Optional", "Personal info", "notice to disposal"])]
for i, (t, p, c, items) in enumerate(cols):
    x = 70 + i * (bw + gap)
    card(d, x, y0, bw, h0, c, t, p, items)
    d.line((x + bw // 2, y0 + h0 + 4, x + bw // 2, 560), fill=MUTED, width=4)
    d.polygon([(x + bw // 2, 548 + 12), (x + bw // 2 - 9, 546), (x + bw // 2 + 9, 546)], fill=MUTED)
# base layer: security / common criteria
d.rounded_rectangle((70, 572, 1130, 790), 18, fill=(15, 45, 52), outline=TEAL, width=3)
d.text((100, 592), "Security  =  the common criteria (CC1 to CC9)", font=f("Inter-Bold", 30), fill=TEAL)
d.text((100, 640), "Required in every SOC 2 report", font=f("InterDisplay-Bold", 26), fill=TEXT)
rows = ["Control environment, communication, risk assessment, monitoring, control activities",
        "Logical and physical access, system operations, change management, risk mitigation"]
for j, r in enumerate(rows):
    d.text((100, 690 + j * 40), r, font=f("Inter-Medium", 21), fill=MUTED)
brand(im, d, W, H); save(im, "soc-2-trust-services-criteria-layers")
