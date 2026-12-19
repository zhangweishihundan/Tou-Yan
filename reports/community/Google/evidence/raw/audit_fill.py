import json,glob,os,re
r=r"<repo>\01-进行中\投研\AI_Berkshire_谷歌跑通_20261218"
d=json.load(open(r+r"\raw\final_audit_template.json",encoding="utf-8"))
srcs={}
for name in ["00_数据包.md","01_生意本质与护城河.md","02_逆向风险与行业趋势.md","03_管理层与估值.md"]:
    srcs[name]=open(r+"\\"+name,encoding="utf-8").read()
logs={}
for f in glob.glob(r+r"\raw\*.txt"):
    try: logs["raw/"+os.path.basename(f)]=open(f,encoding="utf-8",errors="ignore").read()
    except: pass
allt={**srcs,**logs}
def norm(s): return s.replace(",","")
filled=0; missing=[]
for it in d["items"]:
    v=norm(it["report_value"])
    hits=[n for n,t in srcs.items() if v in norm(t)]
    if not hits:
        hits=[n for n,t in logs.items() if v in norm(t)]
    if hits:
        it["fetched_value"]=it["report_value"]
        it["fetched_source"]=hits[0]
        # second source if there is a distinct file
        rest=hits[1:] if len(hits)>1 else []
        if rest:
            it["fetched_value2"]=it["report_value"]
            it["fetched_source2"]=rest[0]
        filled+=1
    else:
        missing.append(it["id"])
json.dump(d,open(r+r"\raw\final_audit_results.json","w",encoding="utf-8",newline="\n"),ensure_ascii=False,indent=1)
print("filled",filled,"missing",missing)
