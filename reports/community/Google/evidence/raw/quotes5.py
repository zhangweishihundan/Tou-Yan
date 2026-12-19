# -*- coding: utf-8 -*-
import re
base = r"<repo>\01-进行中\投研\AI_Berkshire_谷歌跑通_20261218\raw"
t = " ".join(open(base + r"\10q_q3_2026.txt", encoding="utf-8", errors="ignore").read().split())
for p in [r"Note 7\.|Note 8\.|Note 9\. Business", r"Business Combination", r"purchase price allocation|preliminary purchase price", r"goodwill of \$|goodwill of", r"total consideration", r"acquired .*?Wiz", r"March 11, 2026"]:
    ms = list(re.finditer(p, t, flags=re.I))[:3]
    for m in ms:
        s = m.start(); print(f"[{p[:25]}] {t[max(0,s-150):s+450]}"[:650])
    print("---")
t2 = " ".join(open(base + r"\10k_2025.txt", encoding="utf-8", errors="ignore").read().split())
for p in [r"Intersect.*?4\.8 billion", r"Intersect, a provider"]:
    for m in list(re.finditer(p, t2, flags=re.I))[:2]:
        s = m.start(); print(f"[10K {p[:20]}] {t2[max(0,s-200):s+400]}"[:650])
