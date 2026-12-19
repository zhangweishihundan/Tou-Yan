import re
base = r"<repo>\01-进行中\投研\AI_Berkshire_谷歌跑通_20261218\raw"
t = re.sub(r"\s+", " ", open(base + r"\def14a_2026.txt", encoding="utf-8", errors="ignore").read())
for p in ["say-on-pay", "Say-on-Pay", "advisory vote", "Proposal 6", "Proposal 5", "one vote", "equal voice", "52% of", "verbal", "year-end 2025", "shareholder proposals"]:
    ms = [m.start() for m in re.finditer(re.escape(p), t, flags=re.I)][:2]
    print("="*8, p, len(ms))
    for s in ms:
        print(" ...", t[max(0,s-200):s+300].strip(), "...")
t2 = re.sub(r"\s+", " ", open(base + r"\10k_2025.txt", encoding="utf-8", errors="ignore").read())
for p in ["repurchased and subsequently retired", "remained available", "70.0 billion", "dividend", "employees as of", "purchase commitments", "Did not", "Ruth M. Porat", "Antitrust", "data center"]:
    ms = [m.start() for m in re.finditer(re.escape(p), t2, flags=re.I)][:1]
    print("--10K", p, len(ms))
    for s in ms:
        print(" ...", t2[max(0,s-220):s+320].strip(), "...")
