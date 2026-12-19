# -*- coding: utf-8 -*-
"""t4 第七步：反向 DCF + 静态 PE/同行对照 + 三情景概率加权（Decimal，一次性）。"""
from decimal import Decimal as D, getcontext
getcontext().prec = 30
def f(x, n=2): return f"{x:.{n}f}"

price = D("279.92"); sh = D("12294"); mcap = D("3441336.48")
eps0 = D("10.9187"); ni0 = D("134234.48")
rf = D("0.0497")

print("== 0. 口径复核 ==")
print("market cap calc:", f(price * sh, 2), "| reported 3,441,336.48 -> diff%", f((price * sh / mcap - 1) * 100, 4))
print("normalized NI 235310 - 129584*0.78 =", f(D("235310") - D("129584") * D("0.78"), 2), "| EPS", f((D("235310") - D("129584") * D("0.78")) / sh, 4))
print("FY2025 GAAP EPS 132170/12294 =", f(D("132170") / sh, 4), "| static PE =", f(price / (D("132170") / sh), 2))
print("GAAP TTM EPS 19.12 PE", f(price / D("19.12"), 2), "| normalized PE", f(price / eps0, 2))
print("shares A 5888+B 828+C 5578 =", 5888 + 828 + 5578)
print("TTM equity-gain share of NI:", f(D("129584") / D("235310") * 100, 2) + "%")
print("normalized net margin:", f(ni0 / D("471098") * 100, 2) + "%", "| FY25 net margin:", f(D("132170") / D("402836") * 100, 2) + "%")

print("\n== 1. reverse DCF @ r=10%, 10y, payout=0 ==")
r = D("0.10"); lp = (1 + r) ** 10
need = mcap * lp
print("required terminal equity value = mcap*(1.10)^10 =", f(need))
for label, pe in [("悲观 PE 11.25", D("11.25")), ("基准 PE 12.1429", D("12.1429")), ("乐观 PE 13.3333", D("13.3333")),
                  ("15.0", D("15")), ("20.0", D("20")), ("24.0", D("24")), ("25.64(当前正常化PE)", D("25.64"))]:
    prof = need / pe
    cagr = (prof / ni0) ** (D(1) / 10) - 1
    print(f"exitPE {label}: required 10y-end profit {f(prof)} | 10y NI CAGR {f(cagr * 100)}% | vs eps0->EPS10 {f(prof / sh, 2)}")

print("\n== 2. reverse: EPS needed at 10% return ==")
for pe in [D("11.25"), D("12.1429"), D("13.3333"), D("15"), D("20"), D("24"), D("25.64")]:
    eps10 = price * lp / pe
    cagr = (eps10 / eps0) ** (D(1) / 10) - 1
    print(f"exitPE {pe}: EPS10 {f(eps10, 2)} | 10y EPS CAGR {f(cagr * 100)}%")

print("\n== 3. reverse: at growth 15%/18%/20% what 10y IRR ==")
for g in [D("0.15"), D("0.18"), D("0.20")]:
    ni10 = ni0 * (1 + g) ** 10
    for pe in [D("15"), D("20"), D("24")]:
        v = ni10 * pe
        irr = (v / mcap) ** (D(1) / 10) - 1
        print(f"g {f(g*100)}% exitPE {pe}: NI10 {f(ni10, 1)} -> IRR {f(irr*100)}%")

print("\n== 4. 三情景 % / EV / 3y 回报 ==")
for name, eps3, pe in [("乐观", D("13.9772"), D("24")), ("中性", D("12.3815"), D("23.8")), ("悲观", D("8.9594"), D("19"))]:
    tp = eps3 * pe
    print(name, "EPS3", f(eps3, 4), "PE", pe, "target", f(tp, 2), "upside", f((tp / price - 1) * 100), "%", "3y ann", f(((tp / price) ** (D(1) / 3) - 1) * 100), "%")
ev = D("0.25") * D("335.45") + D("0.50") * D("294.68") + D("0.25") * D("170.23")
print("EV(25/50/25) =", f(ev, 2), "vs price", f((ev / price - 1) * 100), "%")

print("\n== 5. 10y expected IRR (25/50/25) ==")
for k, bear, base, bull in [("r=10%", D("-7.8219"), D("-2.4380"), D("0.3401")),
                            ("r=8%", D("-5.1316"), D("0.9005"), D("4.4922")),
                            ("r=12%", D("-9.8560"), D("-4.8594"), D("-2.5054"))]:
    e = D("0.25") * bear + D("0.50") * base + D("0.25") * bull
    print(k, "expected IRR", f(e), "%")

print("\n== 6. 安全边际 / 买入价 ==")
for pe in [D("11.25"), D("12.1429"), D("13.3333")]:
    eps10 = eps0 * (1 + D("0.07")) ** 10
    fair = eps10 * pe
    print("assume 7% EPS CAGR to 2036, exitPE", pe, "-> fair value today @10%:", f(fair / lp, 2))
print("current price vs fair(7% CAGR, PE 12.14, 10%):", f(price / (eps0 * (1 + D("0.07")) ** 10 * D("12.1429") / lp) * 100 - 100, 2), "%")
print("required margin-of-safety buy price = fair x 0.75:", f(eps0 * (1 + D("0.07")) ** 10 * D("12.1429") / lp * D("0.75"), 2))

print("\n== 7. ROIC/回报 ==")
print("FY25 ROIC 28.73% (SA) vs NOPAT/IC: 129039*0.78 / (677549-114767?) sample =", f(D("129039") * D("0.78") / (D("677549") - D("114767")) * 100, 2), "% (仅方向，IC 用权益-净现金近似)")
print("normalised ROE = 134234/((415265+677549)/2) =", f(ni0 / ((D("415265") + D("677549")) / 2) * 100, 2), "%")
