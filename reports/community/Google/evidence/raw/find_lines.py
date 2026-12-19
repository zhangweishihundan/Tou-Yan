# -*- coding: utf-8 -*-
import re
base = r"<repo>\01-进行中\投研\AI_Berkshire_谷歌跑通_20261218\raw"
files = ["10k_2025.txt", "10q_q3_2026.txt", "def14a_2026.txt"]
pats = {
 "10k_2025.txt": [r"240 million", r"Wiz", r"Intersect", r"195 billion", r"190,820", r"employees", r"repurchase program", r"Preferred Stock", r"at-the-market"],
 "10q_q3_2026.txt": [r"no repurchases", r"69\.5 billion", r"at-the-market", r"19 million shares", r"385,000,000", r"Preferred Stock", r"125,102", r"45\.0 billion", r"35\.8 billion", r"Scale AI"],
 "def14a_2026.txt": [r"52% of our company", r"Ruth M\. Porat", r"Anat Ashkenazi", r"say-on-pay", r"Say on Pay", r"no more frequently than", r"stock ownership guidelines", r"35 to 1", r"310,826", r"210 million", r"84,000,000", r"63,000,000", r"130,000,000", r"45,000,000", r"clawback", r"October 2025", r"lead independent", r"154,486"],
}
for f in files:
    t = open(base + "\\" + f, encoding="utf-8", errors="ignore").read()
    lines = t.split("\n")
    # build index: for each regex, report first 2 matches as line numbers + small snippet
    print("=" * 10, f, "lines:", len(lines))
    for p in pats[f]:
        hits = []
        for i, ln in enumerate(lines):
            if re.search(p, ln, flags=re.I):
                hits.append(i + 1)
                if len(hits) >= 3: break
        print(f"[{p}] lines={hits}")
