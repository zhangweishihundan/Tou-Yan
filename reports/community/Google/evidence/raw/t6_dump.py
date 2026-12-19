import json
d = json.load(open(r"<repo>\01-进行中\投研\AI_Berkshire_谷歌跑通_20261218\raw\t6_audit_template.json", encoding="utf-8"))
out = []
for it in d["items"]:
    out.append(f"{it['id']}\t{it['report_value']}{it['unit']}\tL{it['line']}\t{it['context'][:150]}")
open(r"<repo>\01-进行中\投研\AI_Berkshire_谷歌跑通_20261218\raw\t6_items_dump.txt", "w", encoding="utf-8").write("\n".join(out))
print(len(out))
