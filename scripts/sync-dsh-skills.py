#!/usr/bin/env python3
"""Generate DeepSeek Harness (DSH) skills from AI Berkshire canonical command files.

Design: `skills/*.md` is the single canonical source (upstream, untouched).
This script adds a THIRD generated layer alongside the upstream `codex-skills/`:

    skills/*.md  (canonical)
        |-- scripts/sync-codex-skills.py  -> codex-skills/*/SKILL.md   (upstream)
        +-- scripts/sync-dsh-skills.py    -> dsh-skills/*/SKILL.md     (this file)

All DSH adaptation (tool-face mapping, path conversion, stance notes) lives in
the generated layer, so `git pull` on upstream never clobbers local changes and
every adaptation is reproducible by re-running this script.

Usage:
    python scripts/sync-dsh-skills.py            # generate / regenerate
    python scripts/sync-dsh-skills.py --check    # verify generated files are current
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CLAUDE_SKILLS = ROOT / "skills"
DSH_SKILLS = ROOT / "dsh-skills"
REPO_ROOT_DISPLAY = r"D:\zhangweiweb3\05-Skills\投研技能\ai-berkshire"

PREFIX = "berkshire-"

# cn name, one-line capability, trigger phrases
SKILL_META: dict[str, tuple[str, str, str]] = {
    "bottleneck-hunter": ("瓶颈猎手", "定位公司或行业的关键约束点与增长瓶颈", "找瓶颈/卡在哪/制约因素"),
    "deep-company-series": ("深度公司系列", "对单一公司做多篇连续的深度拆解", "深度系列/连载拆解/公司专题"),
    "dyp-ask": ("段永平问答", "用段永平的本分与生意本质视角问答", "段永平怎么看/本分/生意本质"),
    "earnings-review": ("财报点评", "读财报与电话会 transcript 判断业绩变化与持有价值", "财报点评/季报解读/业绩变好还是变坏"),
    "earnings-team": ("财报团队", "四大师视角并行点评财报并出公众号定稿", "财报团队/四视角财报/财报会"),
    "era-alpha": ("时代阿尔法", "从时代与产业变迁中找结构性机会", "时代机会/产业变迁/结构性机会"),
    "eval-bench": ("评测基准", "评测与对比研究能力的一组基准题", "评测/基准/盲测"),
    "financial-data": ("财务数据规范", "各市场财务数据的权威来源与交叉验证规范", "数据源/交叉验证/财报来源"),
    "income-investment": ("收益投资", "以股息与现金流为核心的投资分析", "股息/收息/现金流投资"),
    "industry-funnel": ("行业漏斗", "逐层筛选行业的漏斗式研究方法", "行业筛选/漏斗/赛道筛选"),
    "industry-research": ("行业研究", "单行业全景研究：规模、格局、产业链", "行业研究/行业格局/产业链"),
    "investment-checklist": ("投资检查清单", "按清单逐项核验投资论点", "检查清单/逐项核验/打勾"),
    "investment-research-lite": ("轻量投研", "快速版四大师综合分析", "快速分析/轻量投研/快速看看"),
    "investment-research": ("投研", "巴菲特-芒格-段永平-李录四大师综合分析", "投研/四大师/值不值得投/综合分析"),
    "investment-team": ("投研团队", "四角色并行 Agent 团队做深度投研", "投研团队/并行分析/团队研究"),
    "management-deep-dive": ("管理层深挖", "深挖管理层能力圈、诚信与资本配置", "管理层/CEO/资本配置/治理"),
    "news-pulse": ("新闻脉搏", "聚合新闻并判断对持仓与行业的影响", "新闻/热点/舆情/影响"),
    "portfolio-review": ("组合复盘", "复盘组合结构、收益与风险敞口", "组合/复盘/持仓结构"),
    "private-company-research": ("非上市公司研究", "用公开信息研究未上市公司", "非上市公司/一级市场/未上市"),
    "quality-screen": ("质量筛选", "按质量因子批量筛选公司", "质量筛选/好公司/筛股"),
    "thesis-drift": ("论点漂移", "检测投资论点是否偏离原始假设", "论点漂移/假设变化/逻辑变了"),
    "thesis-tracker": ("论点追踪", "长期维护与更新投资论点", "论点追踪/投资逻辑/持续跟踪"),
    "wechat-article": ("公众号文章", "把投研结论改写成公众号文章", "公众号/文章/改写成长文"),
}

ADAPTER_NOTE = r"""## DSH adapter note（自动生成，勿手改）

