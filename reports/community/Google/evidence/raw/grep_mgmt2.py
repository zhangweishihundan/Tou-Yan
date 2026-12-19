# -*- coding: utf-8 -*-
import re
base = r"<repo>\01-进行中\投研\AI_Berkshire_谷歌跑通_20261218\raw"
t = open(base + r"\def14a_2026.txt", encoding="utf-8", errors="ignore").read()
pats = [r"pay ratio", r"10,906,079", r"310,826", r"35 to 1", r"median", r"227,560", r"54\.3", r"52\.", r"voting power",
        r"Class B common", r"10 votes", r"per share", r"Tranche B", r"137,933", r"1,348,607", r"203\.65",
        r"92\.86", r"fully vested", r"triennial", r"At least", r"energy", r"data center", r"cap", r"CEO"]
seen = []
for p in pats:
    ms = list(re.finditer(p, t, flags=re.I))
    print("=" * 12, p, len(ms))
    c = 0
    for m in ms:
        s = m.start()
        if any(abs(s - x) < 400 for x in seen):
            continue
        seen.append(s)
        print("   ", " ".join(t[max(0, s - 220):s + 380].split())[:640])
        c += 1
        if c >= 2:
            break
