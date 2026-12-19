import subprocess, json
tool = r"<tools>\skills\berkshire-investment-research\tools\financial_rigor.py"
exprs = ["(127577-51419)/127577*100","76158/127577*100","73853/119796*100","68625/109896*100","68062/113829*100","112390/350018*100","84293/307394*100","74842/282836*100","78714/257637*100","235310/546407*100","279.92/55.1122","235310/12294","(235310-298-86)/12294","19.747/179.551","156976/471098","132170/415265","132170/402836","190820","402836/190820","471098/12294","234926/12294"]
lines=[]
for e in exprs:
    r = subprocess.run(["python","-X","utf8",tool,"calc","--expr",e], capture_output=True, text=True, encoding="utf-8")
    try:
        j=json.loads(r.stdout); lines.append(f"{e} = {j['value']}")
    except Exception:
        lines.append(f"{e} = ERR {(r.stdout or r.stderr)[:200]}")
print("\n".join(lines))
