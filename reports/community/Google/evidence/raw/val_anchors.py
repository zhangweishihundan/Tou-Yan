# -*- coding: utf-8 -*-
"""第七步估值锚点派生（Decimal 精确）：3 年绝对基本面数量 → 隐含 EPS CAGR；10 年终值路径；反向 DCF。
最终对外数字以 financial_rigor.py / terminal_value.py 的 stdout 为准。"""
from decimal import Decimal as D, getcontext
getcontext().prec = 28

PRICE = D("279.92"); SH = D("12294"); MCAP = PRICE * SH
NI_TTM = D("235310"); EQ_GAIN = D("129584")
NI_NORM = NI_TTM - EQ_GAIN * D("0.78")
EPS_NORM = NI_NORM / SH
REV0 = D("471098"); TAX = D("0.8182")
print("mcap", f"{MCAP:.2f}", "normNI", f"{NI_NORM:.2f}", "EPS_NORM", f"{EPS_NORM:.4f}",
      "normPE", f"{PRICE/EPS_NORM:.4f}", "normNetMargin", f"{NI_NORM/REV0*100:.2f}%")
print("TTM opMargin", f"{D('156976')/REV0*100:.2f}%", "opMargin*0.8182", f"{(D('156976')/REV0*TAX)*100:.2f}%")
print("other-income net margin implied", f"{(NI_NORM/REV0 - D('156976')/REV0*TAX)*100:.2f}pp")

# 3-year scenarios: (name, rev CAGR, op margin, exit PE)
sc = [("乐观", D("0.13"), D("0.340"), D("26.5")),
      ("中性", D("0.11"), D("0.305"), D("23.8")),
      ("悲观", D("0.06"), D("0.240"), D("19.0"))]
OTHER = NI_NORM / REV0 - (D("156976") / REV0) * TAX
print("\n== 3y absolute anchors ==")
for n, g, m, pe in sc:
    rev3 = REV0 * (1 + g) ** 3
    netm = m * TAX + OTHER
    ni3 = rev3 * netm
    eps3 = ni3 / SH
    eg = (eps3 / EPS_NORM) ** (D(1) / 3) - 1
    tgt = eps3 * pe
    print(n, "revCAGR", f"{g*100:.2f}%", "rev3", f"{rev3:.1f}", "opM", f"{m*100:.1f}%",
          "netM", f"{netm*100:.2f}%", "NI3", f"{ni3:.1f}", "EPS3", f"{eps3:.4f}",
          "epsCAGR", f"{eg*100:.2f}%", "exitPE", f"{pe}", "target", f"{tgt:.2f}",
          "up", f"{(tgt/PRICE-1)*100:.2f}%")
    print("   TAM: rev3/920113 =", f"{rev3/D('920113')*100:.1f}%", " TAM(1312+ ads?) not modeled")

# 10-year terminal paths: (name, g3, g7, op margin, g_terminal)
print("\n== 10y ==")
paths = [("悲观", D("0.06"), D("0.03"), D("0.240"), D("0.02")),
         ("中性", D("0.11"), D("0.06"), D("0.305"), D("0.03")),
         ("乐观", D("0.13"), D("0.08"), D("0.340"), D("0.04"))]
for n, g3, g7, m, gt in paths:
    rev10 = REV0 * (1 + g3) ** 3 * (1 + g7) ** 7
    netm = m * TAX + OTHER
    ni10 = rev10 * netm
    eps10 = ni10 / SH
    print(n, "g3", g3, "g7", g7, "rev10", f"{rev10:.1f}", "netM", f"{netm*100:.2f}%",
          "NI10", f"{ni10:.1f}", "EPS10", f"{eps10:.3f}", "gT", gt,
          "EPS10/EPS0", f"{eps10/EPS_NORM:.2f}x")

# reverse DCF: what 10y EPS CAGR needed for 10% return at various exit PE
print("\n== reverse DCF (r=10%, 10y) ==")
for pe in ["26.5", "23.8", "19.0", "12.1429", "11.25", "13.3333"]:
    pe = D(pe)
    v_need = MCAP * D("1.10") ** 10
    ni_need = v_need / pe
    eps_need = ni_need / SH
    cagr = (eps_need / EPS_NORM) ** (D(1) / 10) - 1
    print("exitPE", pe, "required NI10", f"{ni_need:.0f}", "required EPS10", f"{eps_need:.2f}",
          "implied 10y EPS CAGR", f"{cagr*100:.2f}%", "rev CAGR @28.49% margin", f"{((ni_need/D('0.2849')/REV0)**(D(1)/10)-1)*100:.2f}%")
# also: what PE at year 10 gives 10% return under our three paths (breakeven exit PE)
print("\n== breakeven exit PE for 10% return (no dividend) ==")
for n, g3, g7, m, gt in paths:
    rev10 = REV0 * (1 + g3) ** 3 * (1 + g7) ** 7
    ni10 = rev10 * (m * TAX + OTHER)
    need_pe = MCAP * D("1.10") ** 10 / ni10
    print(n, "NI10", f"{ni10:.1f}", "breakeven exit PE", f"{need_pe:.2f}")