本文件由 `scripts/sync-dsh-skills.py` 从 `skills/__SOURCE__` 生成，供 DeepSeek Harness (DSH) 使用。
源文件 `skills/` 是唯一 canonical 来源；改工作流请改源文件后重跑同步脚本。

**工具面映射（Claude Code → DSH）**

| 源文件里的 Claude 工具 | DSH 对应工具 |
|---|---|
| `$ARGUMENTS` | 用户本轮请求 |
| `WebSearch` / `WebFetch` | `web_search` / `multi_search` / `advanced_search` |
| `Bash` | `pwsh`（Windows） |
| `Read` / `Write` / `Glob` / `Grep` | `read` / `write` / `glob` / `grep` |
| `TeamCreate` / `TaskCreate` / `Task` / `TaskUpdate` / `SendMessage` / `TeamDelete` | `agent_teams_*` 系列与 `subagent` |
| `python3` | `python`（本机 3.13.5） |

**路径转换**

- 仓库根：`__REPO__`
- 源文件里的 `~/ai-berkshire/` 一律指上述仓库根。
- `tools/*.py` 从仓库根运行：`python tools/financial_rigor.py ...`（不能用 `python3`，Windows 无此别名）。
- 报告保存路径 `~/{公司名}投资研究报告_{日期}.md` → 写到工作区 `reports/` 或用户指定目录，并在回复里给出完整路径。

**环境特例（DSH 上必须照做）**

- 源文件「WebSearch 权限预检 / `.claude/settings.local.json` 白名单」是 Claude Code 特有步骤：DSH 的 `web_search` 无需白名单，**跳过该预检**，不要因为它而中止研究。
- 源文件的团队步骤（TeamCreate/TaskCreate/Task×4/SendMessage/TeamDelete）在 DSH 上用 `agent_teams_*` 真实并行执行；若只需单视角快速分析，直接用 `subagent`。
- **联网失败禁止伪装**：若 `web_search` 不可用，禁止用训练知识冒充联网结果，报告顶部醒目标注「⚠️ 未能联网，基于训练知识，置信度降级」。

**Windows PowerShell 传参坑（实测踩过，必看）**

`financial_rigor.py cross-validate --values` 的 JSON 参数：直接写单引号包裹的标准 JSON（形如 `{"a":1,"b":2}`）在 Windows PowerShell 里双引号会被吞，Python 侧 `json.loads` 报 `JSONDecodeError: Expecting property name enclosed in double quotes`。

**可用写法**：反斜杠转义内部的双引号，外层仍用 PowerShell 单引号——

```powershell
python tools/financial_rigor.py cross-validate --field NAME --values '{\"来源A\":120067,\"SEC_10K\":120067}' --unit million_USD
```

（上面代码块已是正确的命令行原文，照抄即可：`\"` 是反斜杠转义的双引号，用来绕过 PowerShell 对双引号的吞掉。实测 exit 0、偏差 0.00%。失败写法：标准 JSON 单引号被吞、`$PSNativeCommandArgumentPassing='Standard'` 无效、`--%` stop-parsing 报 unrecognized arguments。）

其他子命令（verify-market-cap / verify-valuation / three-scenario / verify 系列）都是纯数字参数，无此问题，正常传即可。

**立场（选型①A：照搬 berkshire）**

