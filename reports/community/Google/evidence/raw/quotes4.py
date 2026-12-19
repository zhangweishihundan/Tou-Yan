# -*- coding: utf-8 -*-
import re
base = r"<repo>\01-进行中\投研\AI_Berkshire_谷歌跑通_20261218\raw"
t = " ".join(open(base + r"\10q_q3_2026.txt", encoding="utf-8", errors="ignore").read().split())
for p in [r"Wiz.*?purchase consideration|purchase consideration.*?Wiz", r"aggregate purchase", r"remaining available under the ATM|remaining capacity", r"increased the quarterly cash dividend", r"cash dividends of \$", r"\$40\.0 billion.*?ATM|ATM Program.*?billion", r"36 million|12 million.*?Class C", r"we issued .*? Class A and .*? Class C"]:
    for m in list(re.finditer(p, t, flags=re.I))[:3]:
        s = m.start(); print(f"[{p[:30]}] {t[max(0,s-350):s+500]}"[:900])
    print("---")
