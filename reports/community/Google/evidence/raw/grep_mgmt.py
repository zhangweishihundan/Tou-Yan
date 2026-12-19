# -*- coding: utf-8 -*-
import re
base = r"<repo>\01-进行中\投研\AI_Berkshire_谷歌跑通_20261218\raw"
t = open(base + r"\def14a_2026.txt", encoding="utf-8", errors="ignore").read()
pats = [r"84,000,000", r"63,000,000", r"130,000,000", r"45,000,000", r"three-year", r"March 2026",
        r"succession", r"10b5-1", r"Rule 10b5-1", r"stock ownership guidelines", r"Stock Ownership Guidelines",
        r"hedging", r"margin", r"98%", r"compensation committee", r"Compensation Committee",
        r"eps", r"Did not receive", r"no new", r"Pichai", r"transition", r"Independence"]
seen = set()
for p in pats:
    ms = list(re.finditer(p, t, flags=re.I))[:2]
    print("=" * 12, p, len(list(re.finditer(p, t, flags=re.I))))
    for m in ms:
        s = m.start()
        if any(abs(s - x) < 300 for x in seen):
            continue
        seen.add(s)
        print("   ", " ".join(t[max(0, s - 260):s + 460].split())[:700])
