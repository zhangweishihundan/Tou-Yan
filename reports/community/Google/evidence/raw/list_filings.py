import json
j = json.load(open(r"<repo>\01-进行中\投研\AI_Berkshire_谷歌跑通_20261218\raw\sec_submissions.json", encoding="utf-8"))
r = j["filings"]["recent"]
for i in range(len(r["form"])):
    if r["form"][i] in ("DEF 14A","10-K","10-Q","8-K") and r["filingDate"][i] >= "2026-01-01":
        print(r["form"][i], r["filingDate"][i], r["accessionNumber"][i], r["primaryDocument"][i], r.get("reportDate",[""])[i])
