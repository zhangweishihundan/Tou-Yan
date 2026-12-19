# -*- coding: utf-8 -*-
import re
base = r"<repo>\01-进行中\投研\AI_Berkshire_谷歌跑通_20261218\raw"
t = open(base + r"\def14a_2026.txt", encoding="utf-8", errors="ignore").read()
pats = [r"Say on Pay", r"say-on-pay", r"Ruth M\. Porat", r"Ashkenazi", r"beneficial ownership of",
        r"55th percentile", r"Voting Control", r"Stock Ownership Guidelines", r"clawback", r"Risk & Compliance Committee",
        r"succession", r"Performance Stock Units granted in 2026", r"portion of the PSU", r"TSR"]
for p in pats:
    ms = [m.start() for m in re.finditer(p, t, flags=re.I)][:2]
    for s in ms:
        print(f"[{p}] …{' '.join(t[max(0,s-250):s+420].split())}…")
    if not ms:
        print(f"[{p}] NOMATCH")

t2 = open(base + r"\10k_2025.txt", encoding="utf-8", errors="ignore").read()
for p in [r"Ruth M\. Porat", r"Anat Ashkenazi", r"employees as of December 31, 2025", r"we had [\d,]+ employees", r"data center", r"long-lived assets", r"purchase commitments", r"Other Bets"]:
    ms = [m.start() for m in re.finditer(p, t2, flags=re.I)][:1]
    for s in ms:
        print(f"[10K {p}] …{' '.join(t2[max(0,s-250):s+420].split())}…")
    if not ms:
        print(f"[10K {p}] NOMATCH")