- 本技能按 berkshire 既定立场输出分层建仓档位与价格区间，原样保留，不改写为 facts-not-advice。
- 报告须标注数据截止日期（先取系统日期，不用训练数据里的日期）。

**研究纪律（保留上游，不得删减）**

- 财务数据至少两个独立来源交叉验证，误差 >1% 须标记。
- 关键计算走 `tools/financial_rigor.py`（Decimal 精确十进制），禁止心算。
- 严格区分「事实」与「观点/推测」；不确定处标注「数据不足」，不用推测填满框架。
- 每个核心判断附反面论据；结论从数据自然推出，不预设立场。

---

（以下为上游 canonical 工作流正文）

"""


def split_frontmatter(text: str) -> tuple[str | None, str]:
    if not text.startswith("---\n"):
        return None, text
    end = text.find("\n---\n", 4)
    if end == -1:
        return None, text
    return text[4:end], text[end + 5:].lstrip("\n")


def first_heading(text: str, fallback: str) -> str:
    for line in text.splitlines():
        if line.startswith("# "):
            return line[2:].strip()
    return fallback


def yaml_quote(value: str) -> str:
    return '"' + value.replace("\\", "\\\\").replace('"', '\\"') + '"'


def build_frontmatter(name: str, body: str) -> str:
    cn, capability, triggers = SKILL_META.get(
        name, (name, first_heading(body, name), "")
    )
    title = first_heading(body, cn)
    desc = f"投研技能·{cn}：{capability}。用户说「{triggers}」时用。AI Berkshire 四大师框架 DSH 适配版；上游标题「{title}」。"
    return (
        "---\n"
        f"name: {PREFIX}{name}\n"
        f"description: {yaml_quote(desc)}\n"
        "metadata:\n"
        "  author: zhangwei\n"
        "  spec: agentskills.io\n"
        "  upstream: xbtlin/ai-berkshire\n"
        "  generated-by: scripts/sync-dsh-skills.py\n"
        "---\n\n"
    )


def dsh_body(name: str, body: str) -> str:
    # Use replace() instead of str.format(): the adapter note contains literal
    # braces in JSON/PowerShell examples, which .format() would misread.
    note = ADAPTER_NOTE.replace("__SOURCE__", f"{name}.md").replace(
        "__REPO__", REPO_ROOT_DISPLAY
    )
    return note + body.rstrip() + "\n"


def main() -> None:
    check = "--check" in sys.argv[1:]
    unknown = [a for a in sys.argv[1:] if a != "--check"]
    if unknown:
        raise SystemExit(f"Unknown argument(s): {', '.join(unknown)}")

    if not check:
        DSH_SKILLS.mkdir(exist_ok=True)

    count = 0
    stale: list[str] = []
    for source in sorted(CLAUDE_SKILLS.glob("*.md")):
        name = source.stem
        _, body = split_frontmatter(source.read_text(encoding="utf-8"))
        content = build_frontmatter(name, body) + dsh_body(name, body)
        # Prefix the directory too, so the installed folder name matches the
        # frontmatter `name:` (berkshire-<name>) and cannot collide with other
        # skills in D:\DSH\skills.
        target_dir = DSH_SKILLS / f"{PREFIX}{name}"
        target = target_dir / "SKILL.md"
        if check:
            if not target.exists() or target.read_text(encoding="utf-8") != content:
                stale.append(str(target.relative_to(ROOT)))
        else:
            target_dir.mkdir(parents=True, exist_ok=True)
            target.write_text(content, encoding="utf-8")
        count += 1

    if check:
        if stale:
            print("DSH skills are out of date:")
            for p in stale:
                print(f"  {p}")
            raise SystemExit(1)
        print(f"Checked {count} DSH skills in {DSH_SKILLS.relative_to(ROOT)}")
        return

    print(f"Generated {count} DSH skills in {DSH_SKILLS.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
