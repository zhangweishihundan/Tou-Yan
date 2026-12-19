# -*- coding: utf-8 -*-
import re
base = r"<repo>\01-进行中\投研\AI_Berkshire_谷歌跑通_20261218\raw"
def snips(fn, pats, w=300, n=2):
    t = " ".join(open(base + "\\" + fn, encoding="utf-8", errors="ignore").read().split())
    print("=" * 12, fn)
    for p in pats:
        ms = list(re.finditer(p, t, flags=re.I))[:n]
        if not ms: print(f"[{p}] NOMATCH"); continue
        for m in ms:
            s = m.start()
            print(f"[{p}] {t[max(0,s-w):s+w]}"[:700])
snips("10k_2025.txt", [r"Wiz, Inc", r"Intersect", r"all-cash", r"purchase price", r"goodwill", r"2026 capital expenditures|capital expenditures.{0,40}2026"])
snips("10q_q3_2026.txt", [r"Wiz", r"business combination", r"Intersect", r"Scale AI"])
snips("def14a_2026.txt", [r"ten nominees|nominees for election|our Board currently", r"independent directors", r"stock ownership", r"say-on-pay|say on pay", r"84,000,000", r"63,000,000", r"130,000,000", r"45,000,000", r"2022 award|long-term equity", r"154,486|trading arrangement|Rule 10b5-1"])
