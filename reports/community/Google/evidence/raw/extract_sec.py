import json, os
p = r"<repo>\01-进行中\投研\AI_Berkshire_谷歌跑通_20261218\raw\sec_companyfacts.json"
j = json.load(open(p, encoding="utf-8"))
gaap = j["facts"]["us-gaap"]
want = ["RevenueFromContractWithCustomerExcludingAssessedTax","Revenues","CostOfRevenue","GrossProfit","OperatingIncomeLoss","NetIncomeLoss","NetIncomeLossAttributableToParent","CashAndCashEquivalentsAtCarryingValue","ShortTermInvestments","MarketableSecuritiesCurrent","LongTermDebtNoncurrent","LongTermDebtCurrent","LongTermDebt","DebtCurrent","PaymentsToAcquirePropertyPlantAndEquipment","NetCashProvidedByUsedInOperatingActivities","ResearchAndDevelopmentExpense","IncomeTaxExpenseBenefit","EarningsPerShareDiluted","WeightedAverageNumberOfDilutedSharesOutstanding","StockholdersEquity"]
def latest(concept, forms=("10-K","10-Q"), unit="USD", n=6, fy=None, fp=None):
    if concept not in gaap: return None
    rows = gaap[concept]["units"].get(unit, [])
    out=[]
    for r in rows:
        if r.get("form") not in forms: continue
        if fy and r.get("fy")!=fy: continue
        if fp and r.get("fp")!=fp: continue
        out.append(r)
    out.sort(key=lambda r:(r.get("end",""), r.get("filed","")))
    return out[-n:]
for c in want:
    if c not in gaap:
        print(c, "MISSING"); continue
    rows = gaap[c]["units"]
    uk = list(rows.keys())[0]
    rs = rows[uk]
    # annual FY2025: form 10-K, fp FY, end 2025-12-31
    fy25 = [r for r in rs if r.get("form")=="10-K" and r.get("fp")=="FY" and r.get("end","").startswith("2025-12")]
    latest_q = sorted([r for r in rs if r.get("form") in ("10-K","10-Q")], key=lambda r:(r.get("end",""),r.get("filed","")))[-3:]
    print("==", c, "unit", uk)
    for r in fy25[:2]:
        print("   FY2025:", r.get("val"), r.get("end"), r.get("filed"), r.get("frame"))
    for r in latest_q:
        print("   latest:", r.get("val"), r.get("start"), "->", r.get("end"), r.get("form"), r.get("fp"), r.get("filed"), r.get("frame"))
