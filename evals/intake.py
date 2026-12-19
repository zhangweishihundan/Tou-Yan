"""Thin orchestration entry for the intake → L1 → decision → proposal loop.

Reuses checks_l1 and the existing rsi decision files. Never edits skills/*.md,
never rewrites evals/calibration/manifest.json, never calls a model.
"""
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import sys
from pathlib import Path

import checks_l1

ROOT = Path(__file__).resolve().parents[1]
CONTRACTS = ROOT / "evals" / "contracts"
DEFAULT_MANIFEST = ROOT / "evals" / "intake" / "manifest.json"
DEFAULT_PROPOSALS = ROOT / "evals" / "proposals"

PROFILES = ("deep-research", "earnings", "checklist", "wechat")
ROLES = ("calibration_good", "calibration_bad", "forecast")
DECISIONS = ("PLAN", "REVIEW", "HOLD", "BLOCK", "INVALID")


def _load_schema(name: str) -> dict:
    return json.loads((CONTRACTS / name).read_text(encoding="utf-8"))


def _validate(doc: dict, schema_name: str) -> list[str]:
    """Return a list of validation errors (empty means valid)."""
    try:
        import jsonschema
    except ImportError:  # pragma: no cover - jsonschema is present on this host
        return ["jsonschema 未安装，跳过契约校验"]
    validator = jsonschema.Draft7Validator(_load_schema(schema_name))
    return [f"{'/'.join(map(str, e.absolute_path)) or '<root>'}: {e.message}" for e in validator.iter_errors(doc)]


def _sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def _read_manifest(path: Path) -> dict:
    if not path.exists():
        return {"version": "1.0", "entries": []}
    return json.loads(path.read_text(encoding="utf-8"))


