import re
base = r"<repo>\01-进行中\投研\AI_Berkshire_谷歌跑通_20261218\raw"
t = re.sub(r"\s+", " ", open(base + r"\def14a_2026.txt", encoding="utf-8", errors="ignore").read())
for p in ["$84,000,000", "63,000,000", "Waymo", "TSR", "voting power", "Page", "Brin", "independent directors", "Hennessy has been", "Chair of the Board", "Board Leadership Structure"]:
    ms = [m.start() for m in re.finditer(re.escape(p), t, flags=re.I)][:2]
    print("="*8, p, len(ms))
    for s in ms:
        print(" ...", t[max(0,s-220):s+340].strip(), "...")
