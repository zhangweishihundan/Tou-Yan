import json
p = r"<repo>\01-进行中\投研\AI_Berkshire_谷歌跑通_20261218\raw\sec_companyfacts.json"
j = json.load(open(p, encoding="utf-8"))
dei = j["facts"].get("dei", {})
for k in dei:
    print("dei:", k)
for k in ["EntityCommonStockSharesOutstanding"]:
    if k in dei:
        for r in sorted(dei[k]["units"]["shares"], key=lambda r:r.get("end",""))[-12:]:
            print(r)
gaap=j["facts"]["us-gaap"]
for k in ["OtherNonoperatingIncomeExpense","NonoperatingIncomeExpense","IncomeLossFromContinuingOperationsBeforeIncomeTaxesExtraordinaryItemsNoncontrollingInterest","NetIncomeLossAttributableToNoncontrollingInterest","PaymentsForRepurchaseOfCommonStock","PaymentsOfDividends","WeightedAverageNumberOfSharesOutstandingBasic","CommonStockSharesOutstanding","MarketableSecuritiesNoncurrent","OperatingLeaseLiabilityNoncurrent","OperatingLeaseLiabilityCurrent","IncomeLossFromEquityMethodInvestments","EquitySecuritiesFvNiUnrealizedGainLoss","EquitySecuritiesFvNiGainLoss"]:
    if k not in gaap: print(k,"MISSING"); continue
    rs = gaap[k]["units"]
    uk=list(rs.keys())[0]
    print("==",k,uk)
    for r in sorted(rs[uk], key=lambda r:(r.get("end",""),r.get("filed","")))[-6:]:
        print("   ", r.get("val"), r.get("start"), r.get("end"), r.get("form"), r.get("fp"), r.get("filed"))
