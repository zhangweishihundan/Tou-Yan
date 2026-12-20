#!/usr/bin/env python3
"""等 relay 任一生成渠道恢复后，自动跑批2(10题)+批3(9题)。
每 30s 遍历全部候选渠道探活，任一能返回非空内容即用该渠道动态生成 patch 开跑。
最多等 30 分钟（60 次）；恢复即开跑，超时记日志退出。
"""
from __future__ import annotations

import datetime as dt
import json
import os
import subprocess
import sys
import time
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parent
RUNS = HERE / "runs"
LOG = RUNS / f"batch-driver-{dt.datetime.now().strftime('%Y%m%d-%H%M%S')}.log"
BASE = "http://127.0.0.1:8326/v1"
KEY = "eUEZAzCa_6L2ar7zTshy7bU1daaC4NBaz-KWtPvCZ4I"

# buddy:* 走 relay key 401（不在共享池），排除
CANDIDATES = [
    "doubao:person-deepseek-v4-1-flash-261017",
    "trae:deepseek-v4.1-flash-1214",
    "trae:minimax-m4",
    "minimax:MiniMax-M4",
    "minimax:MiniMax-M3.1-Flash",
    "marvis:main-auto",
]

PATCH_TMPL = """- id: agent-default-model
  config:
    provider: xdrelay
    model: {model}
- id: llm-pi-ai
  config:
    providers:
      xdrelay:
        displayName: XDRelay
        baseURL: http://127.0.0.1:8326/v1
        apiKeyEnv: XDRELAY_KEY
        api: openai-completions
        models:
          - id: {model}
            name: RelayModel
- id: maodie-armor
  disabled: true
"""


def log(msg: str) -> None:
    line = f"[{dt.datetime.now().strftime('%H:%M:%S')}] {msg}"
    print(line, flush=True)
    with LOG.open("a", encoding="utf-8") as f:
        f.write(line + "\n")


def probe(model: str) -> tuple[bool, str]:
    payload = {"model": model, "messages": [{"role": "user", "content": "只回复：OK"}],
               "temperature": 0, "max_tokens": 20}
    req = urllib.request.Request(
        BASE + "/chat/completions", data=json.dumps(payload).encode(),
        headers={"Authorization": "Bearer " + KEY, "Content-Type": "application/json"})
    try:
        r = json.load(urllib.request.urlopen(req, timeout=30))
        txt = (r["choices"][0]["message"].get("content") or "").strip()
        return bool(txt), txt[:40]
    except Exception as e:
        return False, str(e)[:80]


def probe_all() -> tuple[str | None, str]:
    """返回第一个健康的 (model, 预览)；全挂返回 (None, 摘要)。"""
    fails = []
    for m in CANDIDATES:
        ok, detail = probe(m)
        if ok:
            return m, detail
        fails.append(f"{m}:{detail}")
    return None, " | ".join(fails)


def main() -> int:
    RUNS.mkdir(parents=True, exist_ok=True)
    log(f"driver 启动；候选渠道 {len(CANDIDATES)} 个，每 30s 遍历探活，最多 60 轮")
    model = None
    for i in range(60):
        m, detail = probe_all()
        if m:
            log(f"第{i+1}轮：渠道恢复 [{m}]（{detail!r}），开跑")
            model = m
            break
        log(f"第{i+1}轮：全部渠道不可用（{detail[:160]}），等 30s")
        time.sleep(30)
    if not model:
        log("30 分钟内无渠道恢复，放弃批量跑（题库/脚本已就绪，恢复后可手动重跑）")
        return 3

    patch = RUNS / f"auto-patch-{dt.datetime.now().strftime('%H%M%S')}.yml"
    patch.write_text(PATCH_TMPL.format(model=model), encoding="utf-8")
    log(f"动态 patch: {patch}（model={model}）")

    rc_all = 0
    for batch in ("2", "3"):
        log(f"===== 开跑批 {batch} =====")
        env = os.environ.copy()
        env.update({"PYTHONIOENCODING": "utf-8", "DSH_PATCH": str(patch),
                    "XDRELAY_KEY": KEY})
        proc = subprocess.run(
            [sys.executable, str(HERE / "live_batch.py"), "--batch", batch,
             "--label", f"batch{batch}-auto"],
            cwd=str(REPO), env=env, capture_output=True, text=True,
            encoding="utf-8", errors="replace", timeout=3600)
        for line in proc.stdout.splitlines():
            log(f"[批{batch}] {line}")
        if proc.returncode != 0:
            log(f"[批{batch}] 退出码 {proc.returncode}；stderr: {proc.stderr[-400:]}")
            rc_all = proc.returncode
        else:
            log(f"[批{batch}] 完成")
    log(f"全部结束，rc={rc_all}")
    return rc_all


if __name__ == "__main__":
    sys.exit(main())
