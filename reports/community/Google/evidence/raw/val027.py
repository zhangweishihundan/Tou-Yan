# -*- coding: utf-8 -*-
from decimal import Decimal as D, getcontext
getcontext().prec = 28
import json, re, sys

# --- 1. ROIC variants ---
op = D("156976"); tax = D("0.8182")  # effective? use 18.18% -> NOPAT = op*(1-0.1818)
nopat = op*(1-tax)
eq = D("677549"); debt = D("129823"); cash = D("265098"); lease_lt = D("4803")+D("8686")  # Q3 lease current+noncurrent?
print("nopat", f"{nopat:.0f}")
for name, ic in [("equity+debt-cash (no lease)", eq+debt-cash), ("equity+lease150331-cash", eq+D("150331")-cash)]:
    print(name, "IC", f"{ic:.0f}", "ROIC", f"{nopat/ic*100:.2f}%")

# --- 2. valuation multiples full ---
price = D("279.92"); sh = D("12294"); mcap = price*sh
print("mcap", f"{mcap:.2f}")
ni_ttm = D("235310"); ni_norm = D("134234.48")
eps_ttm = D("19.12"); eps_norm = D("10.9187")
print("PE_ttm", f"{price/eps_ttm:.2f}", "PE_norm", f"{price/eps_norm:.2f}")
print("PS", f"{mcap/D('471098'):.4f}", "P/FCF", f"{mcap/D('19747'):.2f}")
print("EV", f"{mcap+D('150331')-D('265098'):.0f}", "EV/Rev", f"{(mcap+D('150331')-D('265098'))/D('471098'):.2f}")
print("EV/EBIT", f"{(mcap+D('150331')-D('265098'))/op:.2f}")
print("EV/EBITDA", f"{(mcap+D('150331')-D('265098'))/(op+D('22000')):.2f}")
print("FCF yield ttm", f"{D('19747')/mcap*100:.4f}%", "FY2025", f"{D('73266')/mcap*100:.2f}%")
print("div yield", f"{D('0.88')/price*100:.4f}%")
print("buyback yield FY2025", f"{D('45400')/mcap*100:.2f}%")
# --- 3. FY2025 PE etc at current price ---
print("PE 2025 GAAP", f"{price/(D('132170')/sh):.2f}")
# --- 4. capital returns: total shareholder return (div+buyback) vs capex ---
print("FY2025 buyback+div", f"{D('45400')+D('4800')+D('703')+D('4500'):.0f}")
