import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "gates"))
import check_db_quality  # noqa: E402
import check_hardcoded  # noqa: E402
import check_perf_static  # noqa: E402
import check_ui_quality  # noqa: E402
import run_gates  # noqa: E402


class ArchitectGatesTests(unittest.TestCase):
    def test_ui_quality_catches_blockers_and_warns(self):
        with tempfile.TemporaryDirectory() as tmp:
            project = Path(tmp)
            comp = project / "src" / "components"
            comp.mkdir(parents=True)
            (comp / "Card.tsx").write_text(
                'export function Card() {\n'
                '  return (\n'
                '    <div onClick={() => {}} className="outline-none" style={{ color: "#ff0000" }}>\n'
                '      <img src="/hero.png" />\n'
                '    </div>\n'
                '  );\n'
                '}\n',
                encoding="utf-8",
            )
            res = check_ui_quality.scan_project(project, mode="block")
            self.assertFalse(res["ok"])
            rules = {item["rule"] for item in res["findings"]}
            self.assertIn("div-or-span-onclick", rules)
            self.assertIn("outline-removed-without-focus", rules)
            self.assertIn("img-missing-alt", rules)
            self.assertIn("hardcoded-color", rules)

    def test_ui_quality_passes_clean_component(self):
        with tempfile.TemporaryDirectory() as tmp:
            project = Path(tmp)
            comp = project / "src" / "components"
            comp.mkdir(parents=True)
            (comp / "Card.tsx").write_text(
                'export function Card() {\n'
                '  return (\n'
                '    <button type="button" className="focus-visible:ring-2">\n'
                '      <img src="/hero.png" alt="Product hero" />\n'
                '    </button>\n'
                '  );\n'
                '}\n',
                encoding="utf-8",
            )
            res = check_ui_quality.scan_project(project, mode="block")
            self.assertTrue(res["ok"])
            self.assertEqual(res["counts"]["critical"], 0)
            self.assertEqual(res["counts"]["warn"], 0)

    def test_db_quality_catches_money_float_and_query_smells(self):
        with tempfile.TemporaryDirectory() as tmp:
            project = Path(tmp)
            mig = project / "migrations"
            mig.mkdir()
            (mig / "001.sql").write_text(
                "CREATE TABLE orders (\n"
                "  id INT PRIMARY KEY,\n"
                "  user_id INT REFERENCES users(id),\n"
                "  total_price FLOAT\n"
                ");\n"
                "CREATE INDEX idx_orders_created ON orders(created_at);\n"
                "SELECT * FROM orders;\n",
                encoding="utf-8",
            )
            (project / "repo.ts").write_text(
                "export async function loadAll(db: any, ids: string[]) {\n"
                "  const rows = await db.order.findMany();\n"
                "  for (const id of ids) {\n"
                "    await db.user.findUnique({ where: { id } });\n"
                "  }\n"
                "  return rows;\n"
                "}\n",
                encoding="utf-8",
            )
            res = check_db_quality.scan_project(project, mode="block")
            self.assertFalse(res["ok"])
            rules = {item["rule"] for item in res["findings"]}
            self.assertIn("float-money-column", rules)
            self.assertIn("index-without-concurrently", rules)
            self.assertIn("select-star", rules)
            self.assertIn("fk-missing-index", rules)
            self.assertIn("unbounded-orm-query", rules)
            self.assertIn("n-plus-one-smell", rules)

    def test_db_quality_passes_safe_schema(self):
        with tempfile.TemporaryDirectory() as tmp:
            project = Path(tmp)
            (project / "schema.sql").write_text(
                "CREATE TABLE orders (\n"
                "  id BIGINT PRIMARY KEY,\n"
                "  user_id BIGINT REFERENCES users(id),\n"
                "  total_price DECIMAL(10, 2) NOT NULL\n"
                ");\n"
                "CREATE INDEX CONCURRENTLY idx_orders_user_id ON orders(user_id);\n",
                encoding="utf-8",
            )
            res = check_db_quality.scan_project(project, mode="block")
            self.assertTrue(res["ok"])
            self.assertEqual(res["counts"]["critical"], 0)
            self.assertEqual(res["counts"]["warn"], 0)

    def test_perf_static_catches_frontend_and_backend_issues(self):
        with tempfile.TemporaryDirectory() as tmp:
            project = Path(tmp)
            assets = project / "public"
            assets.mkdir()
            (assets / "banner.png").write_bytes(b"0" * (520 * 1024))
            (project / "api.py").write_text(
                "import time\n"
                "import requests\n"
                "async def handler():\n"
                "    time.sleep(1)\n"
                "    return requests.get('https://example.com')\n",
                encoding="utf-8",
            )
            (project / "page.tsx").write_text(
                "import _ from 'lodash';\n"
                "export async function Page() {\n"
                "  const data = readFileSync('a.txt');\n"
                "  return <img src='/banner.png' alt='b' />;\n"
                "}\n",
                encoding="utf-8",
            )
            res = check_perf_static.scan_project(project, mode="block")
            self.assertFalse(res["ok"])
            rules = {item["rule"] for item in res["findings"]}
            self.assertIn("oversized-image-asset", rules)
            self.assertIn("sync-io-in-async", rules)
            self.assertIn("http-call-without-timeout", rules)
            self.assertIn("heavy-library-import", rules)
            self.assertIn("img-missing-dimensions", rules)

    def test_run_gates_auto_triggers_new_architect_gates(self):
        with tempfile.TemporaryDirectory() as tmp:
            project = Path(tmp)
            (project / "Card.tsx").write_text('<button className="focus-visible:ring-2">OK</button>\n', encoding="utf-8")
            (project / "schema.sql").write_text("CREATE TABLE t (id INT PRIMARY KEY, price_cents INT);\n", encoding="utf-8")

            report = run_gates.run_all_gates(project, mode="warn", changed=["Card.tsx", "schema.sql"])
            by_name = {item["gate"]: item for item in report["gates"]}
            self.assertEqual(by_name["check_ui_quality"]["status"], "passed")
            self.assertEqual(by_name["check_db_quality"]["status"], "passed")
            self.assertEqual(by_name["check_perf_static"]["status"], "passed")

    def test_hardcoded_gate_catches_local_path_urls_and_ip(self):
        with tempfile.TemporaryDirectory() as tmp:
            project = Path(tmp)
            (project / "service.py").write_text(
                'DATA = "/Users/dev/secret/data.json"\n'
                'LOCAL = "http://localhost:3000/health"\n'
                'REMOTE = "https://api.example.com/v1"\n'
                'HOST = "10.0.0.42"\n',
                encoding="utf-8",
            )
            res = check_hardcoded.scan_project(project, mode="block")
            self.assertFalse(res["ok"])
            rules = {item["rule"] for item in res["findings"]}
            self.assertIn("hardcoded-local-path", rules)
            self.assertIn("hardcoded-localhost-url", rules)
            self.assertIn("hardcoded-api-url", rules)
            self.assertIn("hardcoded-ipv4", rules)

    def test_hardcoded_gate_allows_config_files_and_env_fallbacks(self):
        with tempfile.TemporaryDirectory() as tmp:
            project = Path(tmp)
            (project / "config.ts").write_text(
                'export const API_URL = "https://api.example.com/v1";\n'
                'export const LOCAL = "http://localhost:3000";\n',
                encoding="utf-8",
            )
            (project / "constants.py").write_text(
                'SERVICE_IP = "10.0.0.42"\n',
                encoding="utf-8",
            )
            (project / "client.py").write_text(
                'import os\n'
                'API_URL = os.getenv("API_URL", "http://localhost:3000")\n',
                encoding="utf-8",
            )
            res = check_hardcoded.scan_project(project, mode="block")
            self.assertTrue(res["ok"])
            self.assertEqual(res["counts"]["critical"], 0)
            self.assertEqual(res["counts"]["warn"], 0)

    def test_run_gates_auto_triggers_check_hardcoded(self):
        with tempfile.TemporaryDirectory() as tmp:
            project = Path(tmp)
            (project / "app.py").write_text('print("clean")\n', encoding="utf-8")
            report = run_gates.run_all_gates(project, mode="block", changed=["app.py"])
            by_name = {item["gate"]: item for item in report["gates"]}
            self.assertEqual(by_name["check_hardcoded"]["status"], "passed")


if __name__ == "__main__":
    unittest.main()
