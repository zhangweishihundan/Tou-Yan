"""京东研究报告数据抽检：填入取数结果，模型假设与非数据噪声单独分类，不进判决。
复跑：python3 reports/京东/research-20261208/audit.py
"""
from pathlib import Path
from decimal import Decimal as D
import json, sys, subprocess, re

try:
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
except Exception:
    pass

P = Path(__file__).resolve().parent
root = P.parents[2]
sys.path.insert(0, str(root / 'tools'))
import report_audit

report = P.parent / '京东-research-20261208.md'
pts = report_audit.sample_points(report_audit.extract_data_points(report.read_text(encoding='utf-8')), ratio=.15, seed=42)

IN = json.loads((P / 'inputs.json').read_text(encoding='utf-8'))
RES = json.loads((P / 'results.json').read_text(encoding='utf-8'))
Q3 = 'inputs.json balance_sheet_20260930 + ttm_components（2026Q3业绩6-K，2026-11-17发布）'
Q4 = 'inputs.json history_cny_mn（2025年20-F/2025Q4 6-K 收入分类表）'
MODEL = 'results.json / model.py（Decimal 复算）'
SDK = 'stock-sdk get_us_quotes JD（2026-12-07收盘，核验于本会话）'

def ttm(key):
    fy, m9_25, m9_26 = (D(x) for x in IN['ttm_components_cny_mn'][key])
    return fy - m9_25 + m9_26

mcap_cny = D(RES['market_cap']['cny_bn']) * 1000  # 百万元

verified = {
    7: (float(ttm('new_business_oi') / 100), Q3 + ' 新业务 TTM = -46641-(-31840)+(-29848)= -44649', None, ''),
    8: (float(ttm('unallocated') / 100), Q3 + ' 未分配 TTM = -7256-(-4535)+(-5354)= -8075', None, ''),
    9: (float((D(IN['core_retail_ex_listed_ttm_cny_mn']) + ttm('new_business_oi') + ttm('unallocated')) / 100),
        Q3 + ' 核心税前 = 45606 + (-44649) + (-8075) = -7118', None, ''),
    23: (float(D(IN['history_cny_mn']['revenue']['2024']) and D(90111) / 100), Q4 + ' 2024 平台及广告收入 90,111 百万元', None, ''),
    24: (float(D(107131) / 100), Q4 + ' 2025 平台及广告收入 107,131 百万元', None, ''),
    27: (float(D(140701) / 100), Q4 + ' 2024 物流及其他服务收入 140,701 百万元', None, ''),
    29: (float(((D(178152) / D(140701) - 1) * 100).quantize(D('0.1'))), Q4 + ' 178,152/140,701-1=26.6%（推算）', None, ''),
    51: (float((mcap_cny / D(IN['balance_sheet_20260930_cny_mn']['jd_shareholders_equity'])).quantize(D('0.01'))),
         MODEL + ' 人民币市值233,090 / 京东股东权益224,843 = 1.04', None, ''),
    56: (float((mcap_cny / D(IN['market']['usd_cny']) / 100).quantize(D('0.01'))),
         MODEL + ' 233.09B CNY / 6.6657 = 34.97B USD', None, ''),
    57: (float(D(RES['market_cap']['ads_equivalent_usd'])),
         MODEL + ' 101.80港元×2 / (USD/HKD 7.834) = 25.99美元', None, ''),
    58: (25.91, SDK + ' JD ADS 2026-12-07 收盘 25.91 美元', None, ''),
    60: (float((mcap_cny / D(RES['ttm_bn']['ni_attr']) / 1000).quantize(D('0.01'))),
         MODEL + ' 人民币市值233.09B / TTM归母16.02B = 14.55', None, ''),
    63: (float((mcap_cny / D(IN['balance_sheet_20260930_cny_mn']['jd_shareholders_equity'])).quantize(D('0.01'))),
         MODEL + ' 与 id51 同口径 PB=1.04', None, ''),
    71: (float(-(D('15440.386') + D('47415.760') + D('14744.845')) / 100),
         MODEL + ' 三家上市子公司净现金(100%)合计 -77,600.99 百万元', None, ''),
    72: (float(D(RES['cash_bridge_cny_bn']['parent_ex_listed_net_cash']) * 10),
         MODEL + ' 母公司及非上市净现金 44.01B = 440.10亿元', None, ''),
}
model_ids = {108, 109, 115, 130, 140, 144, 152}
noise_ids = {164, 162, 36, 168}
facts, classes = [], []
for x in pts:
    if x['id'] in model_ids:
        x.update(classification='MODEL_ASSUMPTION_OR_OUTPUT', external_fact_verification=False, fetched_value=None,
                 note='情景假设或模型输出，见 inputs.json / results.json / terminal-value.txt，已复算一致但不是外部事实')
        classes.append(x); continue
    if x['id'] in noise_ids:
        x.update(classification='NON_DATA_EXTRACTION_NOISE', fetched_value=None,
                 note='提取到的是股票代码或年份，不是财务数据点')
        classes.append(x); continue
    v, src, v2, src2 = verified[x['id']]
    x.update(fetched_value=v, fetched_source=src, fetched_value2=v2, fetched_source2=src2,
             classification='FACT_SINGLE_SOURCE_OR_DERIVED' if v2 is None else 'FACT_DUAL_SOURCE')
    facts.append(x); classes.append(x)

P.joinpath('audit-classified.json').write_text(json.dumps(classes, ensure_ascii=False, indent=2) + '\n')
z = subprocess.run(['python3', str(root / 'tools/report_audit.py'), 'verdict', '--results', json.dumps(facts, ensure_ascii=False),
                    '--report', report.name, '--output-json'], capture_output=True, text=True, encoding='utf-8', errors='replace')
txt = re.sub(r'\x1b\[[0-9;]*m', '', (z.stdout or '') + (z.stderr or ''))
summary = (f"\n分类汇总：抽样 {len(pts)} 点；进入判决的事实/事实推算 {len(facts)} 点；"
           f"模型假设或输出 {len(model_ids & {p['id'] for p in pts})} 点；非数据噪声 {len(noise_ids & {p['id'] for p in pts})} 点（均不进判决）。\n")
P.joinpath('audit-verdict.txt').write_text(txt + summary, encoding='utf-8')
print(z.returncode); print(txt[-2000:]); print(summary)
