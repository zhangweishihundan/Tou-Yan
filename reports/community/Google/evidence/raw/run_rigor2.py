import subprocess, json
tool = r"<tools>\skills\berkshire-investment-research\tools\financial_rigor.py"
cmds = [
 ["cross-validate","--field","Q3 2026 total debt incl. leases","--values",json.dumps({"SEC 10-Q 125102+1016+3705+20508":150331,"stockanalysis":150331}),"--unit","USD million"],
 ["cross-validate","--field","FY2025 total debt incl. leases","--values",json.dumps({"SEC 10-K 46547+1996+2500+15954":66997,"stockanalysis":66996}),"--unit","USD million"],
 ["cross-validate","--field","Q3 2026 stockanalysis total debt","--values",json.dumps({"SEC-basis ex-leases":129823,"stockanalysis Total Debt line":150331}),"--unit","USD million"],
 ["calc","--expr","132170/415265*100"],
 ["calc","--expr","(677549+415265)/2"],
]
for c in cmds:
    r = subprocess.run(["python","-X","utf8",tool]+c, capture_output=True, text=True, encoding="utf-8")
    print("### CMD: python -X utf8 financial_rigor.py " + " ".join(c))
    print((r.stdout.strip() or r.stderr.strip())[:1200])
    print("exit=%d\n" % r.returncode)
