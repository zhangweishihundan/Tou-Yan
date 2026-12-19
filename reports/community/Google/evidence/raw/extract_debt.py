import json
p = r"<repo>\01-进行中\投研\AI_Berkshire_谷歌跑通_20261218\raw\sec_companyfacts.json"
j = json.load(open(p, encoding="utf-8"))
g = j["facts"]["us-gaap"]
for k in g:
    kl = k.lower()
    if ("debt" in kl and "current" in kl) or ("debt" in kl and "noncurrent" in kl) or "commercialpaper" in kl or "shorttermborrow" in kl or "financelease" in kl:
        rs = list(g[k]["units"].values())[0]
        last = sorted(rs, key=lambda r:(r.get("end",""),r.get("filed","")))[-2:]
        print(k, [(r.get("val"), r.get("end"), r.get("form")) for r in last])
