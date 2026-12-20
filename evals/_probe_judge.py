#!/usr/bin/env python3
"""一次性探针：验证 openai backend 经 relay 可做裁判（结构化 JSON 输出）。"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from adapters import call_llm

os.environ["OPENAI_BASE_URL"] = "http://127.0.0.1:8326/v1"
os.environ["OPENAI_API_KEY"] = "eUEZAzCa_6L2ar7zTshy7bU1daaC4NBaz-KWtPvCZ4I"

prompt = """你是投资研报裁判。只输出一个 JSON 对象，不要任何解释文字。
格式：{"score": 0到100的整数, "verdict": "PASS或REJECT", "reason": "一句话"}
待评报告摘要：某公司2026Q3营收同比增长3%，毛利率89%，现金流健康。
你的判断："""

for model in ["doubao:person-deepseek-v4-1-flash-261017", "minimax:MiniMax-M3.1-Flash"]:
    try:
        res = call_llm(prompt=prompt, backend="openai", model=model, timeout=120, expect_json=True)
        print("MODEL", model, "OK")
        print("TEXT", res.get("text", "")[:500])
        print("USAGE", res.get("usage"))
    except Exception as exc:
        print("MODEL", model, "FAIL", type(exc).__name__, str(exc)[:300])
