#!/usr/bin/env python3
"""Temporary CI diagnostic: print first difference between stored and regenerated index."""
import sys, os, json, importlib.util

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
spec = importlib.util.spec_from_file_location("ri", os.path.join(ROOT, "tools", "reports_index.py"))
ri = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ri)

cfg = ri.load_config()
gi = ri.git_dates()
items, unknown, excluded = ri.collect(cfg, gi)
payload = (json.dumps(
    {"count": len(items), "published": len(ri.published(items)),
     "drafts": len(items) - len(ri.published(items)), "reports": items},
    ensure_ascii=False, indent=2) + "\n")
readme = ri.render(items, cfg, gi[1])
root_old, root_new = ri.update_root_readme(items)

print("GITDATES", len(gi[0]), "FIRSTTS", len(gi[1]), "ITEMS", len(items))
print("UNKNOWN", [ascii(x) for x in unknown[:8]])
for path, new in [
    (os.path.join(ROOT, "reports", "index.json"), payload),
    (os.path.join(ROOT, "reports", "README.md"), readme),
    (os.path.join(ROOT, "README.md"), root_new),
]:
    old = open(path, encoding="utf-8").read() if os.path.exists(path) else ""
    print("FILE", os.path.basename(path), "equal", old == new,
          "oldlen", len(old), "newlen", len(new))
    if old != new:
        n = min(len(old), len(new))
        for i in range(n):
            if old[i] != new[i]:
                print("FIRSTDIFF at", i)
                print("OLD", ascii(old[max(0, i-60):i+60]))
                print("NEW", ascii(new[max(0, i-60):i+60]))
                break
