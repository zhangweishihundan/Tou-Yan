import re
base = r"<repo>\01-进行中\投研\AI_Berkshire_谷歌跑通_20261218\raw"
q = re.sub(r"\s+", " ", open(base + r"\10q_q3_2026.txt", encoding="utf-8", errors="ignore").read())
for p in ["no repurchases", "September 30, 2026, there were no", "69.5 billion", "share repurchase", "used for general corporate purposes", "10b5-1", "ATM", "Mandatory Convertible Preferred Stock"]:
    ms = [m.start() for m in re.finditer(re.escape(p), q, flags=re.I)][:2]
    print("="*8, p, len(ms))
    for s in ms:
        print(" ...", q[max(0,s-260):s+420].strip(), "...")
d = re.sub(r"\s+", " ", open(base + r"\def14a_2026.txt", encoding="utf-8", errors="ignore").read())
for p in ["December 2022", "March 2026", "130,000,000", "45,000,000", "Waymo Bet Performance", "Wing Bet Performance"]:
    ms = [m.start() for m in re.finditer(re.escape(p), d, flags=re.I)][:2]
    print("--DEF", p, len(ms))
    for s in ms:
        print(" ...", d[max(0,s-300):s+400].strip(), "...")
k = re.sub(r"\s+", " ", open(base + r"\10k_2025.txt", encoding="utf-8", errors="ignore").read())
for p in ["190,820", "total cash dividends were", "employees", "purchase commitments and other contractual obligations"]:
    ms = [m.start() for m in re.finditer(re.escape(p), k, flags=re.I)][:1]
    print("--10K", p, len(ms))
    for s in ms:
        print(" ...", k[max(0,s-300):s+380].strip(), "...")
