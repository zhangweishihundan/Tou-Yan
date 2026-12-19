import json
p = r"<repo>\01-进行中\投研\AI_Berkshire_谷歌跑通_20261218\raw\sec_companyfacts.json"
j = json.load(open(p, encoding="utf-8"))
g = j["facts"]["us-gaap"]
for k in ["FinanceLeaseLiability","OperatingLeaseLiability","LongTermDebtNoncurrent","LongTermDebtCurrent"]:
    rs=list(g[k]["units"].values())[0]
    for r in rs:
        if r.get("end")=="2025-12-31":
            print(k, r.get("val"), r.get("form"), r.get("filed"))
            break
# check FY2024 too
for k in ["FinanceLeaseLiability"]:
    rs=list(g[k]["units"].values())[0]
    print(k, sorted(set((r.get("end"),r.get("val")) for r in rs))[-6:])
