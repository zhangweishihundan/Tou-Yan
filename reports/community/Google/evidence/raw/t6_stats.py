import json
root = r"<repo>\01-进行中\投研\AI_Berkshire_谷歌跑通_20261218"
tpl = json.load(open(root + r"\raw\t6_audit_template.json", encoding="utf-8"))
hits = {x["id"]: x["hits"] for x in json.load(open(root + r"\raw\t6_hits.json", encoding="utf-8"))}
from collections import Counter
c = Counter()
for it in tpl["items"]:
    h = hits[it["id"]]
    c["+".join(h) if h else "NONE"] += 1
for k, v in c.most_common():
    print(v, k)
