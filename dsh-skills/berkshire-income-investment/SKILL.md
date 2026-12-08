---
name: berkshire-income-investment
description: "投研技能·收益投资：以股息与现金流为核心的投资分析。用户说「股息/收息/现金流投资」时用。AI Berkshire 四大师框架 DSH 适配版；上游标题「Income Investment: Durable and Opportunistic Distribution Analysis」。"
metadata:
  author: zhangwei
  spec: agentskills.io
  upstream: xbtlin/ai-berkshire
  generated-by: scripts/sync-dsh-skills.py
---

## DSH adapter note（自动生成，勿手改）

本文件由 `scripts/sync-dsh-skills.py` 从 `skills/income-investment.md` 生成，供 DeepSeek Harness (DSH) 使用。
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

- 仓库根：`D:\zhangweiweb3\05-Skills\投研技能\ai-berkshire`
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

# Income Investment: Durable and Opportunistic Distribution Analysis

Analyze `$ARGUMENTS` to answer:

> Can this company produce sufficiently durable and attractive distributable income to justify a portfolio role, either as a long-term income conviction or as an opportunistic yield position?

Never treat a high displayed yield as evidence of a good opportunity. This workflow is for learning and research, not personalized investment advice.

## Input

Use this command form:

```text
/income-investment "<company or ticker>" [mode=new|existing] [role=core-income|opportunistic-income|unspecified] [quantity=...] [cost_basis=...] [portfolio_weight=...] [target_yield=...] [tax_residence=...] [portfolio_file=...] [horizon=...]
```

The company or ticker is required. All other fields are optional. Accept equivalent natural-language input. Do not invent missing values: mark them `Unknown` or `Not calculable` and state the consequence. In particular, do not estimate net income without the tax residence, account type, applicable treaty, and confirmed withholding treatment.

## Related Workflows

Use or refer to existing workflows instead of reproducing them:

| Need | Workflow |
|---|---|
| Verified financial data and cross-source reconciliation | `financial-data` |
| Full general fundamental research | `investment-research` |
| Final pre-purchase decision | `investment-checklist` |
| Portfolio fit, concentration, and sizing | `portfolio-review` |
| Post-decision monitoring | `thesis-tracker` |
| Update after reported results | `earnings-review` |
| Rapid analysis of a discrete event | `news-pulse` |

`income-investment` owns the income-specific decision. It must not silently override a current `portfolio-review` conclusion.

## Research Discipline

1. Run `date` before research. Put the data cutoff date in the report header.
2. Prefer annual and interim reports, earnings releases, investor documents, regulatory filings, official releases, and official exchange data, in that order. Use secondary sources only to fill gaps and label them as secondary.
3. Apply `skills/financial-data.md`: verify decision-critical financial data with at least two independent sources when available and flag discrepancies above 1%.
4. Date or period-label every time-sensitive figure. Separate every material statement as **Verified fact**, **Estimate**, **Assumption**, or **Analytical judgment**.
5. Use `python3 tools/financial_rigor.py` for exact payout, yield, valuation, market-cap, portfolio-income, and scenario arithmetic. Never rely on mental arithmetic for a decision-sensitive result.
6. After saving the report, run the `tools/report_audit.py extract` and `verdict` workflow. A report that fails audit is a draft, not publishable research.

## Execution Workflow

### 1. Parse the Request and Establish Data Quality

- Resolve the security, listing, currency, distribution currency, mode, desired role, and optional portfolio inputs.
- State which gross-income, net-income, yield-on-cost, portfolio contribution, and after-trade calculations are possible.
- Rate evidence quality `A` (complete primary material), `B` (partial primary material), or `C` (mostly secondary/incomplete). Materially insufficient fundamentals trigger the `INSUFFICIENT DATA` gate.

### 2. Understand the Distribution

Cover at least five years when available:

- frequency; ordinary, special, or variable status; payment currency;
- annual dividend per share and total distributions;
- counts of increases, holds, cuts, and suspensions;
- dividend CAGR, with the exact period and treatment of special dividends;
- indicative announcement, ex-dividend, record, and payment dates.

Explain that waiting for the ex-dividend date is not a free gain: the share price theoretically adjusts by the distribution. The calendar may inform execution timing, but must never justify buying a weak company or delaying a necessary sale.

### 3. Trace the Cash Available for Distribution

Analyze net-income payout, free-cash-flow payout, cash flow after necessary investment, cash-flow stability and quality, interest coverage, net debt, debt maturities, refinancing needs, maintenance and growth capex, relevant off-balance-sheet commitments, and buybacks competing with dividends.

Do not mechanically apply an EPS payout ratio across sectors:

| Sector | Required sector measures |
|---|---|
| REIT / SIIC | FFO, AFFO, occupancy, LTV |
| Bank | CET1, distributable earnings, regulatory constraints |
| Insurer | Solvency and capital generation |
| BDC | NII, NAV, non-accruals |
| Resources | Mid-cycle cash flow and variable-distribution policy |
| Telecom / utility | Capex, debt, and FCF coverage |

### 4. Test Quality and Durability

