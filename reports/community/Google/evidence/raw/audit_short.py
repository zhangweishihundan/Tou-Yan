import json,re
r=r"<repo>\01-进行中\投研\AI_Berkshire_谷歌跑通_20261218"
d=json.load(open(r+r"\raw\final_audit_template.json",encoding="utf-8"))
print(d["sampled"], d["pool_size"])
short=[]
for it in d["items"]:
    v=it["report_value"]
    if len(v.replace(",","").replace("-",""))<=4:
        short.append(it)
print("short items:",len(short))
for it in short:
    print(it["id"],"|",it["report_value"],it["unit"],"|L",it["line"],"|",it["context"][:80])
