# -*- coding: utf-8 -*-
"""t4 第七步：三情景锚点 + 十年路径 + 反向DCF（Decimal 精确）。
对外数字以 financial_rigor.py three-scenario / terminal_value.py pe,irr,flip 的 stdout 为准。"""
from decimal import Decimal as D, getcontext
getcontext().prec = 30

price = D("279.92"); sh = D("12294"); mcap = price * sh
rev0 = D("471098")
ni_norm = D("235310") - D("129584") * D("0.78")
eps0 = ni_norm / sh
tax = D("0.818")

print("mcap", f"{mcap:.2f}", "NI_norm", f"{ni_norm:.2f}", "EPS0", f"{eps0:.4f}",
      "PE", f"{price/eps0:.4f}", "norm margin", f"{ni_norm/rev0*100:.2f}%")

def r2(x, n=4):
    return f"{x:.{n}f}"

print("\n== 3y: (name, rev CAGR, op margin, exit PE) ==")
sc = [("乐观", D("0.12"), D("0.335"), D("25.0")),
      ("中性", D("0.11"), D("0.305"), D("23.8")),
      ("悲观", D("0.06"), D("0.240"), D("19.0"))]
for n, g, m, pe in sc:
    rev3 = rev0 * (1 + g) ** 3
    ebit3 = rev3 * m
    ni3 = ebit3 * tax
    eps3 = ni3 / sh
    eg = (eps3 / eps0) ** (D(1) / 3) - 1
    tgt = eps3 * pe
    up = tgt / price - 1
    ann = (tgt / price) ** (D(1) / 3) - 1
    print(n, "revCAGR", r2(g * 100, 2), "rev3", r2(rev3, 1), "EBIT3", r2(ebit3, 1),
          "NI3", r2(ni3, 1), "EPS3", r2(eps3, 4), "EPS_CAGR", r2(eg * 100, 2) + "%",
          "exitPE", pe, "target", r2(tgt, 2), "upside", r2(up * 100, 2) + "%",
          "ann", r2(ann * 100, 2) + "%")
    print("    TAM3=2723.2 -> share", r2(rev3 / D("2723.2") * 100, 1) + "%",
          "| 80% x 30%-share cap (817B):", r2(rev3 / D("816.96") * 100, 1) + "%",
          "| rev3 vs t3 920B:", r2(rev3 / D("920113") * 100, 1) + "%")

print("\n== 10y paths: (name, rev g3, rev g7, op margin, g_terminal) ==")
paths = [("悲观", D("0.06"), D("0.03"), D("0.240"), D("0.02")),
         ("中性", D("0.11"), D("0.055"), D("0.305"), D("0.03")),
         ("乐观", D("0.12"), D("0.07"), D("0.335"), D("0.04"))]
roic = D("0.20"); r = D("0.10")
for n, g3, g7, m, gt in paths:
    rev10 = rev0 * (1 + g3) ** 3 * (1 + g7) ** 7
    ni10 = rev10 * m * tax
    eps10 = ni10 / sh
    pe_t = (1 - gt / roic) / (r - gt)
    ev = ni10 * pe_t
    irr = (ev / mcap) ** (D(1) / 10) - 1
    print(n, "rev10", r2(rev10 / 1000, 1) + "B", "NI10", r2(ni10, 1), "EPS10", r2(eps10, 3),
          "EPS10/EPS0", r2(eps10 / eps0, 2) + "x", "gT", r2(gt * 100, 2) + "%",
          "terminalPE", r2(pe_t, 4), "exitEV", r2(ev, 0),
          "IRR10", r2(irr * 100, 2) + "%", "IRR+div0.31%", r2((irr + D("0.003144")) * 100, 2) + "%")

print("\n== reverse DCF (r=10%, 10y, no div) ==")
for pe in ["26.5", "25.0", "23.8", "19.0", "14.0", "13.3333"]:
    pe = D(pe)
    need_val = mcap * D("1.10") ** 10
    ni_need = need_val / pe
    eps_need = ni_need / sh
    cagr = (eps_need / eps0) ** (D(1) / 10) - 1
    print("exitPE", pe, "required NI10", r2(ni_need, 0), "required EPS10", r2(eps_need, 2),
          "implied 10y EPS CAGR", r2(cagr * 100, 2) + "%")

print("\n== breakeven exit PE for 10% return (no div) ==")
for n, g3, g7, m, gt in paths:
    rev10 = rev0 * (1 + g3) ** 3 * (1 + g7) ** 7
    ni10 = rev10 * m * tax
    need_pe = mcap * D("1.10") ** 10 / ni10
    print(n, "NI10", r2(ni10, 1), "breakeven exit PE", r2(need_pe, 2))
