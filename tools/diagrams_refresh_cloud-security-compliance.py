"""Diagram for the 9 Dec 2026 refresh of /blog/cloud-security-compliance/ (shared responsibility + framework mapping).
Run from the repo root: python3 tools/diagrams_refresh_cloud-security-compliance.py  (writes PNG + WebP to assets/blog/)"""
# reuse the shared drawing helpers without re-rendering the other diagrams
src = open("tools/diagrams_2026_12_07_daily.py").read().split("# 1. SOC 2 cost")[0]
ns = {}; exec(compile(src, "helpers", "exec"), ns)
base, brand, header, save, card, arrow, f = ns["base"], ns["brand"], ns["header"], ns["save"], ns["card"], ns["arrow"], ns["f"]
TEAL, VIOLET, AMBER, TEXT, MUTED, CARD, LINE, RED = ns["TEAL"], ns["VIOLET"], ns["AMBER"], ns["TEXT"], ns["MUTED"], ns["CARD"], ns["LINE"], ns["RED"]

W, H = 1200, 900; im, d = base(W, H)
header(d, "CLOUD SECURITY COMPLIANCE", "What you own, and what it maps to", "Your provider's reports cover its side only")
# shared responsibility bands
d.rounded_rectangle((70, 205, 1130, 255), 14, fill=CARD, outline=MUTED, width=2)
d.text((94, 217), "Provider: security OF the cloud", font=f("Inter-Bold", 22), fill=MUTED)
d.text((520, 219), "data centres, hardware, hypervisor, core network", font=f("Inter-Medium", 19), fill=MUTED)
d.rounded_rectangle((70, 265, 1130, 315), 14, fill=CARD, outline=TEAL, width=2)
d.text((94, 277), "You: security IN the cloud", font=f("Inter-Bold", 22), fill=TEAL)
d.text((520, 279), "identities, configuration, network rules, data", font=f("Inter-Medium", 19), fill=TEXT)
# mapping grid
cx = [94, 560, 760, 960]; heads = ["Your cloud control", "SOC 2", "ISO 27001", "GDPR"]
y = 335
d.rounded_rectangle((70, y, 1130, 690), 16, fill=CARD, outline=LINE, width=2)
for x, h in zip(cx, heads): d.text((x, y + 16), h, font=f("Inter-Bold", 22), fill=TEAL if x > 100 else TEXT)
rows = [("SSO, MFA, least-privilege roles", "CC6"), ("Audit logs and threat detection", "CC7"),
        ("Infrastructure as code, reviewed", "CC8"), ("Encryption at rest and in transit", "CC6 / C1"),
        ("Backups and tested restores", "A1")]
yy = y + 62
for name, soc in rows:
    d.line((90, yy - 8, 1110, yy - 8), fill=LINE, width=2)
    d.text((94, yy + 8), name, font=f("Inter-Medium", 21), fill=TEXT)
    d.text((560, yy + 8), soc, font=f("Inter-Bold", 21), fill=VIOLET)
    d.text((760, yy + 8), "Annex A", font=f("Inter-Bold", 21), fill=AMBER)
    d.text((960, yy + 8), "Art. 32", font=f("Inter-Bold", 21), fill=TEAL)
    yy += 58
d.rounded_rectangle((70, 705, 1130, 785), 16, fill=(15, 45, 52))
d.text((100, 727), "Build each control once, map it to every framework", font=f("Inter-Bold", 27), fill=TEAL)
brand(im, d, W, H); save(im, "cloud-security-compliance-mapping")
