# -*- coding: utf-8 -*-
import re
base = r"<repo>\01-进行中\投研\AI_Berkshire_谷歌跑通_20261218\raw"
def snip(fn, pats, w=260):
    t = open(base + "\\" + fn, encoding="utf-8", errors="ignore").read()
    t = " ".join(t.split())
    print("=" * 12, fn)
    for p in pats:
        m = re.search(p, t, flags=re.I)
        if not m:
            print(f"[{p}] NOMATCH"); continue
        s = m.start()
        print(f"[{p}] {t[max(0,s-w):s+w]}"[:640])
snip("def14a_2026.txt", [r"52% of our company", r"10 directors", r"seven of our", r"independent", r"Hennessy", r"35 to 1", r"310,826", r"210,000,000|210 million", r"clawback", r"no more frequently than", r"154,486", r"share ownership guidelines", r"succession"])
snip("10k_2025.txt", [r"240 million", r"Wiz", r"Intersect", r"190,820", r"repurchase", r"employees as of"])
snip("10q_q3_2026.txt", [r"no repurchases", r"69\.5 billion", r"19 million", r"at-the-market", r"45\.0 billion", r"35\.8 billion", r"share repurchase"])
