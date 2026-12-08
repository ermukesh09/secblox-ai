"""Diagram for the 9 Dec 2026 refresh of 'Cloud security architecture for SaaS startups'.
Run from the repo root: python3 tools/diagrams_refresh_cloud-security-architecture.py  (writes PNG + WebP to assets/blog/)"""
# reuse the shared drawing helpers without re-rendering the other diagrams
src = open("tools/diagrams_2026_12_07_daily.py").read().split("# 1. SOC 2 cost")[0]
ns = {}; exec(compile(src, "helpers", "exec"), ns)
base, brand, header, save, card, arrow, f = ns["base"], ns["brand"], ns["header"], ns["save"], ns["card"], ns["arrow"], ns["f"]
TEAL, VIOLET, AMBER, TEXT, MUTED, RED = ns["TEAL"], ns["VIOLET"], ns["AMBER"], ns["TEXT"], ns["MUTED"], ns["RED"]
CARD, LINE = ns["CARD"], ns["LINE"]

def box(x1, y1, x2, y2, c, title, lines, tsize=22):
    d.rounded_rectangle((x1, y1, x2, y2), 14, fill=CARD, outline=LINE, width=2)
    d.rectangle((x1, y1, x2, y1 + 7), fill=c)
    d.text((x1 + 18, y1 + 20), title, font=f("Inter-Bold", tsize), fill=TEXT)
    yy = y1 + 56
    for ln in lines:
        d.text((x1 + 18, yy), ln, font=f("Inter-Medium", 17), fill=MUTED); yy += 26

W, H = 1200, 900; im, d = base(W, H)
header(d, "CLOUD SECURITY ARCHITECTURE", "SaaS reference architecture on AWS", "Separate accounts, central identity, private data, central logs")
# identity bar
d.rounded_rectangle((70, 205, 1130, 255), 14, fill=(15, 45, 52))
d.text((92, 216), "Identity provider  →  IAM Identity Center  ·  MFA  ·  short-lived role sessions", font=f("Inter-Bold", 21), fill=TEAL)
arrow(d, 600, 257, 600, 292, TEAL)
# organization frame
d.rounded_rectangle((70, 298, 1130, 730), 18, outline=VIOLET, width=2)
d.text((92, 310), "AWS Organizations  ·  SCP guardrails (keep logging on, approved regions only)", font=f("Inter-SemiBold", 18), fill=VIOLET)
# security OU
box(90, 348, 370, 500, AMBER, "Security tooling", ["GuardDuty", "Security Hub CSPM", "IAM Access Analyzer"])
box(90, 516, 370, 710, AMBER, "Log archive", ["Org CloudTrail trail", "AWS Config records", "Admins of workload", "accounts can't delete"])
# production account with tiers
d.rounded_rectangle((420, 348, 860, 710), 14, fill=CARD, outline=LINE, width=2)
d.rectangle((420, 348, 860, 355), fill=TEAL)
d.text((438, 366), "Production account", font=f("Inter-Bold", 22), fill=TEXT)
tiers = [("Public edge", "CDN + WAF + load balancer", RED), ("App tier (private subnets)", "IAM roles, Secrets Manager", VIOLET),
         ("Data tier (private, no public IP)", "KMS encryption, VPC endpoints", TEAL)]
ty = 408
for t, s, c in tiers:
    d.rounded_rectangle((440, ty, 840, ty + 84), 12, outline=c, width=2)
    d.text((458, ty + 12), t, font=f("Inter-Bold", 19), fill=c)
    d.text((458, ty + 46), s, font=f("Inter-Medium", 17), fill=MUTED)
    ty += 98
# staging / dev
box(890, 348, 1110, 520, VIOLET, "Staging", ["Same design,", "no customer data"])
box(890, 538, 1110, 710, VIOLET, "Development", ["Sandboxed,", "no production", "access"])
# logs arrow (production -> log archive), drawn leftwards
d.line((418, 640, 374, 640), fill=AMBER, width=4); d.polygon([(372, 640), (386, 631), (386, 649)], fill=AMBER)
d.text((376, 600), "logs", font=f("Inter-SemiBold", 17), fill=AMBER)
# backup band
d.rounded_rectangle((70, 748, 1130, 800), 14, fill=(15, 45, 52))
d.text((92, 760), "AWS Backup: cross-region and cross-account copies  ·  restore tested", font=f("Inter-Bold", 21), fill=TEAL)
brand(im, d, W, H); save(im, "cloud-security-architecture-saas-aws")
