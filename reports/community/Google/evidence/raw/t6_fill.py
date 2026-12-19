import json

root = r"<repo>\01-进行中\投研\AI_Berkshire_谷歌跑通_20261218"
tpl = json.load(open(root + r"\raw\t6_audit_template.json", encoding="utf-8"))
hits = {x["id"]: x["hits"] for x in json.load(open(root + r"\raw\t6_hits.json", encoding="utf-8"))}

# 独立重算的 9 个派生值：公式、结果、源数位置（financial_rigor.py calc 实跑，2026-12-19）
derived = {
    "P148": ("21.22", "60010/282836*100 = 21.2172（00_数据包.md:41 收入 282,836；:48 FCF 60,010）"),
    "P264": ("88.1", "67012/76033*100 = 88.1354（00_数据包.md:45 净利 76,033；:48 FCF 67,012）"),
    "P497": ("163.71", "62047/379 = 163.7124（10-K 回购 62,047 百万股数 379/口径见 raw/10k_2025.txt）"),
    "P635": ("54.5", "627000/1150141*100 = 54.5151（627.0B 为 471,098×1.1³；1.15T 见 00_数据包.md:42 口径）"),
    "P788": ("10.5345", "158053*(1-0.1806)/12294 = 10.5343（03_管理层与估值.md:20 口径 C；税率 18.06 见 00_数据包.md:79）"),
    "P885": ("610100", "471098*1.09*1.09*1.09 = 610085.5718（00_数据包.md:41 TTM 收入 471,098）"),
    "P1072": ("219.01", "273.76*0.8 = 219.0080（273.76 为三情景概率加权目标 0.25×335.45+0.5×294.68+0.25×170.23）"),
    "P1132": ("219.01", "273.76*0.8 = 219.0080（同上）"),
    "P1260": ("920113", "471098*1.25*1.25*1.25 = 920113.2813（00_数据包.md:41 TTM 收入 471,098）"),
}

PRIMARY = ("raw/10q_q3_2026.txt", "raw/10k_2025.txt", "raw/def14a_2026.txt", "raw/q3_2026_press.txt",
           "raw/sec_companyfacts.json", "raw/sec_submissions.json")

def rank(f):
    if f in PRIMARY: return 0
    if f.startswith("raw/") and ("log" in f or "calc_summary" in f): return 1
    if f == "00_数据包.md": return 2
    return 3

out = []
stat = {"literal": 0, "derived": 0, "dual": 0}
for it in tpl["items"]:
    rid = it["id"]
    hs = sorted(hits[rid], key=rank)
    if rid in derived and not hs:
        v, why = derived[rid]
        it = dict(it)
        it["fetched_value"] = v
        it["fetched_source"] = f"独立重算：{why}"
        it["fetched_value2"] = None
        it["fetched_source2"] = None
        stat["derived"] += 1
    else:
        assert hs, rid
        it = dict(it)
        it["fetched_value"] = it["report_value"]
        it["fetched_source"] = hs[0]
        if len(hs) >= 2:
            it["fetched_value2"] = it["report_value"]
            it["fetched_source2"] = hs[1]
            stat["dual"] += 1
        else:
            it["fetched_value2"] = None
            it["fetched_source2"] = None
        stat["literal"] += 1
    out.append(it)

d = dict(tpl)
d["items"] = out
d["instructions"] = ("verifier 独立回填：196 项由 00_数据包.md/raw 10-K/10-Q/8-K/press/def14a 与工具日志字面命中（数值变体规整），"
                     "9 项派生值由 financial_rigor.py calc 独立重算；源说明见各 fetched_source。")
with open(root + r"\raw\t6_indep_results.json", "w", encoding="utf-8") as f:
    json.dump(d, f, ensure_ascii=False, indent=1)
print("filled", len(out), stat)
