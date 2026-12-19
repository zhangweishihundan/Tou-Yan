# -*- coding: utf-8 -*-
"""t4 第七步比率/稀释/回购时机等补充验算（Decimal，一次性）。"""
from decimal import Decimal as D, getcontext
getcontext().prec = 30
def p(label, val, n=2):
    print(f"{label}: {val:.{n}f}")

# dilution / buyback
p("shares growth 2025->Q3 2026 %", (D(12294) / D(12088) - 1) * 100)
p("FY2025 avg buyback price 45,398/240", D(45398) / 240)
p("FY2024 avg buyback price 62,047/379", D(62047) / 379)
p("FY2023 avg buyback price 62,184/528", D(62184) / 528)
p("dividends FY25 10,818.72 / normalized NI 134,234.48 %", D("10818.72") / D("134234.48") * 100)
p("R&D FY2025 61,087 / revenue 402,836 %", D(61087) / D(402836) * 100)
p("SBC 9M26 23,338 / 9M rev 357,269 %", D(23338) / D(357269) * 100)
p("normalized NI 134,234.48 / TTM rev 471,098 %", D("134234.48") / D(471098) * 100)
p("pref conversion shares (19.0B / 355.1982)", D(19000) * 1000 / D("355.1982"), 1)
p("pref conversion shares (19.0B / 532.6704)", D(19000) * 1000 / D("532.6704"), 1)
p("pref dividend 1,188 (19.0B x 6.25%) / norm NI %", D(1188) / D("134234.48") * 100)
p("PE 25.6368 vs 19 (pessimistic exit) %", (D("25.6368") / D(19) - 1) * 100)
p("GAAP PE 14.64 vs normalized 25.6368 %", (D("25.6368") / D(19) - 1) * 100)
p("GAAP EPS 19.12 / norm 10.9187 - 1 %", (D("19.12") / D("10.9187") - 1) * 100)
p("analyst target 391.43 / GAAP eps 19.12 PE", D("391.43") / D("19.12"))
p("SBC 9M26 23,338 / OCF 127,149 %", D(23338) / D(127149) * 100)
p("pref 19B / mcap 3,441,336 %", D(19000) / D("3441336.48") * 100)
p("ATM used 12.4B / mcap 3,441,336 %", D(12400) / D("3441336.48") * 100)
p("public+private 30.5B shares 58M -> all-cissuance 2026", D(58))
p("total equity raised 2026 (58M common + 19M pref) / shares", D(19000) * 1000 / D(355), 0)
p("2026 buyback = 0 -> dilution 2026 shares 12,088 -> 12,294 %", (D(12294) / D(12088) - 1) * 100)
# Berkshire placement
p("Berkshire placement avg price 10.0B/28M", D(10000) / D(28) * 100 / 100)
p("price vs placement - 1 %", (D("279.92") / (D(10000) * 1000 / D(28)) - 1) * 100)
# fair value band vs price
p("downside to bear target 170.23 %", (D("170.23") / D("279.92") - 1) * 100)
p("neutral target upside %", (D("294.68") / D("279.92") - 1) * 100)
p("bull target upside %", (D("335.45") / D("279.92") - 1) * 100)
# expected value per weighted scenario 25/50/25
ev = D("0.25") * D("335.45") + D("0.50") * D("294.68") + D("0.25") * D("170.23")
p("EV 25/50/25 target", ev)
p("EV vs price %", (ev / D("279.92") - 1) * 100)
# buyback price implied 2025
p("FY2025 buyback 45.4B at avg 189.16 -> PE on normalized eps 10.92", (D("279.92") / D("10.9187")))
p("FY2025 avg buyback price / normalized EPS (2025 basis ~10) ", D(45398) / 240 / D(10))
