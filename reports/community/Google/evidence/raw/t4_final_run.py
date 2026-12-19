# -*- coding: utf-8 -*-
"""t4 第七步：最终对外口径 —— 按顺序跑 three-scenario -> terminal_value audit -> pe -> irr -> flip -> check，落日志。"""
import subprocess, json

FR = r"<tools>\skills\berkshire-investment-research\tools\financial_rigor.py"
TV = r"<tools>\skills\berkshire-investment-research\tools\terminal_value.py"
LOG = r"<repo>\01-进行中\投研\AI_Berkshire_谷歌跑通_20261218\raw\t4_final_tool_log.txt"

risks = ",".join([
    "反垄断救济:情景|中|DOJ 搜索案 2027-01 口头辩论",
    "AI资本开支回报不及预期:情景|中高|FY2026 capex 指引 195-205B",
    "搜索变现被AI侵蚀:情景|中|AI Overviews 广告位减少",
    "AI消费入口替代:情景|中|ChatGPT/Gemini 入口之争",
    "AI监管黑天鹅:未建模|低|欧盟/日本跟进",
])

cmds = [
    ["python", "-X", "utf8", FR, "three-scenario",
     "--price", "279.92", "--eps", "10.9187", "--shares", "122.94",
     "--growth", "8.58%", "4.28%", "-6.38%",
     "--pe", "24", "23.8", "19",
     "--years", "3", "--currency", "USD"],
    ["python", "-X", "utf8", TV, "audit",
     "--currency", "USD", "--r", "10%", "--roic", "20%",
     "--g", "2%", "3%", "4%", "--rf", "4.97%", "--beta", "1.05",
     "--discrete-risks", risks],
    ["python", "-X", "utf8", TV, "pe", "--roic", "20%", "--g", "2%", "--r", "10%"],
    ["python", "-X", "utf8", TV, "pe", "--roic", "20%", "--g", "3%", "--r", "10%"],
    ["python", "-X", "utf8", TV, "pe", "--roic", "20%", "--g", "4%", "--r", "10%"],
    ["python", "-X", "utf8", TV, "irr", "--profit", "135473.38", "--mcap", "3441336.48",
     "--pe", "11.25", "--years", "10", "--payout", "0%"],
    ["python", "-X", "utf8", TV, "irr", "--profit", "221417.08", "--mcap", "3441336.48",
     "--pe", "12.1429", "--years", "10", "--payout", "0%"],
    ["python", "-X", "utf8", TV, "irr", "--profit", "267014.40", "--mcap", "3441336.48",
     "--pe", "13.3333", "--years", "10", "--payout", "0%"],
    ["python", "-X", "utf8", TV, "flip", "--roic", "20%", "--r", "10%", "--delta", "2%",
     "--currency", "USD", "--rf", "4.97%", "--beta", "1.05",
     "--g", "2%", "3%", "4%", "--p", "11.25", "12.1429", "13.3333",
     "--irr10", "-7.8219%", "-2.4380%", "0.3401%", "--years", "10", "--payout", "0%",
     "--discrete-risks", risks],
]

cfg = {"Alphabet": {"roic": "20%", "g": ["2%", "3%", "4%"], "p": ["11.25", "12.1429", "13.3333"],
                    "irr10": ["-7.8219%", "-2.4380%", "0.3401%"], "k": "0"}}
cmds.append(["python", "-X", "utf8", TV, "check", "--config", json.dumps(cfg),
             "--r", "10%", "--rf", "4.97%", "--currency", "USD"])

out = []
for c in cmds:
    r = subprocess.run(c, capture_output=True, text=True, encoding="utf-8")
    out.append("### CMD: " + " ".join(c))
    out.append((r.stdout.strip() or r.stderr.strip()))
    out.append("exit=%d" % r.returncode)
    out.append("")
text = "\n".join(out)
open(LOG, "w", encoding="utf-8").write(text)
print(text)
