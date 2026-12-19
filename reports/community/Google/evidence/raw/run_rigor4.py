import subprocess, json
tool = r"<tools>\skills\berkshire-investment-research\tools\financial_rigor.py"
cmds = [
 ["cross-validate","--field","9M 2026 capex","--values",json.dumps({"SEC 10-Q 131953":131953,"stockanalysis 35674+44924+51355":131953}),"--unit","USD million"],
 ["cross-validate","--field","Q3 2026 net income attributable to common (SEC total 26468 - preferred 298)","--values",json.dumps({"SEC 10-Q total NI 26468 - 298 pref div":26170,"stockanalysis":26468}),"--unit","USD million"],
 ["cross-validate","--field","Q3 2026 preferred dividends (reconciled)","--values",json.dumps({"26468-26170":298,"6.25% x 19.0B liquidation /4 (=296.9)":296.9}),"--unit","USD million"],
 ["cross-validate","--field","Q2 2026 net income attributable to common","--values",json.dumps({"SEC 10-Q total NI 112193 - 86 pref div":112107,"stockanalysis":112107}),"--unit","USD million"],
 ["calc","--expr","26468-26170"],
 ["calc","--expr","19000*0.0625/4"],
 ["calc","--expr","(127577-76350)/127577*100"],
 ["calc","--expr","(402836-162535)/402836*100"],
 ["calc","--expr","(235310-129584*0.78)/3441.33648*100"],
 ["calc","--expr","129584/235310*100"],
 ["calc","--expr","127282/201239*100"],
 ["calc","--expr","(42301+15747)/137605*100"],
 ["calc","--expr","48030/402836*100"],
 ["calc","--expr","58705/402836*100"],
 ["calc","--expr","342721/402836*100"],
 ["calc","--expr","(58705)/(342721+58705)*100"],
 ["calc","--expr","13910/58705*100"],
 ["calc","--expr","14621/167722*100"],
]
for c in cmds:
    r = subprocess.run(["python","-X","utf8",tool]+c, capture_output=True, text=True, encoding="utf-8")
    print("### CMD: python -X utf8 financial_rigor.py " + " ".join(c))
    print((r.stdout.strip() or r.stderr.strip())[:900])
    print("exit=%d\n" % r.returncode)
