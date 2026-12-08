"""Diagram for the 9 Dec 2026 refresh of 'ISO 42001 certification cost and timeline'.
Run from the repo root: python3 tools/diagrams_refresh_iso-42001-certification-cost-timeline.py  (writes PNG + WebP to assets/blog/)"""
# reuse the shared drawing helpers without re-rendering the other diagrams
src = open("tools/diagrams_2026_12_07_daily.py").read().split("# 1. SOC 2 cost")[0]
ns = {}; exec(compile(src, "helpers", "exec"), ns)
base, brand, header, save, card, arrow, f = ns["base"], ns["brand"], ns["header"], ns["save"], ns["card"], ns["arrow"], ns["f"]
TEAL, VIOLET, AMBER, TEXT, MUTED, RED = ns["TEAL"], ns["VIOLET"], ns["AMBER"], ns["TEXT"], ns["MUTED"], ns["RED"]
CARD, LINE = ns["CARD"], ns["LINE"]

W, H = 1200, 900; im, d = base(W, H)
header(d, "ISO 42001 CERTIFICATION", "The path to an ISO 42001 certificate", "Audit durations from published certification-process guidance")

def step(x, y, w, h, c, title, lines):
    d.rounded_rectangle((x, y, x + w, y + h), 16, fill=CARD, outline=LINE, width=2)
    d.rectangle((x, y, x + w, y + 8), fill=c)
    d.text((x + 20, y + 24), title, font=f("Inter-Bold", 23), fill=TEXT)
    yy = y + 62
    for i, ln in enumerate(lines):
        d.text((x + 20, yy), ln, font=f("Inter-SemiBold" if i == 0 else "Inter-Medium", 18), fill=c if i == 0 else MUTED); yy += 28

def label(x, y, t, c=MUTED):
    d.text((x, y), t, font=f("Inter-Bold", 18), fill=c)

# row 1: preparation (Secblox scope)
label(70, 212, "PREPARE  ·  you + Secblox", TEAL)
bw, bh, y1 = 320, 170, 245
xs = [70, 440, 810]
step(xs[0], y1, bw, bh, TEAL, "1. Gap assessment", ["Secblox from $2,000", "Scope, role, gaps", "Remediation plan"])
step(xs[1], y1, bw, bh, VIOLET, "2. Build the AIMS", ["Secblox readiness from $5,000", "Policy, risk and impact", "assessments, SoA"])
step(xs[2], y1, bw, bh, AMBER, "3. Operate it", ["3+ months, per one body's guide", "Internal audit and", "management review"])
for i in range(2):
    arrow(d, xs[i] + bw + 6, y1 + bh // 2, xs[i + 1] - 8, y1 + bh // 2)

# row 2: certification body audit
label(70, 452, "CERTIFY  ·  accredited certification body, billed separately", VIOLET)
y2, bw2 = 485, 237
xs2 = [70, 335, 600, 865]
step(xs2[0], y2, bw2, bh, TEAL, "4. Stage 1", ["Typically 1–2 days", "Documents and", "AIMS design"])
step(xs2[1], y2, bw2, bh, MUTED, "Gap", ["Typically 4–12 weeks", "Fix Stage 1 findings", "Max about 6 months"])
step(xs2[2], y2, bw2, bh, VIOLET, "5. Stage 2", ["About 3–9+ days", "Is the AIMS", "working?"])
step(xs2[3], y2, 265, bh, AMBER, "6. Certificate", ["Valid three years", "Issued by the", "certification body"])
for i in range(3):
    arrow(d, xs2[i] + bw2 + 4, y2 + bh // 2, xs2[i + 1] - 6, y2 + bh // 2)

d.rounded_rectangle((70, 690, 1130, 770), 16, fill=(15, 45, 52))
d.text((96, 702), "Then: surveillance audits in years 2 and 3", font=f("Inter-Bold", 25), fill=TEAL)
d.text((96, 738), "About a third of the initial audit time each, then recertification", font=f("Inter-Medium", 20), fill=MUTED)
brand(im, d, W, H); save(im, "iso-42001-certification-cost-timeline-path")
