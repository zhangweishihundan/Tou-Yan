from decimal import Decimal as D, getcontext
getcontext().prec = 28
ni0 = D("134234.48")
for n, ni10 in [("悲", D("135473.4")), ("基", D("237736.5")), ("乐", D("324000.1"))]:
    c = (ni10/ni0)**(D(1)/10)-1
    print(n, "NI10/NI0", f"{ni10/ni0:.3f}", "EPS CAGR 10y", f"{c*100:.2f}%")
# TAM-80% rule for 3y revenue
tam = D("2723.2")
for share in ("0.20","0.25","0.30"):
    cap = tam*D(share)*D("0.8")
    g = (cap/D("471.098"))**(D(1)/3)-1
    print("sharecap", share, "80%cap(B)", f"{cap:.1f}", "max 3y rev CAGR", f"{g*100:.2f}%")
