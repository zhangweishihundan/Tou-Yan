# -*- coding: utf-8 -*-
"""t4 第七步最终口径（Decimal）。单位：USD million / 百万股。"""
from decimal import Decimal as D, getcontext
getcontext().prec = 30

price = D("279.92"); sh = D("12294"); mcap = price * sh
rev0 = D("471098"); ni_norm = D("134234.48"); eps0 = ni_norm / sh
tax = D("0.818")
tam3 = D("2723200")          # $ million: 广告 1,410.7B + 云 1,312.5B
def f(x, n=2): return f"{x:.{n}f}"

print("mcap", f(mcap), "eps0", f(eps0, 4), "PE", f(price / eps0, 4),
      "required_value_10y(@10%)", f(mcap * D("1.10") ** 10, 0))

print("\n== TAM ceiling (tam3 = 2,723.2B) ==")
for share in ("0.20", "0.25", "0.30"):
    cap = tam3 * D(share); cap80 = cap * D("0.8")
    maxg = (cap80 / rev0) ** (D(1) / 3) - 1
    print("share_cap", share, "cap", f(cap / 1000, 1) + "B", "80%cap", f(cap80 / 1000, 1) + "B",
          "max 3y rev CAGR", f(maxg * 100) + "%")
print("80% x 920B(3y rev@25%) =", f(D("920113") * D("0.8"), 0))

print("\n== 3y scenarios ==")
sc = [("乐观", D("0.10"), D("0.335"), D("24.0")),
      ("中性", D("0.09"), D("0.305"), D("23.8")),
      ("悲观", D("0.06"), D("0.240"), D("19.0"))]
targets = {}
for n, g, m, pe in sc:
    rev3 = rev0 * (1 + g) ** 3
    ebit3 = rev3 * m; ni3 = ebit3 * tax; eps3 = ni3 / sh
    eg = (eps3 / eps0) ** (D(1) / 3) - 1
    tgt = eps3 * pe; up = tgt / price - 1; ann = (tgt / price) ** (D(1) / 3) - 1
    targets[n] = tgt
    print(n, "revCAGR", f(g * 100) + "%", "rev3", f(rev3 / 1000, 1) + "B", "opM", f(m * 100, 1) + "%",
          "EBIT3", f(ebit3), "NI3", f(ni3), "EPS3", f(eps3, 4),
          "EPS CAGR", f(eg * 100) + "%", "exitPE", pe, "target", f(tgt),
          "upside", f(up * 100) + "%", "ann", f(ann * 100) + "%",
          "| rev3/TAM3", f(rev3 / tam3 * 100, 1) + "%", "of 30%cap80", f(rev3 / (tam3 * D('0.30') * D('0.8')) * 100, 1) + "%",
          "of 25%cap80", f(rev3 / (tam3 * D('0.25') * D('0.8')) * 100, 1) + "%")
ev3 = D("0.25") * targets["乐观"] + D("0.50") * targets["中性"] + D("0.25") * targets["悲观"]
print("EV3 (25/50/25)", f(ev3), "vs price", f(price), "upside", f((ev3 / price - 1) * 100) + "%")

print("\n== 10y paths ==")
paths = [("悲观", D("0.06"), D("0.030"), D("0.240"), D("0.02")),
         ("中性", D("0.09"), D("0.055"), D("0.305"), D("0.03")),
         ("乐观", D("0.10"), D("0.065"), D("0.335"), D("0.04"))]
roic = D("0.20"); r = D("0.10")
for n, g3, g7, m, gt in paths:
    rev10 = rev0 * (1 + g3) ** 3 * (1 + g7) ** 7
    ni10 = rev10 * m * tax
    eps10 = ni10 / sh
    pe_t = (1 - gt / roic) / (r - gt)
    ev = ni10 * pe_t
    irr = (ev / mcap) ** (D(1) / 10) - 1
    be = mcap * D("1.10") ** 10 / ni10
    print(n, "rev10", f(rev10 / 1000, 1) + "B", "NI10", f(ni10), "EPS10", f(eps10, 3),
          "EPS10/EPS0", f(eps10 / eps0) + "x", "gT", f(gt * 100) + "%",
          "terminalPE", f(pe_t, 4), "exitEV", f(ev, 0), "IRR10", f(irr * 100) + "%",
          "IRR+div", f((irr + D("0.003144")) * 100) + "%",
          "EV/mcap", f(ev / mcap, 3) + "x", "breakeven exitPE", f(be))

print("\n== reverse DCF (r=10%, 10y, payout 0) ==")
val10 = mcap * D("1.10") ** 10
for pe in ["24.0", "23.8", "19.0", "16.0", "14.0", "13.3333", "12.1429", "11.25"]:
    pe = D(pe)
    ni_need = val10 / pe
    eps_need = ni_need / sh
    cagr = (eps_need / eps0) ** (D(1) / 10) - 1
    print("exitPE", pe, "required NI10", f(ni_need, 0), "required EPS10", f(eps_need, 2),
          "implied 10y EPS CAGR", f(cagr * 100) + "%")
print("reverse: EPS10 need at 12% CAGR:", f(eps0 * D("1.12") ** 10, 2))