def _write_manifest(path: Path, manifest: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def register(args) -> int:
    report = Path(args.report)
    if not report.is_absolute():
        report = ROOT / report
    if not report.exists():
        print(f"FAIL 报告不存在：{report}")
        return 1
    try:
        rel = report.resolve().relative_to(ROOT.resolve()).as_posix()
    except ValueError:
        print(f"FAIL 报告不在仓库内：{report}")
        return 1
    text = report.read_text(encoding="utf-8")
    l1 = checks_l1.run_l1_checks(text, args.profile, report_path=report, repo_root=ROOT)
    failed = [k for k, v in l1["checks"].items() if v.get("status") != "PASS"]
    entry = {
        "id": args.id or f"{args.profile}-{report.stem}",
        "report": rel,
        "sha256": _sha256(report),
        "profile": args.profile,
        "skill": args.skill,
        "as_of": args.as_of or dt.date.today().isoformat(),
        "role": args.role,
        "char_count": len(text.strip()),
        "l1": {
            "checks": {k: v.get("status") for k, v in l1["checks"].items()},
            "failed": failed,
            "signals": l1["signals"],
        },
        "registered_at": dt.datetime.now().isoformat(timespec="seconds"),
    }
    if args.label:
        entry["label"] = args.label
    manifest = _read_manifest(Path(args.manifest))
    manifest["entries"] = [e for e in manifest["entries"] if e.get("id") != entry["id"]]
    manifest["entries"].append(entry)
    errors = _validate(manifest, "intake.manifest.schema.json")
    if errors:
        print("FAIL 契约校验：")
        for e in errors:
            print("  -", e)
        return 1
    _write_manifest(Path(args.manifest), manifest)
    print(f"OK 已登记 {entry['id']} -> {args.manifest}")
    print(f"   report={rel}")
    print(f"   sha256={entry['sha256']}")
    print(f"   l1={'PASS' if not failed else 'FAIL ' + ','.join(failed)}")
    print(f"   char_count={entry['char_count']}")
    return 0


def check(args) -> int:
    manifest_path = Path(args.manifest)
    manifest = _read_manifest(manifest_path)
    errors = _validate(manifest, "intake.manifest.schema.json")
    if errors:
        print("FAIL 契约校验：")
        for e in errors:
            print("  -", e)
        return 1
    bad = 0
    for e in manifest["entries"]:
        path = ROOT / e["report"]
        if not path.exists():
            print(f"FAIL {e['id']} 文件缺失 {e['report']}")
            bad += 1
            continue
        actual = _sha256(path)
        if actual != e["sha256"]:
            print(f"FAIL {e['id']} sha256 不匹配：登记 {e['sha256']} / 实际 {actual}")
            bad += 1
            continue
        l1_failed = e.get("l1", {}).get("failed") or []
        print(f"OK   {e['id']} {e['role']} l1={'PASS' if not l1_failed else 'FAIL ' + ','.join(l1_failed)}")
        if l1_failed:
            bad += 1
    print(f"entries={len(manifest['entries'])} bad={bad}")
    return 1 if bad else 0


def propose(args) -> int:
    decision_path = Path(args.decision)
    if not decision_path.is_absolute():
        decision_path = ROOT / decision_path
    if not decision_path.exists():
        print(f"FAIL 裁决文件不存在：{decision_path}")
        return 1
    decision = json.loads(decision_path.read_text(encoding="utf-8"))
    dec_errors = _validate(decision, "eval.decision.schema.json")
    if dec_errors:
        print("FAIL 裁决契约校验：")
        for e in dec_errors:
            print("  -", e)
        return 1
    verdict = decision["decision"]
    skill = decision.get("skill") or ""
    status = "awaiting_maintainer" if verdict == "REVIEW" else "withheld"
    proposal = {
        "proposal_id": f"{skill or 'unknown'}-{verdict.lower()}-{dt.datetime.now().strftime('%Y%m%d-%H%M%S')}",
        "created_at": dt.datetime.now().isoformat(timespec="seconds"),
        "skill": skill or "unknown",
        "source_decision": {
            "path": decision_path.resolve().relative_to(ROOT.resolve()).as_posix()
            if decision_path.resolve().is_relative_to(ROOT.resolve())
            else str(decision_path),
            "sha256": _sha256(decision_path),
            "decision": verdict,
            "reasons": decision.get("reasons", []),
            "delta": decision.get("delta"),
            "split_delta": decision.get("split_delta", {}),
        },
        "status": status,
        "change_basis": {
            "round_deltas": decision.get("round_deltas", []),
            "validation_round_deltas": decision.get("validation_round_deltas", []),
            "delta_without_best_task": decision.get("delta_without_best_task"),
            "protocol_sha256": decision.get("protocol_sha256"),
        },
        "gate": {"required": True, "approver": "maintainer", "auto_applied": False},
    }
    if status == "withheld":
        proposal["withheld_reason"] = "；".join(decision.get("reasons", [])) or f"裁决为 {verdict}"
    p_errors = _validate(proposal, "skill.proposal.schema.json")
    if p_errors:
        print("FAIL 提案契约校验：")
        for e in p_errors:
            print("  -", e)
        return 1
    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    out = out_dir / f"{proposal['proposal_id']}.json"
    out.write_text(json.dumps(proposal, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"OK 已生成提案 {out}")
    print(f"   skill={proposal['skill']} decision={verdict} status={status}")
    print(f"   auto_applied=false approver=maintainer")
    return 0


def closed_loop(args) -> int:
    rc = register(args)
    if rc:
        return rc
    rc = check(args)
    if rc:
        return rc
    return propose(args)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="投研产物登记 / 裁决 → 提案闭环（薄编排，不改技能）")
    sub = parser.add_subparsers(dest="cmd", required=True)

    for name, func, help_text in (
        ("register", register, "登记一份报告（sha256 + L1）"),
        ("check", check, "校验登记表（契约 + 文件 + sha256）"),
        ("closed-loop", closed_loop, "register → check → propose"),
    ):
        p = sub.add_parser(name, help=help_text)
        p.add_argument("--report", required=True)
        p.add_argument("--profile", required=True, choices=PROFILES)
        p.add_argument("--skill", required=True)
        p.add_argument("--role", required=True, choices=ROLES)
        p.add_argument("--label", choices=("good", "bad"))
        p.add_argument("--id")
        p.add_argument("--as-of")
        p.add_argument("--manifest", default=str(DEFAULT_MANIFEST))
        p.add_argument("--decision")
        p.add_argument("--out-dir", default=str(DEFAULT_PROPOSALS))
        p.set_defaults(func=func)

    p = sub.add_parser("propose", help="由裁决文件生成提案（不自动改技能）")
    p.add_argument("--decision", required=True)
    p.add_argument("--out-dir", default=str(DEFAULT_PROPOSALS))
    p.set_defaults(func=propose)
    return parser


def main(argv=None) -> int:
    args = build_parser().parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
