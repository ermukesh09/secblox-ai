"""Diagram for the 9 Dec 2026 refresh of /blog/zero-trust-for-ai-agents/ (zero trust controls around an agent).
Run from the repo root: python3 tools/diagrams_refresh_zero-trust-for-ai-agents.py  (writes PNG + WebP to assets/blog/)"""
# reuse the shared drawing helpers without re-rendering the other diagrams
src = open("tools/diagrams_2026_12_07_daily.py").read().split("# 1. SOC 2 cost")[0]
ns = {}; exec(compile(src, "helpers", "exec"), ns)
base, brand, header, save, card, arrow, f = ns["base"], ns["brand"], ns["header"], ns["save"], ns["card"], ns["arrow"], ns["f"]
TEAL, VIOLET, AMBER, TEXT, MUTED, CARD, LINE, RED = ns["TEAL"], ns["VIOLET"], ns["AMBER"], ns["TEXT"], ns["MUTED"], ns["CARD"], ns["LINE"], ns["RED"]

W, H = 1200, 900; im, d = base(W, H)
header(d, "ZERO TRUST FOR AI AGENTS", "Verify, scope and log every action", "No agent is trusted because of where it runs or who started it")
bw, gap, y0, h0 = 245, 27, 215, 400
cols = [("Identity", "who acts", TEAL, ["One per agent", "Linked to user", "In an inventory", "Revocable alone"]),
        ("Least privilege", "what it may do", VIOLET, ["Task-scoped tools", "Read before write", "No standing access", "Rate limits"]),
        ("Short-lived", "for how long", AMBER, ["Issued per task", "Expire on finish", "No keys in config", "Own key per tool"]),
        ("Approval", "risky actions", RED, ["Payments", "Deletions", "External emails", "Production change"])]
for i, (t, p, c, items) in enumerate(cols):
    x = 70 + i * (bw + gap)
    card(d, x, y0, bw, h0, c, t, p, items)
    if i < 3: arrow(d, x + bw + 2, 415, x + bw + gap - 2, 415)
d.rounded_rectangle((70, 632, 1130, 690), 14, fill=CARD, outline=VIOLET, width=2)
t = "Log prompts, tool calls and data access  >  alert  >  revoke or pause"
tw = d.textlength(t, font=f("Inter-SemiBold", 22)); d.text((600 - tw / 2, 648), t, font=f("Inter-SemiBold", 22), fill=TEXT)
d.rounded_rectangle((70, 705, 1130, 785), 16, fill=(15, 45, 52))
d.text((100, 727), "A hijacked agent reaches only what its task needs", font=f("Inter-Bold", 27), fill=TEAL)
brand(im, d, W, H); save(im, "zero-trust-for-ai-agents-controls")
