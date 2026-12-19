import json, urllib.request, os
d = r"<repo>\01-进行中\投研\AI_Berkshire_谷歌跑通_20261218\raw"
url = "https://data.sec.gov/submissions/CIK0001652044.json"
req = urllib.request.Request(url, headers={"User-Agent":"Mozilla/5.0 research data-scout@example.org"})
data = urllib.request.urlopen(req, timeout=60).read()
open(os.path.join(d,"sec_submissions.json"),"wb").write(data)
j = json.loads(data)
r = j["filings"]["recent"]
for i in range(min(40,len(r["form"]))):
    print(r["form"][i], r["filingDate"][i], r["accessionNumber"][i], r["primaryDocument"][i], r.get("reportDate",[""])[i])
