# -*- coding: utf-8 -*-
from decimal import Decimal as D, getcontext
getcontext().prec = 28

def p(x, n=2):
    return f"{x:.{n}f}"

rev0 = D("471098")
shares = D("12294")
eps_norm = D("10.9187")

scen = [
    ("悲观", D("0.06"), D("0.26"), D("30")),
    ("中性", D("0.13"), D("0.315"), D("35")),
    ("乐观", D("0.18"), D("0.34"), D("40")),
]
for name, g, m, pe in scen:
    rev3 = rev0 * (1 + g) ** 3
    ebit3 = rev3 * m
    ni3 = ebit3 * D("0.82")
    eps3 = ni3 / shares
    implied = (eps3 / eps_norm) ** (D(1) / 3) - 1
    target = eps3 * pe
    cagr = (target / D("279.92")) ** (D(1) / 3) - 1
    print(name, "g_rev", p(g * 100), "| rev3", p(rev3, 0), "| m", p(m * 100, 1),
          "| ni3", p(ni3, 0), "| eps3", p(eps3, 3), "| implied_eps_cagr", p(implied * 100),
          "| pe", p(pe, 0), "| target", p(target), "| cagr", p(cagr * 100))

# 3 年后收入占 TAM 比：global digital ad spend + cloud
# 2026: digital ad ~972.5B; cloud 2026 annualized ~ 168*4 = 672B
for name, g, m, pe in scen:
    rev3 = rev0 * (1 + g) ** 3
    ad = D("972.5") * D("1.132") ** 3
    cloud = D("672") * D("1.30") ** 3
    tam3 = ad + cloud
    print(name, "rev3$B", p(rev3 / 1000, 1), "TAM3$B(~)", p(tam3, 1), "share", p(rev3 / 1000 / tam3 * 100, 1))

# 当前隐含
print("TTM fcf yield", p(D("19747") / D("3441336") * 100))
print("norm PE", p(D("279.92") / eps_norm))
print("mcap", p(D("279.92") * shares, 0))
# EV
print("EV", p(D("3441336") + D("150331") - D("265098"), 0))
# PE 历史
print("历史 avg PE 26.93 / 2025 28.98")
