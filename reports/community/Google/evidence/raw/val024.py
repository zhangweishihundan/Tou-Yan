# -*- coding: utf-8 -*-
import re, sys
base = r"<repo>\01-进行中\投研\AI_Berkshire_谷歌跑通_20261218\raw"
targets = {
    "10k_2025.txt": [r"Share Repurchase", r"repurchased", r"capital expenditures", r"employees"],
    "10q_q3_2026.txt": [r"share repurchase", r"repurchase program", r"ATM", r"capital expenditures", r"discrete tax", r"risk factor"],
    "def14a_2026.txt": [r"pay ratio", r"median", r"capital allocation", r"shareholder alignment", r"performance-based", r"Hennessy", r"lead independent"],
}
for f, pats in targets.items():
    t = open(base + "\\" + f, encoding="utf-8", errors="ignore").read()
    print("=" * 20, f, len(t))
    for p in pats:
        ms = [m.start() for m in re.finditer(p, t, flags=re.I)][:3]
        for s in ms:
            snippet = " ".join(t[max(0, s - 300):s + 500].split())
            print(f"[{p}] …{snippet}…")
        if not ms:
            print(f"[{p}] NOMATCH")
