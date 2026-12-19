import json, urllib.request, os
d = r"<repo>\01-进行中\投研\AI_Berkshire_谷歌跑通_20261218\raw"
os.makedirs(d, exist_ok=True)
url = "https://data.sec.gov/api/xbrl/companyfacts/CIK0001652044.json"
req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 data-scout research research@example.org", "Accept-Encoding": "identity"})
data = urllib.request.urlopen(req, timeout=60).read()
open(os.path.join(d,"sec_companyfacts.json"),"wb").write(data)
j = json.loads(data)
print("facts:", len(j["facts"]["us-gaap"]))
