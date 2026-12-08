"""Diagram for the 9 Dec 2026 refresh of /blog/prompt-injection-controls-soc-2/ (layered defences).
Run from the repo root: python3 tools/diagrams_refresh_prompt-injection-controls-soc-2.py  (writes PNG + WebP to assets/blog/)"""
# reuse the shared drawing helpers without re-rendering the other diagrams
src = open("tools/diagrams_2026_12_07_daily.py").read().split("# 1. SOC 2 cost")[0]
ns = {}; exec(compile(src, "helpers", "exec"), ns)
base, brand, header, save, card, arrow, f = ns["base"], ns["brand"], ns["header"], ns["save"], ns["card"], ns["arrow"], ns["f"]
TEAL, VIOLET, AMBER, TEXT, MUTED, CARD, LINE, RED = ns["TEAL"], ns["VIOLET"], ns["AMBER"], ns["TEXT"], ns["MUTED"], ns["CARD"], ns["LINE"], ns["RED"]

W, H = 1200, 900; im, d = base(W, H)
header(d, "PROMPT INJECTION CONTROLS", "Five layers, no single fix", "Each layer assumes the one before it can fail")
# untrusted input
d.rounded_rectangle((70, 205, 1130, 247), 14, outline=RED, width=2)
t = "Untrusted input: user prompts, documents, web pages, tickets, emails"
tw = d.textlength(t, font=f("Inter-SemiBold", 21)); d.text((600 - tw / 2, 214), t, font=f("Inter-SemiBold", 21), fill=RED)
layers = [("Input handling", TEAL, "Separate instructions from data, screen and normalise content"),
          ("Privilege limits", VIOLET, "Model sees only what the user may see; tools scoped and allow-listed"),
          ("Output handling", AMBER, "Treat output as untrusted: validate, encode, check for leaks"),
          ("Human approval", TEAL, "A person confirms sending, paying, deleting or changing access"),
          ("Monitoring", VIOLET, "Log prompts and tool calls, alert on anomalies, respond")]
y, rh, gap = 268, 70, 13
for i, (name, c, desc) in enumerate(layers):
    inset = i * 14
    d.rounded_rectangle((70 + inset, y, 1130 - inset, y + rh), 14, fill=CARD, outline=c, width=2)
    d.text((96 + inset, y + 8), f"{i + 1}  {name}", font=f("Inter-Bold", 24), fill=TEXT)
    d.text((96 + inset, y + 40), desc, font=f("Inter-Medium", 19), fill=MUTED)
    y += rh + gap
d.rounded_rectangle((70, 705, 1130, 785), 16, fill=(15, 45, 52))
d.text((100, 727), "Goal: a successful injection reaches nothing that matters", font=f("Inter-Bold", 27), fill=TEAL)
brand(im, d, W, H); save(im, "prompt-injection-controls-soc-2-layers")
