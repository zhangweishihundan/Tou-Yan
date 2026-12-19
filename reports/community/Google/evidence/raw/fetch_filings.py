import urllib.request, os
d = r"<repo>\01-进行中\投研\AI_Berkshire_谷歌跑通_20261218\raw"
docs = {
 "def14a_2026.htm": "https://www.sec.gov/Archives/edgar/data/1652044/000130817926000342/goog-20260424.htm",
 "10q_q3_2026.htm": "https://www.sec.gov/Archives/edgar/data/1652044/000165204426000084/goog-20260930.htm",
 "10k_2025.htm": "https://www.sec.gov/Archives/edgar/data/1652044/000165204426000018/goog-20251231.htm",
}
for n,u in docs.items():
    try:
        req = urllib.request.Request(u, headers={"User-Agent":"Mozilla/5.0 research data-scout@example.org","Accept-Encoding":"identity"})
        data = urllib.request.urlopen(req, timeout=90).read()
        open(os.path.join(d,n),"wb").write(data)
        print(n, len(data))
    except Exception as e:
        print("ERR", n, e)
