# -*- coding: utf-8 -*-
"""t4 第七步修正/补充验算：优先股转股股数、Berkshire 私募价、反向 DCF 所需收入增速。"""
from decimal import Decimal as D, getcontext
getcontext().prec = 30
def p(label, val, n=2):
    print(f"{label}: {val:.{n}f}")

# 优先股：19.0B 清算价 / 转股价
p("pref conversion shares @ $355.1982 (initial)", D(19000) / D("355.1982"), 2)   # 百万股 -> 53.49M
p("pref conversion shares @ $532.6704 (cap)", D(19000) / D("532.6704"), 2)        # 35.67M
p("pref shares as % of 12,294M @ initial", (D(19000) / D("355.1982")) / 12294 * 100, 2)
# Berkshire 私募：10.0B / 28M 股
p("Berkshire private placement avg price (10.0B/28M)", D(10000) / 28, 2)
p("price 279.92 vs placement avg - 1", (D("279.92") / (D(10000) / 28) - 1) * 100, 2)
# 公开增发 20.5B/58M
p("public offering avg price (20.5B/58M)", D(20500) / 58, 2)
# 反向 DCF：r=10%，10 年，exit PE 24.0 / 23.8 / 19.0
mcap = D("3441336.48"); sh = D(12294); eps0 = D("10.9187"); rev0 = D(471098)
val10 = mcap * (D("1.10") ** 10)
for pe, margin in [("24.0", D("0.335")), ("23.8", D("0.305")), ("19.0", D("0.240"))]:
    pe = D(pe)
    ni10 = val10 / pe
    eps10 = ni10 / sh
    ebit10 = ni10 / D("0.818")
    rev10 = ebit10 / margin
    print("exitPE", pe, "NI10", f"{ni10:,.0f}", "EPS10", f"{eps10:.2f}",
          "10y EPS CAGR", f"{(eps10 / eps0) ** (D(1)/10) * 100 - 100:.2f}%",
          "| with margin", f"{margin*100:.1f}%", "rev10", f"{rev10:,.0f}",
          "10y rev CAGR", f"{(rev10 / rev0) ** (D(1)/10) * 100 - 100:.2f}%")
# 当前 25.64x 正常化 PE 对应 earnings yield 与 rf
p("earnings yield at PE 25.6368", 100 / D("25.6368"), 4)
p("rf 4.979% -> ERP pp", 100 / D("25.6368") - D("4.979"), 4)
# 三年情景年化 EPS 增速与 3 年 EPS 倍数
for n, e3 in [("乐观", "13.9764"), ("中性", "12.3809"), ("悲观", "8.9598")]:
    e3 = D(e3)
    print(n, "EPS3", e3, "3y EPS CAGR", f"{(e3 / eps0) ** (D(1)/3) * 100 - 100:.2f}%", "x", f"{e3/eps0:.2f}")
# 10 年 EPS 与 3+7 分拆
for n, e10 in [("悲观", "11.019"), ("中性", "18.010"), ("乐观", "21.719")]:
    print(n, "EPS10", e10, "10y EPS CAGR", f"{(D(e10) / eps0) ** (D(1)/10) * 100 - 100:.2f}%", "x", f"{D(e10)/eps0:.2f}")
