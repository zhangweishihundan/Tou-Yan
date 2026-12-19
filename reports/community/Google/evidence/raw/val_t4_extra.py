# -*- coding: utf-8 -*-
"""t4 第七步补充验算：正常化口径带、概率加权 IRR、税后 22% vs 18.06%、TAM 上限。Decimal。"""
from decimal import Decimal as D, getcontext
getcontext().prec = 30
def f(x, n=2): return f"{x:.{n}f}"

sh = D("12294"); price = D("279.92"); mcap = D("3441336.48")
rev_ttm = D("471098"); pretax_ttm = D("287637"); eq_gain = D("129584")
op_ttm = D("156976")

print("== normalized earnings band ==")
# A: data-pack convention: 235,310 - 129,584*(1-0.22)
a = D("235310") - eq_gain * D("0.78")
print("A datapack 22% tax on gains: NI", f(a), "EPS", f(a / sh, 4), "PE", f(price / (a / sh), 2))
# B: pretax ex-gains * (1-22%)
b = (pretax_ttm - eq_gain) * D("0.78")
print("B pretax ex-gains 158,053 x 0.78: NI", f(b), "EPS", f(b / sh, 4), "PE", f(price / (b / sh), 2))
# C: pretax ex-gains at TTM effective 18.06% (51,943/287,637)
ttm_tax = D("51943"); eff = ttm_tax / pretax_ttm
c = (pretax_ttm - eq_gain) * (1 - eff)
print("C pretax ex-gains at TTM effective", f(eff * 100, 2), "%: NI", f(c), "EPS", f(c / sh, 4), "PE", f(price / (c / sh), 2))
# D: operating income x (1-22%) (ignores -2.1B other income ex-equity)
d = op_ttm * D("0.78")
print("D op income x 0.78: NI", f(d), "EPS", f(d / sh, 4), "PE", f(price / (d / sh), 2))
print("TTM pretax check 158,826+248,520-119,709 =", D("158826") + D("248520") - D("119709"))
print("TTM tax check 26,656+47,281-21,994 =", D("26656") + D("47281") - D("21994"))
print("other income ex-equity TTM =", D("127478") - eq_gain)

print("\n== TAM ceiling (tam3=2723.2B) ==")
tam3 = D("2723200")
for share_cap in ("0.20", "0.25", "0.30"):
    cap = tam3 * D(share_cap); cap80 = cap * D("0.8")
    maxg = (cap80 / rev_ttm) ** (D(1) / 3) - 1
    print("share", share_cap, "cap", f(cap / 1000, 1) + "B", "80%", f(cap80 / 1000, 1) + "B", "max 3y rev CAGR", f(maxg * 100, 2) + "%")
for g in ("0.10", "0.09", "0.06"):
    rev3 = rev_ttm * (1 + D(g)) ** 3
    print("rev3@" + g, f(rev3 / 1000, 1) + "B", "x 3y TAM", f(rev3 / tam3 * 100, 1) + "%",
          "vs 30% cap80", f(rev3 / (tam3 * D("0.30") * D("0.8")) * 100, 1) + "%",
          "vs 25% cap80", f(rev3 / (tam3 * D("0.25") * D("0.8")) * 100, 1) + "%")

print("\n== expected 10y IRR (25/50/25) at r=10/8/12% ==")
# from terminal_value.py flip (roic 20%, g 2/3/4%)
tiers = {
    "r10": (D("-0.078219"), D("-0.024380"), D("0.003401")),
    "r8": (D("-0.051316"), D("0.009005"), D("0.044922")),
    "r12": (D("-0.098560"), D("-0.048594"), D("-0.025054")),
}
for k, (bear, base, bull) in tiers.items():
    e = D("0.25") * bear + D("0.50") * base + D("0.25") * bull
    print(k, "expected IRR", f(e * 100) + "%", "(bear/base/bull:", f(bear * 100), "/", f(base * 100), "/", f(bull * 100), ")")

print("\n== required EPS growth for 10% return ==")
vs = [("24.0", D("24.0")), ("23.8", D("23.8")), ("19.0", D("19.0")), ("12.1429", D("12.1429"))]
eps0 = a / sh
for label, pe in vs:
    lp = D("1.10") ** 10
    eps_need = price * lp / pe
    cagr = (eps_need / eps0) ** (D(1) / 10) - 1
    print("exitPE", label, "EPS10 need", f(eps_need), "implied 10y EPS CAGR", f(cagr * 100) + "%")

print("\n== buyback / issuance / SBC ==")
print("9M26 SBC 23,338 vs 9M25 17,882: +", f((D("23338") / D("17882") - 1) * 100) + "%")
print("SBC 9M26 / OCF 127,149 =", f(D("23338") / D("127149") * 100) + "%")
print("withholding 9M26 (14,167? see 10-K) vs SBC", )
print("2026 equity raised public 20.5 + private 10.0 + pref 19.0(?) =", f(D("20.5") + D("10.0") + D("19.0")), "B")
print("ATM used 12.4B of 40.0B; remaining 27.6B")
print("Berkshire placement 28M sh @ avg", f((D("10000") / 28) / 1, 2), "USD/share vs today 279.92 ->", f((price / (D("10000") / 28) - 1) * 100) + "%")
print("FY2025 buyback 45,398 / FCF 73,266 =", f(D("45398") / D("73266") * 100, 1) + "%")
