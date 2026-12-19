import subprocess, json
tool = r"<tools>\skills\berkshire-investment-research\tools\financial_rigor.py"
cmds = [
 ["calc","--expr","127282 + (24080 - 21778)"],
 ["calc","--expr","235310 - 129584*0.78"],
 ["calc","--expr","(235310 - 129584*0.78)/12294"],
 ["calc","--expr","279.92/((235310 - 129584*0.78)/12294)"],
 ["calc","--expr","3441336480000/471098000000"],
 ["calc","--expr","(3441336480000+150331000000-265098000000)/471098000000"],
 ["calc","--expr","19.747/3441.33648*100"],
 ["calc","--expr","73.266/3441.33648*100"],
 ["calc","--expr","240301/402836*100"],
 ["calc","--expr","129039/402836*100"],
 ["calc","--expr","156976/471098*100"],
 ["calc","--expr","(127577-76350)/127577*100"],
 ["calc","--expr","(119796-73109)/119796*100"],
 ["calc","--expr","(109896-68468)/109896*100"],
 ["calc","--expr","(113829-67933)/113829*100"],
 ["calc","--expr","(127577/102346-1)*100"],
 ["calc","--expr","(30709/15157-1)*100"],
 ["calc","--expr","(119796/96428-1)*100"],
 ["calc","--expr","(109896/90234-1)*100"],
 ["cross-validate","--field","TTM equity securities gains (pre-tax)","--values",json.dumps({"SEC 10-Q 9M2026 127282 + FY2025 24080 - 9M2025 21778":129584,"stockanalysis-derived Q4g/9Mg":129584}),"--unit","USD million"],
 ["cross-validate","--field","9M 2026 OCF","--values",json.dumps({"SEC 10-Q":127149,"stockanalysis 45790+39069+42290":127149}),"--unit","USD million"],
 ["cross-validate","--field","9M 2026 capex","--values",json.dumps({"SEC 10-Q":1320,"stockanalysis 35674+44924+51355":131953}),"--unit","USD million"],
 ["cross-validate","--field","TTM FCF","--values",json.dumps({"SEC press 179551-159804":19747,"stockanalysis":19747}),"--unit","USD million"],
 ["cross-validate","--field","Q2 2026 net income","--values",json.dumps({"SEC 10-Q":112193,"stockanalysis":112107}),"--unit","USD million"],
 ["cross-validate","--field","Q3 2026 net income","--values",json.dumps({"SEC 8-K":26170,"stockanalysis":26468}),"--unit","USD million"],
]
for c in cmds:
    r = subprocess.run(["python","-X","utf8",tool]+c, capture_output=True, text=True, encoding="utf-8")
    print("### CMD: python -X utf8 financial_rigor.py " + " ".join(c))
    print((r.stdout.strip() or r.stderr.strip())[:900])
    print("exit=%d\n" % r.returncode)
