"""Offline contract tests for the intake loop. No model calls, no skill edits."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "evals"))

import intake


GOOD_MD = "# 测试报告\n\n> **日期**：2026-12-18\n> **数据来源**：公司年报\n\n" + "这是一段用于测试的正文内容，包含明确的数据与来源说明。" * 40


class IntakeLoopTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self.tmp.name)
        self._old_root = intake.ROOT
        intake.ROOT = self.dir
        self.report = self.dir / "r.md"
        self.report.write_text(GOOD_MD, encoding="utf-8")
        self.manifest = self.dir / "manifest.json"
        self.proposals = self.dir / "proposals"
        self.decision = self.dir / "decision.json"
        self.decision.write_text(json.dumps({
            "decision": "HOLD",
            "skill": "earnings-review",
            "reasons": ["公开验证题正增益轮次未过半"],
            "delta": 12.3,
            "split_delta": {"dev": 21.85, "validation": 2.75},
            "round_deltas": [2.675, 21.925],
            "validation_round_deltas": [6.75, -1.25],
        }, ensure_ascii=False), encoding="utf-8")

    def tearDown(self):
        intake.ROOT = self._old_root
        self.tmp.cleanup()

    def _args(self, **over):
        a = dict(report=str(self.report), profile="deep-research", skill="investment-research",
                 role="forecast", label=None, id="t1", as_of="2026-12-18",
                 manifest=str(self.manifest), decision=str(self.decision),
                 out_dir=str(self.proposals))
        a.update(over)
        return type("A", (), a)()

    def test_register_writes_sha_and_l1(self):
        self.assertEqual(intake.register(self._args()), 0)
        m = json.loads(self.manifest.read_text(encoding="utf-8"))
        e = m["entries"][0]
        self.assertEqual(e["sha256"], hashlib.sha256(self.report.read_bytes()).hexdigest())
        self.assertEqual(e["id"], "t1")
        self.assertEqual(intake._validate(m, "intake.manifest.schema.json"), [])

    def test_register_rerun_replaces_same_id(self):
        intake.register(self._args())
        intake.register(self._args())
        m = json.loads(self.manifest.read_text(encoding="utf-8"))
        self.assertEqual(len(m["entries"]), 1)

    def test_check_detects_tamper(self):
        intake.register(self._args())
        self.report.write_text(GOOD_MD + "\n改动", encoding="utf-8")
        self.assertEqual(intake.check(self._args()), 1)

    def test_propose_hold_is_withheld(self):
        self.assertEqual(intake.propose(self._args()), 0)
        files = list(self.proposals.glob("*.json"))
        self.assertEqual(len(files), 1)
        p = json.loads(files[0].read_text(encoding="utf-8"))
        self.assertEqual(p["status"], "withheld")
        self.assertFalse(p["gate"]["auto_applied"])
        self.assertEqual(p["gate"]["approver"], "maintainer")
        self.assertEqual(intake._validate(p, "skill.proposal.schema.json"), [])

    def test_propose_review_awaits_maintainer(self):
        self.decision.write_text(json.dumps({"decision": "REVIEW", "skill": "earnings-review", "reasons": ["可提交人工复核"]}, ensure_ascii=False), encoding="utf-8")
        self.assertEqual(intake.propose(self._args()), 0)
        p = json.loads(next(self.proposals.glob("*.json")).read_text(encoding="utf-8"))
        self.assertEqual(p["status"], "awaiting_maintainer")
        self.assertFalse(p["gate"]["auto_applied"])

    def test_propose_rejects_bad_decision_schema(self):
        self.decision.write_text(json.dumps({"decision": "WHATEVER"}, ensure_ascii=False), encoding="utf-8")
        self.assertEqual(intake.propose(self._args()), 1)


if __name__ == "__main__":
    unittest.main()
