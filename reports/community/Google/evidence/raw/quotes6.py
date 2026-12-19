# -*- coding: utf-8 -*-
import re
base = r"<repo>\01-进行中\投研\AI_Berkshire_谷歌跑通_20261218\raw"
t = " ".join(open(base + r"\def14a_2026.txt", encoding="utf-8", errors="ignore").read().split())
for p in [r"Sundar Pichai has served|Sundar Pichai.*?since", r"Pichai.*?joined Google", r"Pichai.*?2015|Pichai.*?2019", r"2025.*?Total|Total.*?10,906,079", r"beneficial ownership.*?Page|Page.*?389,051", r"Larry Page.*?46\.5|46\.5%", r"Sergey Brin.*?42\.9|42\.9%", r"shares of Class B", r"Ruth Porat|Ruth M\. Porat.*?age|Age.*?68", r"Anat Ashkenazi.*?53"]:
    ms = list(re.finditer(p, t, flags=re.I))[:2]
    for m in ms:
        s = m.start(); print(f"[{p[:28]}] {t[max(0,s-200):s+420]}"[:650])
    if not ms: print("NOMATCH", p[:28])
    print("---")
