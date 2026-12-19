# -*- coding: utf-8 -*-
from decimal import Decimal as D, getcontext
getcontext().prec = 28

price = D("279.92")
shares_m = D("12294")          # million
mcap = price * shares_m         # million
ni0 = D("134234.48")            # normalized TTM NI
eps0 = ni0 / shares_m
print("mcap", f"{mcap:.2f}", "eps0", f"{eps0:.4f}", "normPE", f"{price/eps0:.2f}")

# ---- 3-year scenarios (absolute-fundamental anchors) ----
sc = [
    ("悲观", D("0.06"), D("0.26"), D("19.0")),
    ("中性", D("0.11"), D("0.31"), D("23.8")),
    ("乐观", D("0.13"), D("0.33"), D("26.5")),
]
print("== 3y ==")
for n, g, m, pe in sc:
    rev3 = D("471098") * (1 + g) ** 3
    ni3 = rev3 * m * D("0.818")
    eps3 = ni3 / shares_m
    cagr = (eps3 / eps0) ** (D(1) / 3) - 1
    tgt = eps3 * pe
    print(n, "rev3", f"{rev3:.0f}", "ni3", f"{ni3:.1f}", "eps3", f"{eps3:.3f}",
          "eps3y_cagr", f"{cagr*100:.2f}%", "PE", pe, "target", f"{tgt:.2f}",
          "up", f"{(tgt/price-1)*100:.1f}%")

# ---- TAM ceiling check ----
ad = D("972.5") * (D("1.132") ** 3)
cloud = D("672") * (D("1.25") ** 3)
tam = ad + cloud
print("TAM3 ad", f"{ad:.0f}", "cloud", f"{cloud:.0f}", "total", f"{tam:.0f}")
rev3_log = D("471098") * D("1.13") ** 3
print("rev3@13%", f"{rev3_log:.0f}", "share", f"{rev3_log/tam*100:.1f}%",
      "vs 80% cap", f"{tam*D('0.25')*D('0.8'):.0f}")
print("rev3@15%", f"{D('471098')*D('1.15')**3:.0f}", "rev3@18%", f"{D('471098')*D('1.18')**3:.0f}")

# ---- reverse DCF ----
for pe_exit in ("26.5", "12.14", "14.0"):
    e10 = price * (D("1.10") ** 10) / D(pe_exit)
    g = (e10 / eps0) ** (D(1) / 10) - 1
    print("reverseDCF exitPE", pe_exit, "eps10 needed", f"{e10:.2f}", "implied 10y EPS CAGR", f"{g*100:.2f}%")

# ---- 10y profit paths + IRR (g=悲2/基3/乐4, r=10, ROIC 20) ----
print("== 10y ==")
paths = [
    ("悲观", D("0.06"), D("0.03"), D("0.24"), D("2")),
    ("中性", D("0.11"), D("0.06"), D("0.30"), D("3")),
    ("乐观", D("0.13"), D("0.08"), D("0.34"), D("4")),
]
roic = D("0.20")
r = D("0.10")
for n, g3, g7, m, gt in paths:
    rev10 = D("471098") * (1 + g3) ** 3 * (1 + g7) ** 7
    ni10 = rev10 * m * D("0.818")
    pe_t = (1 - gt / roic) / (r - gt)
    val = ni10 * pe_t
    irr = (val / mcap) ** (D(1) / 10) - 1
    print(n, "rev10", f"{rev10:.0f}", "ni10", f"{ni10:.1f}", "terminalPE", f"{pe_t:.2f}",
          "exitVal", f"{val:.0f}", "IRR10", f"{irr*100:.2f}%",
          "IRR+div", f"{(irr+D('0.003144'))*100:.2f}%")

# ---- ROIC stock check ----
nopat = D("156976") * D("0.8194")
ic = D("677549") + D("150331") - D("265098")
print("stock ROIC TTM", f"{nopat/ic*100:.2f}%", "NOPAT", f"{nopat:.0f}", "IC", f"{ic:.0f}")
print("NOPAT/equity", f"{nopat/D('677549')*100:.2f}%")
