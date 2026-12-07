"""Diagram for the 7 Dec 2026 weekly SEO run (SOC 2 consultant vs compliance platform).
Run from the repo root: python3 tools/diagrams_seo_2026_12_07.py  (writes PNG + WebP to assets/blog/)"""
# reuse the shared drawing helpers without re-rendering the other diagrams
src = open("tools/diagrams_2026_12_07_daily.py").read().split("# 1. SOC 2 cost")[0]
ns = {}; exec(compile(src, "helpers", "exec"), ns)
base, brand, header, save, card, arrow, f = ns["base"], ns["brand"], ns["header"], ns["save"], ns["card"], ns["arrow"], ns["f"]
TEAL, VIOLET, AMBER, TEXT, MUTED = ns["TEAL"], ns["VIOLET"], ns["AMBER"], ns["TEXT"], ns["MUTED"]
RED = ns["RED"]

W, H = 1200, 900; im, d = base(W, H)
header(d, "SOC 2 CONSULTANT VS COMPLIANCE PLATFORM", "Who does what in a SOC 2 project", "Neither the consultant nor the platform issues the report")
bw, gap, y0, h0 = 245, 27, 230, 440
cols = [("Your team", "owns it", TEAL, ["Runs controls", "Approves policies", "Fixes findings", "Keeps it going"]),
        ("Consultant", "implements", VIOLET, ["Scopes the audit", "Fixes cloud gaps", "Writes policies", "Audit support"]),
        ("Platform", "tracks", AMBER, ["Optional", "Automated checks", "Evidence uploads", "Dashboards"]),
        ("CPA firm", "audits", RED, ["Independent", "Tests controls", "Issues report", "Annual renewal"])]
for i, (t, p, c, items) in enumerate(cols):
    x = 70 + i * (bw + gap)
    card(d, x, y0, bw, h0, c, t, p, items)
    if i < 3: arrow(d, x + bw + 2, 450, x + bw + gap - 2, 450)
d.rounded_rectangle((70, 705, 1130, 785), 16, fill=(15, 45, 52))
d.text((100, 727), "The platform shows gaps; implementation closes them", font=f("Inter-Bold", 27), fill=TEAL)
brand(im, d, W, H); save(im, "soc-2-consultant-vs-platform-roles")
