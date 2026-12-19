import subprocess, os, json
tool = r"<tools>\skills\berkshire-investment-research\tools\financial_rigor.py"
log = r"<repo>\01-进行中\投研\AI_Berkshire_谷歌跑通_20261218\raw\financial_rigor_log.txt"
out = []
cmds = [
 ["verify-market-cap","--price","279.92","--shares","12294000000","--reported","3441336480000","--currency","USD"],
 ["verify-market-cap","--price","275.29","--shares","12294000000","--reported","3384164676000","--currency","USD"],
 ["verify-valuation","--price","279.92","--eps","19.12","--bvps","53.65","--fcf-per-share","1.61","--dividend","0.88","--currency","USD"],
 ["cross-validate","--field","FY2025 revenue","--values",json.dumps({"SEC 10-K":402836,"stockanalysis":402836}),"--unit","USD million"],
 ["cross-validate","--field","TTM revenue Q3 2026","--values",json.dumps({"stockanalysis":471098,"SEC derived 402836-289007+357269":471098}),"--unit","USD million"],
 ["cross-validate","--field","Q3 2026 revenue","--values",json.dumps({"SEC 8-K":127577,"stockanalysis":127577}),"--unit","USD million"],
 ["cross-validate","--field","FY2025 net income","--values",json.dumps({"SEC 10-K":132170,"stockanalysis":132170}),"--unit","USD million"],
 ["cross-validate","--field","FY2025 gross profit","--values",json.dumps({"SEC 10-K 402836-162535":240301,"stockanalysis":240301}),"--unit","USD million"],
 ["cross-validate","--field","FY2025 operating income","--values",json.dumps({"SEC 10-K":129039,"stockanalysis":129039}),"--unit","USD million"],
 ["cross-validate","--field","FY2025 FCF","--values",json.dumps({"SEC 10-K 164713-91447":73266,"stockanalysis":73266}),"--unit","USD million"],
 ["cross-validate","--field","Q3 2026 cash plus ST investments","--values",json.dumps({"SEC 8-K":265098,"stockanalysis":265098}),"--unit","USD million"],
 ["cross-validate","--field","Q3 2026 total debt SEC-basis","--values",json.dumps({"SEC 10-Q 125102+1016+3705":129823,"stockanalysis":150331}),"--unit","USD million"],
 ["cross-validate","--field","FY2025 ROE","--values",json.dumps({"SEC computed 132170/415265":0.3183,"stockanalysis":0.3183}),"--unit","ratio"],
 ["cross-validate","--field","shares outstanding Q3 2026","--values",json.dumps({"SEC 10-Q":12294,"stockanalysis":12294}),"--unit","million shares"],
 ["cross-validate","--field","FY2025 capex","--values",json.dumps({"SEC 10-K":91447,"stockanalysis":91447}),"--unit","USD million"],
 ["cross-validate","--field","FY2025 OCF","--values",json.dumps({"SEC 10-K":164713,"stockanalysis":164713}),"--unit","USD million"],
]
for c in cmds:
    r = subprocess.run(["python","-X","utf8",tool]+c, capture_output=True, text=True, encoding="utf-8")
    out.append("### CMD: python -X utf8 financial_rigor.py " + " ".join(c))
    out.append(r.stdout.strip() or r.stderr.strip())
    out.append("exit=%d" % r.returncode)
    out.append("")
open(log,"w",encoding="utf-8").write("\n".join(out))
print("\n".join(out))
