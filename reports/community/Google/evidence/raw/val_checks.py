# -*- coding: utf-8 -*-
"""t4 补充验算（Decimal）：历史/同业对照、锚点、分红再投注释。"""
from decimal import Decimal as D, getcontext
getcontext().prec = 30
def f(x, n=2): return f"{x:.{n}f}"

price = D("279.92"); hi = D("407.79"); lo = D("259"); sh = D("12294")
eps0 = D("10.9187"); mcap = price * sh
print("PE_normalized at 52w high 407.79:", f(hi / eps0, 2), "| at 52w low 259:", f(lo / eps0, 2),
      "| drawdown from high:", f((price / hi - 1) * 100) + "%",
      "| distance above low:", f((price / lo - 1) * 100) + "%")
print("PE at 391.43 analyst target:", f(D("391.43") / eps0, 2))
print("GAAP TTM PE 14.64 uses EPS 19.12; normalized EPS 10.9187 -> 25.6368")

print("\n-- 3y EPS CAGR by scenario (from val_final2 stdout) --")
for n, eps3 in [("乐观", "13.9764"), ("中性", "12.3809"), ("悲观", "8.9598")]:
    e3 = D(eps3)
    print(n, "EPS3", eps3, "3y CAGR", f(((e3 / eps0) ** (D(1) / 3) - 1) * 100) + "%",
          "total", f((e3 / eps0) * 100, 1) + "% of today")

print("\n-- 10y EPS CAGR by scenario --")
for n, eps10 in [("悲观", "11.019"), ("中性", "18.010"), ("乐观", "21.719")]:
    print(n, "EPS10", eps10, "10y CAGR", f(((D(eps10) / eps0) ** (D(1) / 10) - 1) * 100) + "%")

print("\n-- pessimistic exit PE anchor: earnings yield vs rf --")
rf = D("0.04971")
for pe in ["19.0", "16.0", "14.0", "11.25"]:
    print("PE", pe, "earnings yield", f(D(1) / D(pe) * 100, 2) + "%", "vs rf 4.971% ->",
          f"ERP {f((D(1) / D(pe) - rf) * 100)}pp")

print("\n-- dividend yield / total return check --")
print("div 0.88 / 279.92 =", f(D("0.88") / price * 100, 4) + "%")
print("3y ann 乐观 6.22% + div 0.3144% =", f(D("6.22") + D("0.3144"), 2) + "%")

print("\n-- SBC & buyback ratios (from data pack / 10-K / 10-Q) --")
print("SBC 9M26 23.9B / 9M OCF 127,149 =", f(D("23900") / D("127149") * 100, 2) + "%")
print("SBC 9M26 / 9M revenue 357,269 =", f(D("23900") / D("357269") * 100, 2) + "%")
print("SBC 9M26 / TTM normalized NI 134,234 =", f(D("23900") / D("134234") * 100, 2) + "%")
print("unrecognized SBC 61.8B / TTM OCF 179,551 =", f(D("61800") / D("179551") * 100, 1) + "%")

print("\n-- comp ratio sanity --")
print("PEO 2025 total 10,906,079 / median 310,826 =", f(D("10906079") / D("310826"), 1))
print("PEO total as % of PEO CAP 213,903,156:", f(D("10906079") / D("213903156") * 100, 2) + "%")
