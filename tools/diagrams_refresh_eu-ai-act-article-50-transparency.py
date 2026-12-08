"""Diagram for the 9 Dec 2026 refresh of /blog/eu-ai-act-article-50-transparency/ (provider vs deployer duties).
Run from the repo root: python3 tools/diagrams_refresh_eu-ai-act-article-50-transparency.py  (writes PNG + WebP to assets/blog/)"""
# reuse the shared drawing helpers without re-rendering the other diagrams
src = open("tools/diagrams_2026_12_07_daily.py").read().split("# 1. SOC 2 cost")[0]
ns = {}; exec(compile(src, "helpers", "exec"), ns)
base, brand, header, save, card, arrow, f = ns["base"], ns["brand"], ns["header"], ns["save"], ns["card"], ns["arrow"], ns["f"]
TEAL, VIOLET, AMBER, TEXT, MUTED = ns["TEAL"], ns["VIOLET"], ns["AMBER"], ns["TEXT"], ns["MUTED"]

W, H = 1200, 900; im, d = base(W, H)
header(d, "EU AI ACT ARTICLE 50", "Who must do what", "Applies since 2 August 2026. One SaaS company can be both roles")
bw, gap, y0, h0 = 500, 60, 220, 460
card(d, 70, y0, bw, h0, VIOLET, "Provider", "builds the AI system", [
    "50(1): tell people it's an AI", "Unless obvious from context", "50(2): machine-readable marking",
    "Synthetic audio, image, video, text", "Pre-Aug 2026 GenAI: from 2 Dec 2026", "Info at first interaction"])
card(d, 70 + bw + gap, y0, bw, h0, AMBER, "Deployer", "uses it under its authority", [
    "50(3): emotion recognition notice", "50(3): biometric categorisation notice", "50(4): disclose deepfakes",
    "50(4): disclose AI public-interest text", "Not if human-reviewed and edited", "Info at first exposure"])
d.rounded_rectangle((70, 705, 1130, 785), 16, fill=(15, 45, 52))
d.text((100, 727), "Clear notice by first interaction. Fines up to €15M or 3%", font=f("Inter-Bold", 27), fill=TEAL)
brand(im, d, W, H); save(im, "eu-ai-act-article-50-transparency-roles")
