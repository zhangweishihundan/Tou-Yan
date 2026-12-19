# -*- coding: utf-8 -*-
"""在压成单行的 raw 文本里按关键词取上下文摘录，供管理层/估值章节引用。"""
import sys, re, io, os, json
BASE = r"<repo>\01-进行中\投研\AI_Berkshire_谷歌跑通_20261218\raw"
FILES = {"def": "def14a_2026.txt", "10k": "10k_2025.txt", "10q": "10q_q3_2026.txt", "press": "q3_2026_press.txt"}

def load(k):
    with io.open(os.path.join(BASE, FILES[k]), encoding="utf-8", errors="ignore") as f:
        return f.read()

def show(k, pats, width=260, maxn=3):
    t = load(k)
    t1 = re.sub(r"[ \t]+", " ", t)
    for p in pats:
        ms = list(re.finditer(p, t1))
        print(f"\n#### [{k}] /{p}/ hits={len(ms)}")
        for m in ms[:maxn]:
            s = max(0, m.start() - width // 2); e = min(len(t1), m.end() + width)
            seg = t1[s:e].replace("\n", " ")
            print(f"  @{m.start()}: …{seg}…")

if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "def"
    pats = sys.argv[2:]
    show(which, pats)
