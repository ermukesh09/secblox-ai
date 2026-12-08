"""Diagram for the 9 Dec 2026 refresh of 'AWS security assessment'.
Run from the repo root: python3 tools/diagrams_refresh_aws-security-assessment.py  (writes PNG + WebP to assets/blog/)"""
# reuse the shared drawing helpers without re-rendering the other diagrams
src = open("tools/diagrams_2026_12_07_daily.py").read().split("# 1. SOC 2 cost")[0]
ns = {}; exec(compile(src, "helpers", "exec"), ns)
base, brand, header, save, card, arrow, f = ns["base"], ns["brand"], ns["header"], ns["save"], ns["card"], ns["arrow"], ns["f"]
TEAL, VIOLET, AMBER, TEXT, MUTED, RED = ns["TEAL"], ns["VIOLET"], ns["AMBER"], ns["TEXT"], ns["MUTED"], ns["RED"]
CARD, LINE = ns["CARD"], ns["LINE"]

W, H = 1200, 900; im, d = base(W, H)
header(d, "AWS SECURITY ASSESSMENT", "Seven steps, ten areas", "Automated checks plus expert review, across every account and region")
# left: process steps
d.text((70, 212), "PROCESS", font=f("Inter-Bold", 20), fill=MUTED)
steps = [("Scope", "accounts, regions, standard"), ("Read-only access", "time-limited IAM role"),
         ("Automated baseline", "Security Hub CSPM, Config"), ("Expert review", "IAM, architecture, recovery"),
         ("Pen test (optional)", "app, APIs, exposed infra"), ("Risk-ranked report", "fixes with owners"),
         ("Re-test", "critical and high fixed")]
y = 246
for i, (t, s) in enumerate(steps):
    c = [TEAL, VIOLET, AMBER][i % 3]
    d.rounded_rectangle((70, y, 470, y + 64), 14, fill=CARD, outline=LINE, width=2)
    d.ellipse((84, y + 14, 120, y + 50), fill=c)
    n = str(i + 1); tw = d.textlength(n, font=f("Inter-Bold", 20)); d.text((102 - tw / 2, y + 19), n, font=f("Inter-Bold", 20), fill=(7, 11, 20))
    d.text((136, y + 7), t, font=f("Inter-Bold", 21), fill=TEXT)
    d.text((136, y + 35), s, font=f("Inter-Medium", 17), fill=MUTED)
    y += 74
# right: ten areas
d.text((520, 212), "ASSESSMENT AREAS", font=f("Inter-Bold", 20), fill=MUTED)
areas = [("Accounts", "Organizations, SCPs"), ("Root user", "MFA, no access keys"),
         ("Identity", "SSO, temporary creds"), ("Permissions", "least privilege"),
         ("Logging", "CloudTrail, Config"), ("Detection", "GuardDuty alerts"),
         ("Network", "no open admin ports"), ("Data", "KMS, TLS, no public S3"),
         ("Vulns & backups", "Inspector, restore test"), ("Incident response", "plan and runbooks")]
bw, bh, gx, gy = 295, 90, 20, 14
for i, (t, s) in enumerate(areas):
    col, row = i % 2, i // 2
    x = 520 + col * (bw + gx); yy = 246 + row * (bh + gy)
    c = [TEAL, VIOLET, AMBER, RED, TEAL][row]
    d.rounded_rectangle((x, yy, x + bw, yy + bh), 14, fill=CARD, outline=LINE, width=2)
    d.rectangle((x, yy, x + 8, yy + bh), fill=c)
    d.text((x + 24, yy + 14), t, font=f("Inter-Bold", 22), fill=TEXT)
    d.text((x + 24, yy + 50), s, font=f("Inter-Medium", 18), fill=c)
d.rounded_rectangle((520, 766, 1130, 806), 12, fill=(15, 45, 52))
d.text((540, 774), "Findings double as SOC 2 evidence", font=f("Inter-Bold", 21), fill=TEAL)
brand(im, d, W, H); save(im, "aws-security-assessment-process")
