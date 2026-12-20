#!/usr/bin/env python3
"""薄编排：dsh CLI(联网) 生成 live 答卷 + relay HTTP 裁判评分。

不改 runner.py / adapters.py / judge_l2.py 等评测引擎；只复用其只读函数：
  - runner.build_task_prompt / create_clean_sandbox / load_benchmark_tasks / summarize_run
  - judge_l2.evaluate_report
生成侧用 dsh CLI（本机唯一能联网的通道），裁判侧用 openai backend 经 relay。

用法：
  python evals/live_batch.py --task-id LIVE-01 --label probe
  python evals/live_batch.py --batch 1 --label batch1
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import time
import urllib.request
import urllib.error

HERE = Path(__file__).resolve().parent
REPO = HERE.parent
sys.path.insert(0, str(HERE))

import runner
from judge_l2 import evaluate_report

RELAY_BASE = "http://127.0.0.1:8326/v1"
RELAY_KEY = "eUEZAzCa_6L2ar7zTshy7bU1daaC4NBaz-KWtPvCZ4I"
DSH_PATCH = os.environ.get("DSH_PATCH", r"D:\DSH\scratch\headless-relay-patch.yml")
# 直调 exe+cli.js，绕开 dsh.cmd 批处理经 cmd.exe 的 8191 字符命令行上限
DSH_EXE = r"C:\Users\Administrator\AppData\Local\Programs\DeepSeek Harness\DeepSeek Harness.exe"
DSH_CLI = r"C:\Users\Administrator\AppData\Local\Programs\DeepSeek Harness\resources\app.asar\dsh\node_modules\@deepseek-ai\dsh-desktop-host\lib\cli.js"
JUDGE_MODEL = "doubao:person-deepseek-v4-1-flash-261017"
# 生成侧改裸调 relay：DSH headless 把输出卡在 16K 且 thinking 吃满，final.text 恒空
GENERATE_MODEL = "trae:deepseek-v4.1-flash-1214"
RUNNER_MODEL_LABEL = f"relay-direct/{GENERATE_MODEL}"
RUNS_DIR = REPO / "evals" / "runs"


def generate_with_dsh(task: dict) -> tuple[str, dict]:
    """裸调 relay（8326/v1）在干净沙箱里生成答卷，返回 (report_text, meta)。

    方案 B：绕开 DSH headless 客户端的 16K 输出上限 + thinking 吃满问题。
    评测对象仍是技能 prompt（build_task_prompt 原样使用），只是去掉客户端层噪声。
    """
    sandbox = runner.create_clean_sandbox(REPO, task, skill_override_dir=None)
    prompt = runner.build_task_prompt(task, sandbox)
    (sandbox / "TASK.md").write_text(prompt, encoding="utf-8")

    url = RELAY_BASE + "/chat/completions"
    body = {
        "model": GENERATE_MODEL,
        "messages": [{"role": "user", "content": prompt}],
        "max_tokens": 32000,
    }
    req = urllib.request.Request(
        url, data=json.dumps(body).encode("utf-8"),
        headers={"Content-Type": "application/json", "Authorization": "Bearer " + RELAY_KEY},
        method="POST",
    )
    t0 = dt.datetime.now()
    last_err = None
    for attempt in range(3):  # 网络抖动/上游 5xx 重试
        try:
            with urllib.request.urlopen(req, timeout=900) as r:
                obj = json.loads(r.read().decode("utf-8"))
            break
        except urllib.error.HTTPError as e:
            last_err = f"HTTP {e.code}: {e.read().decode('utf-8', 'replace')[:400]}"
            if e.code < 500:
                break
        except Exception as e:
            last_err = f"{type(e).__name__}: {str(e)[:400]}"
        time.sleep(3)
    else:
        obj = {}
    dur = (dt.datetime.now() - t0).total_seconds()

    choice = (obj.get("choices") or [{}])[0]
    msg = choice.get("message") or {}
    content = msg.get("content") or ""
    meta = {
        "returncode": 0 if content else 1,
        "duration_s": round(dur, 2),
        "model": GENERATE_MODEL,
        "finish_reason": choice.get("finish_reason"),
        "usage": obj.get("usage"),
        "reasoning_len": len(msg.get("reasoning_content") or ""),
        "final_found": bool(content),
        "error": last_err if not content else None,
    }
    return content, meta


JUDGE_FALLBACKS = [
    "trae:deepseek-v4.1-flash-1214",
    "doubao:person-minimax-m4",
    "minimax:MiniMax-M3.1-Flash",
]


def judge(report_text: str, task: dict, report_path: Path) -> dict:
    """裁判；主模型失败换备用模型再试一次，均失败记 JUDGE_ERROR（对齐 runner.py:312-325）。"""
    os.environ["OPENAI_BASE_URL"] = RELAY_BASE
    os.environ["OPENAI_API_KEY"] = RELAY_KEY
    context = f"{task['title']}（基准日 {task['cutoff']}）：{task['prompt']}"
    attempts = []
    for model in [JUDGE_MODEL] + JUDGE_FALLBACKS:
        try:
            res = evaluate_report(
                report_text=report_text,
                profile=task["profile"],
                report_path=report_path,
                repo_root=None,
                fact_anchors=task.get("fact_anchors"),
                deep_checkpoints=task.get("deep_checkpoints"),
                task_context=context,
                l1_only=False,
                judge_backend="openai",
                judge_model=model,
                timeout=300,
            )
            res["judge_model_used"] = model
            res["judge_attempts"] = attempts
            return res
        except Exception as exc:
            attempts.append({"model": model, "error": f"{type(exc).__name__}: {str(exc)[:300]}"})
    return {
        "mode": "single", "verdict": "ERROR", "exec_status": "JUDGE_ERROR",
        "total_score": None, "p0_fail_count": 0, "p1_fail_count": 0,
        "p0_fails": [], "p1_fails": [], "judge_attempts": attempts,
    }


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--task-id", help="单题 id，如 LIVE-01")
    ap.add_argument("--batch", help="批号 1/2/3（批1=已有题4技能）")
    ap.add_argument("--label", default="live")
    ap.add_argument("--reuse-answer", help="复用已有答卷文件（跳过生成，只重跑裁判）")
    args = ap.parse_args()

    # 主线 4 题 + 19 个零题技能的补充题库（不改动主题库 tasks.json）
    tasks = runner.load_benchmark_tasks(track="live")
    extra_path = REPO / "evals" / "benchmark" / "tasks_live_extra.json"
    if extra_path.exists():
        extra = json.loads(extra_path.read_text(encoding="utf-8"))["tasks"]
        tasks = tasks + extra
    # LIVE-10 = eval-bench（用"评测基准"技能测评测本身，自指，无意义），全局排除
    tasks = [t for t in tasks if t["id"] != "LIVE-10"]
    if args.task_id:
        tasks = [t for t in tasks if t["id"] == args.task_id]
    elif args.batch == "1":
        tasks = [t for t in tasks if t["skill"] in (
            "earnings-review", "investment-research", "wechat-article", "investment-checklist")]
    elif args.batch == "2":
        tasks = [t for t in tasks if t["id"] in (
            "LIVE-05", "LIVE-06", "LIVE-07", "LIVE-08", "LIVE-09",
            "LIVE-10", "LIVE-11", "LIVE-12", "LIVE-13", "LIVE-14")]
    elif args.batch == "3":
        tasks = [t for t in tasks if t["id"] in (
            "LIVE-15", "LIVE-16", "LIVE-17", "LIVE-18", "LIVE-19",
            "LIVE-20", "LIVE-21", "LIVE-22", "LIVE-23")]
    if not tasks:
        print("无匹配题目", flush=True)
        return 2

    ts = dt.datetime.now().strftime("%Y%m%d-%H%M%S")
    run_id = f"{ts}-{args.label}"
    run_dir = RUNS_DIR / run_id
    answers = run_dir / "answers"
    answers.mkdir(parents=True, exist_ok=True)

    records = []
    for task in tasks:
        tid = task["id"]
        print(f"[{run_id}] 生成 {tid} ({task['skill']}) ...", flush=True)
        if args.reuse_answer:
            ans_path = Path(args.reuse_answer)
            report = ans_path.read_text(encoding="utf-8")
            gen_meta = {"reused_from": str(ans_path), "duration_s": 0}
        else:
            report, gen_meta = generate_with_dsh(task)
            ans_path = answers / f"{tid}.md"
        ans_path.write_text(report, encoding="utf-8")
        skill_sha = runner.sha((REPO / "skills" / f"{task['skill']}.md").read_text(encoding="utf-8"))
        rec = {
            "task_id": tid, "track": "live", "skill": task["skill"],
            "profile": task["profile"], "title": task["title"],
            "answer_file": str(ans_path.relative_to(run_dir)) if ans_path.is_relative_to(run_dir) else str(ans_path),
            "answer_chars": len(report.strip()),
            "answer_sha256": runner.sha(report),
            "skill_sha256": skill_sha,
            "cutoff": task["cutoff"],
            "gen": gen_meta,
        }
        if not report.strip():
            rec["eval"] = {"verdict": "REJECT", "error": "生成正文为空"}
        else:
            print(f"[{run_id}] 裁判 {tid} ...", flush=True)
            rec["eval"] = judge(report, task, ans_path)
        records.append(rec)
        ev = rec["eval"]
        print(f"  -> {tid}: verdict={ev.get('verdict')} score={ev.get('total_score')} "
              f"P0={ev.get('p0_fail_count')} chars={rec['answer_chars']} "
              f"gen={gen_meta['duration_s']}s", flush=True)

    summary = {
        "run_id": run_id, "label": args.label, "track": "live",
        "runner": RUNNER_MODEL_LABEL, "judge": f"openai/{JUDGE_MODEL} via relay",
        "is_mock": False, "tasks": records,
        "created_at": dt.datetime.now().isoformat(),
    }
    (run_dir / "summary.json").write_text(
        json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"SUMMARY {run_dir / 'summary.json'}", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
