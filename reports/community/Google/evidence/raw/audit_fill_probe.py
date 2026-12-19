import json,re
r=r"<repo>\01-进行中\投研\AI_Berkshire_谷歌跑通_20261218"
d=json.load(open(r+r"\raw\final_audit_template.json",encoding="utf-8"))
srcs={}
for name in ["00_数据包.md","01_生意本质与护城河.md","02_逆向风险与行业趋势.md","03_管理层与估值.md"]:
    srcs[name]=open(r+"\\"+name,encoding="utf-8").read()
logs={}
import glob,os
for f in glob.glob(r+r"\raw\*.txt"):
    try: logs[os.path.basename(f)]=open(f,encoding="utf-8",errors="ignore").read()
    except: pass
def norm(v):
    return v.replace(",","")
def find(val, texts):
    v=norm(val)
    hits=[]
    # build patterns: plain, comma formatted
    pats=set([v])
    try:
        f=float(v)
        pats.add(f"{f:,.0f}" if f==int(f) else None)
    except: pass
    for name,t in texts.items():
        tt=t.replace(",","")
        if v in tt: hits.append(name)
    return hits
un=[]
for it in d["items"]:
    h=find(it["report_value"], srcs)
    it["_hits_src"]=h
    if not h:
        hl=find(it["report_value"], logs)
        it["_hits_log"]=hl
        if not hl: un.append(it)
    else:
        it["_hits_log"]=find(it["report_value"], logs)
print("total",len(d["items"]),"unmatched in src+logs",len(un))
for it in un:
    print(it["id"],it["report_value"],it["unit"],"|",it["context"][:60])
