# -*- coding: utf-8 -*-
from decimal import Decimal as D, getcontext
getcontext().prec = 28

price = D("279.92")
shares_m = D("12294")
mcap = price * shares_m
ni0 = D("134234.48")
eps0 = ni0 / shares_m

# ---- TAM ceiling ----
ad = D("972.5") * (D("1.132") ** 3)
cloud = D("672") * (D("1.25") ** 3)
tam = ad + cloud
print("TAM3 ad", f"{ad:.1f}", "cloud", f"{cloud:.1f}", "total", f"{tam:.1f}", "B")
for gr in ("0.09", "0.11", "0.13", "0.15", "0.18"):
    rev3 = D("471098") * (1 + D(gr)) ** 3
    print("rev3@" + gr, f"{rev3/1000:.1f}B", "share of TAM", f"{rev3/1000/tam*100:.1f}%",
          "vs 80% of 25%-share cap", f"{(rev3/1000)/(tam*D('0.25'))*100:.0f}%")

# ---- 10y with correct fraction g ----
print("== 10y terminal PE + IRR ==")
roic = D("0.20")
r = D("0.10")
paths = [
    ("悲观", "0.06", "0.03", "0.24", "0.02"),
    ("中性", "0.11", "0.06", "0.30", "0.03"),
    ("乐观", "0.13", "0.08", "0.34", "0.04"),
]
for n, g3, g7, m, gt in paths:
    g3 = D(g3); g7 = D(g7); m = D(m); gt = D(gt)
    rev10 = D("471098") * (1 + g3) ** 3 * (1 + g7) ** 7
    ni10 = rev10 * m * D("0.818")
    pe_t = (1 - gt / roic) / (r - gt)
    val = ni10 * pe_t
    irr = (val / mcap) ** (D(1) / 10) - 1
    # dividend-adjusted conservatively: +0.31% yield
    print(n, "rev10", f"{rev10/1000:.1f}B", "ni10", f"{ni10/1000:.1f}B",
          "terminalPE", f"{pe_t:.2f}", "exitEV", f"{val/1000:.0f}B",
          "IRR10", f"{irr*100:.2f}%", "IRR+div", f"{(irr+D('0.003144'))*100:.2f}%",
          "implied g in exitPE", gt)

# ---- reverse DCF / implied ----
print("== reverse ==")
for pe_exit in ("26.5", "20", "16", "14", "12.14"):
    e10 = price * (D("1.10") ** 10) / D(pe_exit)
    g = (e10 / eps0) ** (D(1) / 10) - 1
    print("exitPE", pe_exit, "eps10 needed", f"{e10:.2f}", "implied 10y EPS CAGR", f"{g*100:.2f}%")
# implied exit PE today for 10% return under 中性 path (g7=6%, m=30%, gt=2%? keep)
for gt in ("0.02", "0.03", "0.04"):
    gt = D(gt)
    print("PE g=", gt, f"{(1-gt/D('0.20'))/(D('0.10')-gt):.2f}")
