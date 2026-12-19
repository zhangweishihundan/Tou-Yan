import re
base = r"<repo>\01-进行中\投研\AI_Berkshire_谷歌跑通_20261218\raw"
q = re.sub(r"\s+", " ", open(base + r"\10q_q3_2026.txt", encoding="utf-8", errors="ignore").read())
for p in ["0.22", "0.21", "quarterly cash dividend", "increased the quarterly", "dividend"]:
    ms = [m.start() for m in re.finditer(re.escape(p), q, flags=re.I)][:3]
    print("="*8, p, len(ms))
    for s in ms:
        print(" ...", q[max(0,s-200):s+260].strip(), "...")
