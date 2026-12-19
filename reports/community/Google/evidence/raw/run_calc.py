import subprocess, json
tool = r"<tools>\skills\berkshire-investment-research\tools\financial_rigor.py"
exprs = [
"26468-26170",
"19000*0.0625/4",
"(402836-162535)/402836*100",
"(235310-129584*0.78)/3441.33648*100",
"129584/235310*100",
"127282/201239*100",
"48030/402836*100",
"58705/402836*100",
"342721/402836*100",
"13910/58705*100",
"14621/167722*100",
"402836-289007+357269",
"156976/471098*100",
"19.747/179.551*100",
"677549/12294",
"279.92/55.11",
"391.43/279.92*100-100",
"(127577-76350)/127577*100",
]
lines=[]
for e in exprs:
    r = subprocess.run(["python","-X","utf8",tool,"calc","--expr",e], capture_output=True, text=True, encoding="utf-8")
    try:
        j=json.loads(r.stdout)
        lines.append(f"{e} = {j['value']}")
    except Exception:
        lines.append(f"{e} = ERR {(r.stdout or r.stderr)[:200]}")
out="\n".join(lines)
print(out)
open(r"<repo>\01-进行中\投研\AI_Berkshire_谷歌跑通_20261218\raw\calc_summary.txt","w",encoding="utf-8").write(out)
