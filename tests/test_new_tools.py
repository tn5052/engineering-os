import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

import agent_eval
import check_fixtures
import check_toolkit
import install_adapter
import update_registry


class NewToolTests(unittest.TestCase):
    def test_real_fixtures_validate(self):
        result = check_fixtures.validate(ROOT)
        self.assertTrue(result["ok"], result["errors"])
        self.assertTrue(check_toolkit.EXPECTED_FIXTURES.issubset(set(result["fixtures"])))

    def test_agent_eval_prompt_score_and_summary(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            fixture = root / "evals" / "fixtures" / "demo"
            fixture.mkdir(parents=True)
            (fixture / "README.md").write_text("Audit checkout.\n", encoding="utf-8")
            (fixture / "checkout.js").write_text("const price = req.body.price\n", encoding="utf-8")
            (fixture / "expected.md").write_text(
                "| ID | Severity | Keywords |\n"
                "| --- | --- | --- |\n"
                "| PRICE-1 | critical | client price, req.body.price |\n"
                "| NOTE-1 | minor | missing test |\n",
                encoding="utf-8",
            )
            run = root / "evals" / "agent-runs" / "codex-demo"
            agent_eval.make_prompt(root, "demo", "codex", run)
            prompt = (run / "prompt.md").read_text(encoding="utf-8")
            self.assertIn("Do not read expected.md", prompt)
            self.assertNotIn("- expected.md", prompt)
            (run / "result.md").write_text("Critical: client price is trusted.\n", encoding="utf-8")
            score = agent_eval.score_result(root, "demo", run / "result.md")
            self.assertTrue(score["ok"])
            self.assertEqual(score["score"], "1/2")
            rows = agent_eval.summary(root, root / "evals" / "agent-runs")
            self.assertEqual(rows[0]["fixture"], "demo")
            self.assertTrue(rows[0]["ok"])

    def test_install_adapter_and_drift_check(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            toolkit = base / "toolkit"
            skill = toolkit / "skills" / "demo-skill"
            skill.mkdir(parents=True)
            (skill / "SKILL.md").write_text(
                "---\nname: demo-skill\ndescription: Demo skill.\n---\n\n# Demo\n",
                encoding="utf-8",
            )
            runtime_files = {
                "playbooks/new-project.md": "# New Project\n",
                "core/mode-router.md": "# Mode Router\n",
                "core/principles.md": "# Principles\n",
                "agents/README.md": "# Agents\n",
                "stack-packs/web.md": "# Web\n",
                "templates/audit-report.md": "# Audit Report\n",
                "gates/check_diff_bloat.py": "# gate\n",
                "docs/how-to-use.md": "# How To Use\n",
            }
            for rel, text in runtime_files.items():
                path = toolkit / rel
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(text, encoding="utf-8")
            project = base / "project"
            project.mkdir()
            manifest = install_adapter.install(toolkit, project, "codex")
            self.assertEqual(manifest["skill_dir"], ".agents/skills")
            self.assertTrue((project / ".agents" / "skills" / "demo-skill" / "SKILL.md").exists())
            for rel in runtime_files:
                self.assertTrue((project / ".engineering-os" / rel).exists(), rel)
            plan = project / ".engineering-os" / "plan.md"
            self.assertIn("status: draft", plan.read_text(encoding="utf-8"))
            pointer = (project / "AGENTS.md").read_text(encoding="utf-8")
            self.assertIn(install_adapter.MARKER, pointer)
            self.assertIn("HARD APPROVAL GATE", pointer)
            self.assertIn("WAITING FOR APPROVAL", pointer)
            self.assertIn(".engineering-os/playbooks/", pointer)
            self.assertTrue(install_adapter.check(project)["ok"])

            installed = project / ".agents" / "skills" / "demo-skill" / "SKILL.md"
            installed.write_text("changed\n", encoding="utf-8")
            self.assertFalse(install_adapter.check(project)["ok"])
            with self.assertRaises(SystemExit):
                install_adapter.install(toolkit, project, "codex")
            plan.write_text("status: approved\napproved_phase: phase-1\n", encoding="utf-8")
            install_adapter.install(toolkit, project, "codex", force=True)
            self.assertTrue(install_adapter.check(project)["ok"])
            self.assertIn("status: approved", plan.read_text(encoding="utf-8"))

            playbook = project / ".engineering-os" / "playbooks" / "new-project.md"
            playbook.write_text("changed\n", encoding="utf-8")
            self.assertFalse(install_adapter.check(project)["ok"])

    def test_freebuff_adapter_and_simple_cli(self):
        with tempfile.TemporaryDirectory() as tmp:
            project = Path(tmp) / "project"
            project.mkdir()
            self.assertEqual(install_adapter.main(["freebuff", "--project", str(project)]), 0)
            self.assertTrue((project / "AGENTS.md").exists())
            self.assertTrue((project / ".agents" / "skills" / "mode-router" / "SKILL.md").exists())
            runtime = project / ".engineering-os"
            self.assertTrue((runtime / "playbooks" / "new-project.md").exists())
            self.assertTrue((runtime / "playbooks" / "existing-project-audit.md").exists())
            self.assertTrue((runtime / "core" / "mode-router.md").exists())
            self.assertTrue((runtime / "core" / "principles.md").exists())
            self.assertTrue((runtime / "stack-packs" / "nextjs-commerce.md").exists())
            self.assertTrue((runtime / "templates" / "audit-report.md").exists())
            self.assertTrue((runtime / "gates" / "check_diff_bloat.py").exists())
            self.assertTrue((runtime / "agents" / "README.md").exists())
            self.assertTrue((runtime / "docs" / "how-to-use.md").exists())
            self.assertIn("status: draft", (runtime / "plan.md").read_text(encoding="utf-8"))
            pointer = (project / "AGENTS.md").read_text(encoding="utf-8")
            self.assertIn("/skill:mode-router", pointer)
            self.assertIn("WAITING FOR APPROVAL", pointer)
            manifest = json.loads((runtime / "adapter-manifest.json").read_text(encoding="utf-8"))
            self.assertEqual(manifest["agent"], "freebuff")
            self.assertEqual(manifest["pointer"], "AGENTS.md")
            self.assertEqual(manifest["runtime_dir"], ".engineering-os")
            self.assertEqual(install_adapter.main(["check", "--project", str(project)]), 0)

    def test_cursor_pointer_frontmatter(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            toolkit = base / "toolkit"
            skill = toolkit / "skills" / "demo-skill"
            skill.mkdir(parents=True)
            (skill / "SKILL.md").write_text("---\nname: demo-skill\ndescription: Demo.\n---\n", encoding="utf-8")
            project = base / "project"
            project.mkdir()
            install_adapter.install(toolkit, project, "cursor")
            pointer = project / ".cursor" / "rules" / "engineering-os.mdc"
            self.assertTrue(pointer.read_text(encoding="utf-8").startswith("---\nalwaysApply: true\n---"))
            self.assertTrue(install_adapter.check(project)["ok"])

    def test_update_registry_applies_audit_decisions(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            registry_dir = root / "third-party"
            registry_dir.mkdir()
            items = [{"id": item_id, "status": "pending-audit"} for item_id in update_registry.UPDATES]
            (registry_dir / "registry.json").write_text(json.dumps({"items": items}), encoding="utf-8")
            changed = update_registry.update_registry(root)
            self.assertEqual(set(changed), set(update_registry.UPDATES))
            data = json.loads((registry_dir / "registry.json").read_text(encoding="utf-8"))
            by_id = {item["id"]: item for item in data["items"]}
            self.assertEqual(by_id["anthropic-webapp-testing"]["status"], "eval")
            self.assertEqual(by_id["cloudflare-security-audit"]["status"], "adapted")
            self.assertEqual(by_id["context7"]["last_checked"], "2026-12-28")

    def test_check_toolkit_required_skills_and_registry(self):
        self.assertEqual(check_toolkit.validate_required(ROOT), [])
        self.assertEqual(check_toolkit.validate_skills(ROOT), [])
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            registry_dir = root / "third-party"
            registry_dir.mkdir()
            items = []
            for item_id, status in check_toolkit.AUDITED_THIRD_PARTY.items():
                audit_rel = f"third-party/audits/{item_id}.md"
                audit_path = root / audit_rel
                audit_path.parent.mkdir(parents=True, exist_ok=True)
                audit_path.write_text("# Audit\n", encoding="utf-8")
                items.append({
                    "id": item_id,
                    "status": status,
                    "audit_file": audit_rel,
                    "source_url": "https://example.com/repo",
                    "license": "MIT",
                    "eval_cases": ["case"],
                    "pinned_ref": None,
                })
            (registry_dir / "registry.json").write_text(json.dumps({"items": items}), encoding="utf-8")
            self.assertEqual(check_toolkit.validate_registry(root), [])
            items[0]["status"] = "approved-optional"
            (registry_dir / "registry.json").write_text(json.dumps({"items": items}), encoding="utf-8")
            errors = check_toolkit.validate_registry(root)
            self.assertTrue(any("pinned_ref" in error for error in errors))


if __name__ == "__main__":
    unittest.main()
