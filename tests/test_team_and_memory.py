import argparse
import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import engineering_os as eos  # noqa: E402


def _make_complete_pack(pack: Path, task_id: str = "TASK-001") -> None:
    pack.mkdir(parents=True, exist_ok=True)
    (pack / "task.json").write_text(
        json.dumps(
            {
                "id": task_id,
                "title": "Test task",
                "project_type": "existing",
                "playbook": "feature",
                "risk": "yellow",
                "scope": ["src/"],
                "acceptance_criteria": ["Works"],
                "status": "done",
            }
        ),
        encoding="utf-8",
    )
    (pack / "plan.md").write_text("# Plan\nDone\n", encoding="utf-8")
    (pack / "commands.log").write_text("python3 -m unittest discover -s tests -v -> OK\n", encoding="utf-8")
    (pack / "diff-summary.md").write_text("# Diff\nSmall change.\n", encoding="utf-8")
    (pack / "test-results.json").write_text(
        json.dumps({"task_id": task_id, "tests_passed": True, "commands_run": ["unittest"]}),
        encoding="utf-8",
    )
    (pack / "review.md").write_text("# Review\n\nVerdict: pass\n", encoding="utf-8")
    (pack / "residual-risks.md").write_text("# Residual Risks\n\n- None.\n", encoding="utf-8")


class TeamAndMemoryTests(unittest.TestCase):
    def test_valid_handoff_chain_passes_check_evidence(self):
        with tempfile.TemporaryDirectory() as tmp:
            pack = Path(tmp) / "TASK-001"
            _make_complete_pack(pack)
            eos.command_handoff(
                argparse.Namespace(
                    pack=str(pack),
                    phase="phase-1",
                    from_role="Implementer",
                    to_role="Independent Reviewer",
                    actor_id="agent-impl-1",
                    scope="src/app.py",
                    artifacts="diff-summary.md",
                    decisions="Reused helper",
                    open_risks="",
                    status="handed-off",
                )
            )
            eos.command_handoff(
                argparse.Namespace(
                    pack=str(pack),
                    phase="phase-1",
                    from_role="Independent Reviewer",
                    to_role="Release Agent",
                    actor_id="agent-rev-2",
                    scope="src/app.py",
                    artifacts="review.md",
                    decisions="Approved",
                    open_risks="",
                    status="completed",
                )
            )
            self.assertEqual(eos.check_evidence(pack), [])

    def test_same_actor_implementer_and_reviewer_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            pack = Path(tmp) / "TASK-002"
            _make_complete_pack(pack, task_id="TASK-002")
            eos.command_handoff(
                argparse.Namespace(
                    pack=str(pack),
                    phase="phase-1",
                    from_role="Implementer",
                    to_role="Independent Reviewer",
                    actor_id="agent-same",
                    scope="src/app.py",
                    artifacts="",
                    decisions="",
                    open_risks="",
                    status="handed-off",
                )
            )
            eos.command_handoff(
                argparse.Namespace(
                    pack=str(pack),
                    phase="phase-1",
                    from_role="Independent Reviewer",
                    to_role="Lead",
                    actor_id="agent-same",
                    scope="src/app.py",
                    artifacts="review.md",
                    decisions="Approved myself",
                    open_risks="",
                    status="completed",
                )
            )
            errors = eos.check_evidence(pack)
            self.assertTrue(any("Separation of duties violated" in err for err in errors), errors)

    def test_new_adr_and_search_memory(self):
        with tempfile.TemporaryDirectory() as tmp:
            project = Path(tmp)
            eos.command_new_adr(
                argparse.Namespace(
                    project=str(project),
                    title="Use integer minor units for money",
                    context="Float rounding broke checkout totals.",
                    decision="Store all prices as integer cents.",
                    rejected="Using FLOAT columns",
                    invariants="No float money columns",
                    tags="database,payments,money",
                    status="Accepted",
                )
            )
            eos.command_new_adr(
                argparse.Namespace(
                    project=str(project),
                    title="Server-side role checks",
                    context="Client submitted role field.",
                    decision="Ignore client role and derive from session.",
                    rejected="Hidden form field",
                    invariants="Server owns permissions",
                    tags="auth,security",
                    status="Accepted",
                )
            )
            decisions_dir = project / ".engineering-os" / "decisions"
            files = sorted(decisions_dir.glob("ADR-*.md"))
            self.assertEqual(len(files), 2)
            self.assertTrue(files[0].name.startswith("ADR-001-"))
            self.assertTrue(files[1].name.startswith("ADR-002-"))

            matches = eos.search_memory(project, "money float checkout", limit=1)
            self.assertEqual(len(matches), 1)
            self.assertEqual(matches[0]["id"], "ADR-001")


if __name__ == "__main__":
    unittest.main()
