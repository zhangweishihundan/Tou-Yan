# -*- coding: utf-8 -*-
import re
base = r"<repo>\01-进行中\投研\AI_Berkshire_谷歌跑通_20261218\raw"
def snips(fn, pats, w=380, n=2):
    t = " ".join(open(base + "\\" + fn, encoding="utf-8", errors="ignore").read().split())
    print("=" * 12, fn)
    for p in pats:
        ms = list(re.finditer(p, t, flags=re.I))[:n]
        if not ms: print(f"[{p}] NOMATCH"); continue
        for m in ms:
            s = m.start(); print(f"[{p}] {t[max(0,s-w):s+w]}"[:820])
snips("10q_q3_2026.txt", [r"Aggregate net proceeds were \\$ 19", r"equity distribution agreement", r"remaining available under the equity", r"Wiz.*closed|closed.*Wiz|March 11, 2026", r"total purchase consideration", r"goodwill of", r"Accrued legal", r"13\.8 billion|13,8"])
snips("10k_2025.txt", [r"employees as of December 31, 2025", r"We had [\d,]+ employees", r"10b5-1", r"trading arrangement", r"Rule 144"])
