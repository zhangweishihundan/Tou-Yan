# -*- coding: utf-8 -*-
from decimal import Decimal as D, getcontext
getcontext().prec = 28
rev0 = D("471098")
shares = D("12294")
eps_norm = D("10.9187")
# 3-year scenarios: (name, rev cagr, op margin, exit PE)
scen = [
    ("悲观", D("0.06"), D("0.26"), D("19")),
    ("中性", D("0.13"), D("0.315"), D("26.5")),
    ("乐观", D("0.18"), D("0.34"), D("32")),
]
for name, g, m, pe in scen:
    rev3 = rev0 * (1 + g) ** 3
    ni3 = rev3 * m * D("0.82")
    eps3 = ni3 / shares
    implied = (eps3 / eps_norm) ** (D(1) / 3) - 1
    print(name, "rev3", f"{rev3:.0f}", "ni3", f"{ni3:.0f}", "eps3", f"{eps3:.3f}",
          "eps_cagr%", f"{implied*100:.2f}", "pe", pe, "target", f"{eps3*pe:.2f}",
          "up%", f"{(eps3*pe/D('279.92')-1)*100:.1f}")
print("---- 10y")
for name, gr, m in [("悲", D("0.04"), D("0.22")), ("基", D("0.09"), D("0.30")), ("乐", D("0.13"), D("0.34"))]:
    rev10 = rev0 * (1 + gr) ** 10
    ni10 = rev10 * m * D("0.82")
    print(name, "rev10", f"{rev10:.0f}", "ni10", f"{ni10:.0f}")
