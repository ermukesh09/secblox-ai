"""Diagram for the 9 Dec 2026 refresh of the SOC 2 audit checklist for AI startups.
Run from the repo root: python3 tools/diagrams_refresh_soc-2-checklist-for-ai-startups.py  (writes PNG + WebP to assets/blog/)"""
# reuse the shared drawing helpers without re-rendering the other diagrams
src = open("tools/diagrams_2026_12_07_daily.py").read().split("# 1. SOC 2 cost")[0]
ns = {}; exec(compile(src, "helpers", "exec"), ns)
base, brand, header, save, card, arrow, f = ns["base"], ns["brand"], ns["header"], ns["save"], ns["card"], ns["arrow"], ns["f"]
TEAL, VIOLET, AMBER, TEXT, MUTED, RED = ns["TEAL"], ns["VIOLET"], ns["AMBER"], ns["TEXT"], ns["MUTED"], ns["RED"]

W, H = 1200, 900; im, d = base(W, H)
header(d, "SOC 2 FOR AI STARTUPS", "The path from scope to renewal", "Put the AI parts in scope on day one, then keep the controls running")
bw, gap, h0 = 330, 35, 235
rows = [(210, [("1. Scope", "AI in the boundary", TEAL, ["Models, prompts, RAG", "Provider carve-outs"]),
               ("2. Gaps", "Readiness review", TEAL, ["Policies vs reality", "Cloud and access gaps"]),
               ("3. Controls", "Fix and evidence", VIOLET, ["Prompt change control", "Pen test incl. LLM"])]),
        (495, [("4. Type 1", "Point in time", VIOLET, ["Design of controls", "Unblocks early deals"]),
               ("5. Type 2", "Observation window", AMBER, ["Evidence all period", "Bridge letter after"]),
               ("6. Renewal", "Every year", AMBER, ["New period, same controls", "Re-check AI scope"])])]
xs = [70 + i * (bw + gap) for i in range(3)]
for y0, cards in rows:
    for i, (t, p, c, items) in enumerate(cards):
        card(d, xs[i], y0, bw, h0, c, t, p, items)
        if i < 2: arrow(d, xs[i] + bw + 3, y0 + h0 // 2, xs[i] + bw + gap - 3, y0 + h0 // 2)
# connector from step 3 down to step 4
c3, c4 = xs[2] + bw // 2, xs[0] + bw // 2
d.line((c3, 447, c3, 470), fill=MUTED, width=4); d.line((c4, 470, c3, 470), fill=MUTED, width=4)
arrow(d, c4, 468, c4, 492)
d.text((70, 752), "Secblox prepares you; only a licensed CPA firm performs the audit and issues the report", font=f("Inter-Medium", 22), fill=MUTED)
brand(im, d, W, H); save(im, "soc-2-checklist-for-ai-startups-path")
