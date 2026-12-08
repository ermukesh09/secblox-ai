"""Diagram for the 9 Dec 2026 refresh of 'Continuous SOC 2 compliance'.
Run from the repo root: python3 tools/diagrams_refresh_continuous-soc-2-compliance.py  (writes PNG + WebP to assets/blog/)"""
# reuse the shared drawing helpers without re-rendering the other diagrams
src = open("tools/diagrams_2026_12_07_daily.py").read().split("# 1. SOC 2 cost")[0]
ns = {}; exec(compile(src, "helpers", "exec"), ns)
base, brand, header, save, card, arrow, f = ns["base"], ns["brand"], ns["header"], ns["save"], ns["card"], ns["arrow"], ns["f"]
TEAL, VIOLET, AMBER, TEXT, MUTED, RED = ns["TEAL"], ns["VIOLET"], ns["AMBER"], ns["TEXT"], ns["MUTED"], ns["RED"]
CARD, LINE = ns["CARD"], ns["LINE"]

W, H = 1200, 900; im, d = base(W, H)
header(d, "CONTINUOUS SOC 2 COMPLIANCE", "A year-round SOC 2 calendar", "Example 12-month Type 2 period; your policies set the exact timing")
X0, X1 = 330, 1100; MW = (X1 - X0) / 12
def mx(m): return X0 + (m - 0.5) * MW   # centre of month m (1..12)
# month axis
for m in range(1, 13):
    t = f"M{m}"; tw = d.textlength(t, font=f("Inter-SemiBold", 17))
    d.text((mx(m) - tw / 2, 212), t, font=f("Inter-SemiBold", 17), fill=MUTED)
lanes = [("Continuous", "logs, alerts, changes", TEAL), ("Monthly", "alerts, vulns, backups", VIOLET),
         ("Quarterly", "user access reviews", AMBER), ("Annual", "spread across the year", RED),
         ("Renewal", "no gap in coverage", TEAL)]
LY, LH, LG = 248, 90, 12
for i, (t, s, c) in enumerate(lanes):
    y = LY + i * (LH + LG)
    d.rounded_rectangle((70, y, 1130, y + LH), 14, fill=CARD, outline=LINE, width=2)
    d.rectangle((70, y, 78, y + LH), fill=c)
    d.text((94, y + 18), t, font=f("Inter-Bold", 22), fill=TEXT)
    d.text((94, y + 52), s, font=f("Inter-Medium", 17), fill=c)
def ly(i): return LY + i * (LH + LG)
# continuous bar
y = ly(0); d.rounded_rectangle((X0, y + 34, X1, y + 58), 12, fill=TEAL)
# monthly dots
y = ly(1)
for m in range(1, 13): d.ellipse((mx(m) - 11, y + 35, mx(m) + 11, y + 57), fill=VIOLET)
# quarterly markers
y = ly(2)
for m in (3, 6, 9, 12):
    d.rounded_rectangle((mx(m) - 30, y + 30, mx(m) + 30, y + 62), 10, fill=AMBER)
    t = f"Q{m // 3}"; tw = d.textlength(t, font=f("Inter-Bold", 18)); d.text((mx(m) - tw / 2, y + 35), t, font=f("Inter-Bold", 18), fill=(7, 11, 20))
# annual tasks (two staggered rows)
y = ly(3)
tasks = [(2, "Risk assessment", 0), (4, "Policy review", 1), (6, "Pen test", 0), (8, "BCP/DR test", 1), (10, "IR tabletop", 0)]
for m, t, row in tasks:
    tw = d.textlength(t, font=f("Inter-Bold", 17)); x = max(X0, min(mx(m) - tw / 2 - 12, X1 - tw - 34))
    yy = y + 10 + row * 38
    d.rounded_rectangle((x, yy, x + tw + 24, yy + 32), 10, outline=RED, width=2)
    d.text((x + 12, yy + 5), t, font=f("Inter-Bold", 17), fill=RED)
# renewal lane
y = ly(4)
d.rounded_rectangle((mx(10) - 20, y + 14, 1118, y + 78), 12, fill=(15, 45, 52))
d.text((mx(10) - 4, y + 20), "Period closes;", font=f("Inter-Bold", 17), fill=TEAL)
d.text((mx(10) - 4, y + 46), "next one starts at once", font=f("Inter-Medium", 16), fill=TEAL)
d.text((X0 + 8, y + 22), "Scope changes and system", font=f("Inter-SemiBold", 17), fill=MUTED)
d.text((X0 + 8, y + 48), "description kept current", font=f("Inter-SemiBold", 17), fill=MUTED)
d.rounded_rectangle((70, 770, 1130, 806), 10, fill=(15, 45, 52))
d.text((92, 776), "Fieldwork and bridge letter follow; your auditor confirms dates", font=f("Inter-Bold", 19), fill=TEAL)
brand(im, d, W, H); save(im, "continuous-soc-2-compliance-calendar")
