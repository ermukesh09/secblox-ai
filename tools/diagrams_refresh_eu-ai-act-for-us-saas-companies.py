"""Diagram for the 9 Dec 2026 refresh of /blog/eu-ai-act-for-us-saas-companies/ (timeline of obligations).
Run from the repo root: python3 tools/diagrams_refresh_eu-ai-act-for-us-saas-companies.py  (writes PNG + WebP to assets/blog/)"""
# reuse the shared drawing helpers without re-rendering the other diagrams
src = open("tools/diagrams_2026_12_07_daily.py").read().split("# 1. SOC 2 cost")[0]
ns = {}; exec(compile(src, "helpers", "exec"), ns)
base, brand, header, save, card, arrow, f = ns["base"], ns["brand"], ns["header"], ns["save"], ns["card"], ns["arrow"], ns["f"]
TEAL, VIOLET, AMBER, RED, TEXT, MUTED, CARD, LINE = ns["TEAL"], ns["VIOLET"], ns["AMBER"], ns["RED"], ns["TEXT"], ns["MUTED"], ns["CARD"], ns["LINE"]

W, H = 1200, 900; im, d = base(W, H)
header(d, "EU AI ACT FOR US COMPANIES", "What applies, and when", "In scope when your AI system's output is used in the EU (Article 2)")
rows = [("2 Feb 2025", "Prohibited practices and AI literacy", TEAL, True),
        ("2 Aug 2025", "General-purpose AI model obligations", TEAL, True),
        ("2 Aug 2026", "Article 50 transparency; enforcement starts", TEAL, True),
        ("2 Dec 2026", "New prohibitions; GenAI marking grace ends", TEAL, True),
        ("2 Dec 2027", "High-risk rules for Annex III systems", AMBER, False),
        ("2 Aug 2028", "High-risk AI in regulated products (Annex I)", AMBER, False)]
y = 222; lx = 120
d.line((lx, y + 30, lx, y + 5 * 78 + 30), fill=LINE, width=6)
for i, (dt, txt, c, done) in enumerate(rows):
    yy = y + i * 78
    if i == 4:  # "today" marker between Dec 2026 and Dec 2027
        d.line((lx - 30, yy - 9, 1130, yy - 9), fill=VIOLET, width=2)
        t = "You are here: Dec 2026"; tw = d.textlength(t, font=f("Inter-Bold", 18))
        d.rectangle((1130 - tw - 20, yy - 22, 1130, yy + 4), fill=(7, 11, 20))
        d.text((1130 - tw - 10, yy - 21), t, font=f("Inter-Bold", 18), fill=VIOLET)
    d.ellipse((lx - 15, yy + 15, lx + 15, yy + 45), fill=c if done else (7, 11, 20), outline=c, width=4)
    d.rounded_rectangle((170, yy + 4, 1130, yy + 58), 14, fill=CARD, outline=LINE, width=2)
    d.text((196, yy + 16), dt, font=f("Inter-Bold", 24), fill=c)
    d.text((370, yy + 17), txt, font=f("Inter-Medium", 23), fill=TEXT)
d.text((170, 694), "Teal: already applies. Amber: later dates set by the 2026 Digital Omnibus", font=f("Inter-Medium", 20), fill=MUTED)
d.rounded_rectangle((70, 730, 1130, 800), 16, fill=(15, 45, 52))
d.text((100, 747), "Most US SaaS work now: inventory, roles, Article 50", font=f("Inter-Bold", 27), fill=TEAL)
brand(im, d, W, H); save(im, "eu-ai-act-for-us-saas-companies-timeline")
