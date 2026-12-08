"""Diagram for the 9 Dec 2026 refresh of 'SOC 2 audit process'.
Run from the repo root: python3 tools/diagrams_refresh_soc-2-audit-process.py  (writes PNG + WebP to assets/blog/)"""
# reuse the shared drawing helpers without re-rendering the other diagrams
src = open("tools/diagrams_2026_12_07_daily.py").read().split("# 1. SOC 2 cost")[0]
ns = {}; exec(compile(src, "helpers", "exec"), ns)
base, brand, header, save, card, arrow, f = ns["base"], ns["brand"], ns["header"], ns["save"], ns["card"], ns["arrow"], ns["f"]
TEAL, VIOLET, AMBER, TEXT, MUTED, RED = ns["TEAL"], ns["VIOLET"], ns["AMBER"], ns["TEXT"], ns["MUTED"], ns["RED"]
CARD, LINE = ns["CARD"], ns["LINE"]

W, H = 1200, 900; im, d = base(W, H)
header(d, "SOC 2 AUDIT PROCESS", "Eight steps from scope to renewal", "Typical planning ranges; your audit firm confirms dates")
steps = [("1", "Scope", "criteria, systems, report type", TEAL),
         ("2", "Readiness", "gap assessment · 1–2 months", TEAL),
         ("3", "Remediation", "fix gaps · 1–6 months", VIOLET),
         ("4", "Auditor selection", "licensed CPA firm, same scope", VIOLET),
         ("5", "Type 1 date / Type 2 window", "window 3, 6 or 12 months", AMBER),
         ("6", "Fieldwork", "walkthroughs, samples · 2–6 weeks", AMBER),
         ("7", "Report", "draft ~3 wks, final 1–2 wks later", RED),
         ("8", "Renewal", "next period, usually annual", RED)]
cw, ch, gx, gy = 470, 104, 120, 22
for i, (n, t, s, c) in enumerate(steps):
    col = i // 4; row = i % 4
    x = 70 + col * (cw + gx); y = 225 + row * (ch + gy)
    d.rounded_rectangle((x, y, x + cw, y + ch), 16, fill=CARD, outline=LINE, width=2)
    d.rectangle((x, y, x + 8, y + ch), fill=c)
    d.ellipse((x + 26, y + 30, x + 70, y + 74), fill=c)
    tw = d.textlength(n, font=f("Inter-Bold", 24)); d.text((x + 48 - tw / 2, y + 37), n, font=f("Inter-Bold", 24), fill=(7, 11, 20))
    d.text((x + 90, y + 20), t, font=f("Inter-Bold", 24), fill=TEXT)
    d.text((x + 90, y + 58), s, font=f("Inter-Medium", 19), fill=MUTED)
    if row < 3:
        d.line((x + 48, y + ch, x + 48, y + ch + gy), fill=MUTED, width=3)
# connector: right edge of step 4 -> up the gap -> into step 5
ymid4 = 225 + ch // 2 + 3 * (ch + gy); ymid5 = 225 + ch // 2; xg = 70 + cw + gx // 2
d.line((70 + cw + 4, ymid4, xg, ymid4), fill=MUTED, width=4)
d.line((xg, ymid4, xg, ymid5), fill=MUTED, width=4)
arrow(d, xg, ymid5, 70 + cw + gx - 8, ymid5)
d.rounded_rectangle((70, 740, 1130, 792), 14, fill=(15, 45, 52))
d.text((96, 751), "Type 1: about 3–6 months  ·  first Type 2: about 6–12+ months", font=f("Inter-Bold", 24), fill=TEAL)
brand(im, d, W, H); save(im, "soc-2-audit-process-steps")
