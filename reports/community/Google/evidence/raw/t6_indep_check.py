import json, os, re

root = r"<repo>\01-进行中\投研\AI_Berkshire_谷歌跑通_20261218"
tpl = json.load(open(root + r"\raw\t6_audit_template.json", encoding="utf-8"))

# 独立核验源：数据包 + 直接抓下来的 SEC/公司原文（不把 01~03 本团队分析稿当取数源）
sources = {
    "00_数据包.md": open(root + r"\00_数据包.md", encoding="utf-8").read(),
    "raw/10q_q3_2026.txt": open(root + r"\raw\10q_q3_2026.txt", encoding="utf-8", errors="ignore").read(),
    "raw/10k_2025.txt": open(root + r"\raw\10k_2025.txt", encoding="utf-8", errors="ignore").read(),
    "raw/def14a_2026.txt": open(root + r"\raw\def14a_2026.txt", encoding="utf-8", errors="ignore").read(),
    "raw/q3_2026_press.txt": open(root + r"\raw\q3_2026_press.txt", encoding="utf-8", errors="ignore").read(),
}
norm = {k: v.replace(",", "") for k, v in sources.items()}

def variants(v):
    # 报告值形态：去千分位；整数形式；带两位小数；倍数/百分号剥离
    s = v.replace(",", "")
    out = {s}
    try:
        f = float(s)
        out.add(f"{f:g}")
        out.add(f"{i:.0f}" if False else str(int(f)) if f == int(f) else s)
        out.add(f"{f:.2f}")
        out.add(f"{f:.1f}")
    except ValueError:
        pass
    return {x for x in out if x}

issues = []
for it in tpl["items"]:
    v = it["report_value"]
    hits = []
    for name, text in norm.items():
        if any(vv in text for vv in variants(v)):
            hits.append(name)
    it["_hits"] = hits
    if not hits:
        issues.append(it)

print("total", len(tpl["items"]), "no-literal-hit", len(issues))
for it in issues:
    print("MISS", it["id"], it["report_value"], it["unit"], "L", it["line"], "|", it["context"][:120])
