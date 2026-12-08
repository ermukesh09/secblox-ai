"""Diagram for the 9 Dec 2026 refresh of /blog/ai-acceptable-use-policy/ (policy structure).
Run from the repo root: python3 tools/diagrams_refresh_ai-acceptable-use-policy.py  (writes PNG + WebP to assets/blog/)"""
# reuse the shared drawing helpers without re-rendering the other diagrams
src = open("tools/diagrams_2026_12_07_daily.py").read().split("# 1. SOC 2 cost")[0]
ns = {}; exec(compile(src, "helpers", "exec"), ns)
base, brand, header, save, card, arrow, f = ns["base"], ns["brand"], ns["header"], ns["save"], ns["card"], ns["arrow"], ns["f"]
TEAL, VIOLET, AMBER, RED, TEXT, MUTED, CARD, LINE = ns["TEAL"], ns["VIOLET"], ns["AMBER"], ns["RED"], ns["TEXT"], ns["MUTED"], ns["CARD"], ns["LINE"]

W, H = 1200, 900; im, d = base(W, H)
header(d, "AI ACCEPTABLE USE POLICY", "Eight sections that do the work", "Short policy up front; the approved-tools list lives in an appendix")
d.rounded_rectangle((70, 215, 1130, 285), 16, fill=CARD, outline=TEAL, width=3)
d.text((100, 234), "Purpose and scope: all staff, contractors and AI tools, including agents", font=f("Inter-SemiBold", 24), fill=TEXT)
areas = [("1 Approved tools", "Company accounts only"), ("2 Data rules", "By data classification"),
         ("3 Prohibited uses", "Clear, specific examples"), ("4 Human review", "Before output is used"),
         ("5 Disclosure", "Tell people it's AI"), ("6 Incidents", "Report fast, no blame"),
         ("7 Training", "Onboarding and yearly"), ("8 Enforcement", "Monitoring, owner, review")]
cols = [TEAL, VIOLET, AMBER, TEAL, VIOLET, AMBER, TEAL, VIOLET]
for i, (a, s) in enumerate(areas):
    cx = 70 + (i % 2) * 540; cy = 310 + (i // 2) * 92
    d.rounded_rectangle((cx, cy, cx + 520, cy + 76), 14, fill=CARD, outline=LINE, width=2)
    d.rectangle((cx, cy, cx + 8, cy + 76), fill=cols[i])
    d.text((cx + 30, cy + 10), a, font=f("Inter-Bold", 25), fill=TEXT)
    d.text((cx + 30, cy + 44), s, font=f("Inter-Medium", 20), fill=MUTED)
d.rounded_rectangle((70, 705, 1130, 785), 16, fill=(15, 45, 52))
d.text((100, 727), "Approve good tools; don't just ban AI. Enforce, then review", font=f("Inter-Bold", 27), fill=TEAL)
brand(im, d, W, H); save(im, "ai-acceptable-use-policy-structure")
