import re
base = r"<repo>\01-进行中\投研\AI_Berkshire_谷歌跑通_20261218\raw"
t = open(base + r"\def14a_2026.txt", encoding="utf-8", errors="ignore").read()
t = re.sub(r"\s+", " ", t)
pats = ["pay ratio", "10,906,079", "52% of", "control 52", "Say on Pay", "clawback", "Risk and Compliance Committee", "Risk & Compliance Committee", "Hennessy has served", "Ruth M. Porat", "Anat Ashkenazi", "compensation actually paid", "beneficial ownership of", "stock ownership guidelines", "succession"]
for p in pats:
    ms = [m.start() for m in re.finditer(re.escape(p), t, flags=re.I)][:2]
    print("="*10, p, len(ms))
    for s in ms:
        print(" ...", t[max(0,s-260):s+360].strip(), "...")