Assess the business model, moat, pricing power, cyclicality, rate/currency/commodity sensitivity, income predictability, capital allocation, management quality, and the ability to maintain the distribution in a downside case. Distinguish accounting profit from repeatable distributable cash.

### 5. Value the Income Stream

Analyze current yield, historical average yield, appropriate sector multiples, FCF yield, a reasonable intrinsic-value range, margin of safety, and combined price-decline/dividend-cut scenarios. Yield on cost is retrospective information only and never a reason to keep a position.

### 6. Calculate Usable Income

Only when inputs support it, calculate annual gross dividend, gross dividend per payment frequency, known source withholding, estimated net income, contribution to portfolio income, and annual income after the proposed trade. If tax or account information is incomplete, show gross income and explain exactly why net income is not calculable. Label treaty rates and tax treatments with jurisdiction, account assumptions, and effective date.

### 7. Check Portfolio Fit

If a portfolio is provided:

- determine current and proposed weight;
- examine sector and geographic concentration, duplicated risks, and income dependence on one industry;
- distinguish capital diversification from dividend diversification;
- read the latest relevant `portfolio-review` report when available.

If conclusions diverge, show both conclusions, explain why, and separate company quality from allocation fit. A sound income security may still merit `HOLD – DO NOT ADD`, `REDUCE`, or `WATCHLIST` because of portfolio concentration.

When data permit, show expected gross income by month. Never recommend an inferior company to fill an empty month; quarterly payers can be combined to create monthly cash flow without requiring monthly payers.

### 8. Build Three Scenarios

Provide base, adverse, and severe cases. Each must state operating assumptions, distributable cash flow, payout coverage, balance-sheet/refinancing effect, dividend outcome, and valuation implication. The adverse and severe cases must explicitly test a dividend cut rather than assuming the dividend is fixed.

## Classification, Gates, and Verdict

First classify the income profile:

- **Conviction + durable income**: quality business, sustainable and potentially growing dividend, plausible long holding period.
- **Opportunistic income**: temporary yield or discount with explicit entry, monitoring, holding-period, and exit rules.
- **Yield trap**: recurring lack of coverage, incompatible leverage/investment needs, structural decline, or yield driven mainly by a falling price.
- **Unsuitable for income**: no meaningful distribution, marginal yield, insufficient evidence, or shareholder returns primarily delivered another way.

Use this qualitative scorecard; do not calculate a numeric average:

| Dimension | Rating (`Strong`, `Adequate`, `Weak`, `Critical`, `Unknown`) | Evidence |
|---|---|---|
| Business quality | | |
| Cash-flow visibility | | |
| Dividend coverage | | |
| Balance-sheet strength | | |
| Distribution history | | |
| Dividend growth potential | | |
| Valuation | | |
| Cyclicality | | |
| Cut risk | | |
| Portfolio fit | | |

Check these blocking gates before the verdict:

- recurring uncovered distribution;
- critical debt or refinancing risk;
- structural business deterioration;
- insufficient fundamental data;
- material governance or integrity concern.

A failed safety, debt, deterioration, or integrity gate overrides the scorecard and normally requires `REJECT / YIELD TRAP` (or `REDUCE` for an existing position when immediate disposal cannot be concluded from available portfolio facts). The insufficient-data gate requires `INSUFFICIENT DATA`. Do not use a score to offset a failed gate.

Return exactly one verdict:

- `CORE INCOME`
- `OPPORTUNISTIC INCOME`
- `WATCHLIST`
- `HOLD – DO NOT ADD`
- `REDUCE`
- `REJECT / YIELD TRAP`
- `INSUFFICIENT DATA`

For the verdict provide: possible portfolio role, primary reason, primary risk, entry conditions, a position-size range to study (never universally suitable), reinforcement conditions, reduction/exit criteria, monitoring indicators, and confidence. Do not give a firm personalized recommendation when portfolio, tax, or risk-tolerance information is insufficient.

## Required Report Format

Use these headings exactly once and avoid repeating the same analysis:

1. Executive summary
2. Verdict and category
3. Possible portfolio role
4. Business and source of distributed cash
5. Dividend history and calendar
6. Distribution coverage and safety
7. Balance sheet and refinancing
8. Income growth
9. Valuation and margin of safety
10. Tax and currency
11. Portfolio fit
12. Scenarios: base, adverse, severe
13. Dividend-cut risks
14. Purchase or reinforcement conditions
15. Reduction or sale conditions
16. Monitoring table
17. One-sentence conclusion
18. Sources and data quality

Save the result to `reports/{company}-income-investment-{YYYYMMDD}.md`, using a filesystem-safe company identifier. Include the scorecard and blocking-gate result in section 2, the monthly income calendar in section 11 when calculable, and source title, issuer/publisher, publication date, accessed date, reporting period, URL, and primary/secondary label in section 18.

## Release Audit

```bash
python3 tools/report_audit.py extract --report reports/{company}-income-investment-{YYYYMMDD}.md
# Verify every extracted item against reliable sources, then:
python3 tools/report_audit.py verdict --results '<verified JSON>' --report {company}-income-investment-{YYYYMMDD}.md
```

Fix failed items and repeat the audit. Clearly retain unresolved gaps and lower confidence rather than filling them with assumptions.
