"""Diagram for the 9 Dec 2026 refresh of /blog/cloud-security-posture-management/ (the CSPM loop).
Run from the repo root: python3 tools/diagrams_refresh_cloud-security-posture-management.py  (writes PNG + WebP to assets/blog/)"""
# reuse the shared drawing helpers without re-rendering the other diagrams
src = open("tools/diagrams_2026_12_07_daily.py").read().split("# 1. SOC 2 cost")[0]
ns = {}; exec(compile(src, "helpers", "exec"), ns)
base, brand, header, save, card, arrow, f = ns["base"], ns["brand"], ns["header"], ns["save"], ns["card"], ns["arrow"], ns["f"]
TEAL, VIOLET, AMBER, TEXT, MUTED, CARD, LINE, RED = ns["TEAL"], ns["VIOLET"], ns["AMBER"], ns["TEXT"], ns["MUTED"], ns["CARD"], ns["LINE"], ns["RED"]

W, H = 1200, 900; im, d = base(W, H)
header(d, "CLOUD SECURITY POSTURE MANAGEMENT", "The CSPM loop for a startup", "Native checks first, then a short list someone owns")
bw, gap, y0, h0 = 245, 27, 215, 380
cols = [("1 Enable", "everywhere", TEAL, ["AWS Security Hub", "Azure Defender", "Google SCC", "All accounts"]),
        ("2 Triage", "fix now first", AMBER, ["Public resources", "Admin, no MFA", "Exposed keys", "Suppress + reason"]),
        ("3 Fix", "at the source", VIOLET, ["Correct the IaC", "Pipeline checks", "Guardrails", "Re-scan to close"]),
        ("4 Evidence", "for the audit", TEAL, ["Dated findings", "Fix history", "Weekly review", "Owner sign-off"])]
for i, (t, p, c, items) in enumerate(cols):
    x = 70 + i * (bw + gap)
    card(d, x, y0, bw, h0, c, t, p, items)
    if i < 3: arrow(d, x + bw + 2, 405, x + bw + gap - 2, 405)
# loop back from evidence to enable
x1 = 70 + 3 * (bw + gap) + bw // 2; x0 = 70 + bw // 2; yb = 650
d.line((x1, y0 + h0 + 4, x1, yb), fill=MUTED, width=4); d.line((x1, yb, x0, yb), fill=MUTED, width=4)
d.line((x0, yb, x0, y0 + h0 + 18), fill=MUTED, width=4)
d.polygon([(x0, y0 + h0 + 4), (x0 - 9, y0 + h0 + 18), (x0 + 9, y0 + h0 + 18)], fill=MUTED)
t = "repeat every week"; fnt = f("Inter-SemiBold", 21); tw = d.textlength(t, font=fnt)
d.rectangle((600 - tw / 2 - 12, yb - 16, 600 + tw / 2 + 12, yb + 16), fill=(9, 14, 26)); d.text((600 - tw / 2, yb - 13), t, font=fnt, fill=MUTED)
d.rounded_rectangle((70, 705, 1130, 785), 16, fill=(15, 45, 52))
d.text((100, 727), "Ownership of findings matters more than the tool", font=f("Inter-Bold", 27), fill=TEAL)
brand(im, d, W, H); save(im, "cloud-security-posture-management-loop")
