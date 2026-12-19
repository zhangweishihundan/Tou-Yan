import json, re

root = r"<repo>\01-进行中\投研\AI_Berkshire_谷歌跑通_20261218"
tpl = json.load(open(root + r"\raw\t6_audit_template.json", encoding="utf-8"))

srcs = {
    "00_数据包.md": open(root + r"\00_数据包.md", encoding="utf-8").read(),
    "raw/10q_q3_2026.txt": open(root + r"\raw\10q_q3_2026.txt", encoding="utf-8", errors="ignore").read(),
    "raw/10k_2025.txt": open(root + r"\raw\10k_2025.txt", encoding="utf-8", errors="ignore").read(),
    "raw/def14a_2026.txt": open(root + r"\raw\def14a_2026.txt", encoding="utf-8", errors="ignore").read(),
    "raw/q3_2026_press.txt": open(root + r"\raw\q3_2026_press.txt", encoding="utf-8", errors="ignore").read(),
    "raw/t4_final_tool_log.txt": open(root + r"\raw\t4_final_tool_log.txt", encoding="utf-8", errors="ignore").read(),
    "raw/t4_report_cmd_log.txt": open(root + r"\raw\t4_report_cmd_log.txt", encoding="utf-8", errors="ignore").read(),
    "raw/val_final2_log.txt": open(root + r"\raw\val_final2_log.txt", encoding="utf-8", errors="ignore").read(),
    "raw/t4_reverse_dcf_log.txt": open(root + r"\raw\t4_reverse_dcf_log.txt", encoding="utf-8", errors="ignore").read(),
    "raw/financial_rigor_log.txt": open(root + r"\raw\financial_rigor_log.txt", encoding="utf-8", errors="ignore").read(),
    "raw/financial_rigor_log3.txt": open(root + r"\raw\financial_rigor_log3.txt", encoding="utf-8", errors="ignore").read(),
    "raw/financial_rigor_log4.txt": open(root + r"\raw\financial_rigor_log4.txt", encoding="utf-8", errors="ignore").read(),
    "raw/calc_summary.txt": open(root + r"\raw\calc_summary.txt", encoding="utf-8", errors="ignore").read(),
    "raw/calc_summary2.txt": open(root + r"\raw\calc_summary2.txt", encoding="utf-8", errors="ignore").read(),
}
norm = {k: v.replace(",", "") for k, v in srcs.items()}

def variants(v):
    s = v.replace(",", "")
    out = {s}
    try:
        f = float(s)
        out.add(f"{f:g}")
        if f == int(f): out.add(str(int(f)))
        out.add(f"{f:.2f}"); out.add(f"{f:.1f}")
    except ValueError:
        pass
    return {x for x in out if x}

rows = []
for it in tpl["items"]:
    v = it["report_value"]
    hits = [n for n, t in norm.items() if any(vv in t for vv in variants(v))]
    rows.append((it["id"], v, it["unit"], it["line"], hits, it["context"][:110]))

nohit = [r for r in rows if not r[4]]
print("TOTAL", len(rows), "NOHIT", len(nohit))
for r in nohit:
    print("NO", r[0], r[1], r[2], "L", r[3], "|", r[5])
with open(root + r"\raw\t6_hits.json", "w", encoding="utf-8") as f:
    json.dump([{"id": r[0], "v": r[1], "u": r[2], "line": r[3], "hits": r[4]} for r in rows], f, ensure_ascii=False, indent=1)
