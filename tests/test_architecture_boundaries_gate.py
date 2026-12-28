import importlib.util
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location(
    "check_architecture_boundaries", ROOT / "gates" / "check_architecture_boundaries.py"
)
gate = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(gate)


def write_file(root, relative, text):
    path = Path(root) / relative
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return path


class ArchitectureBoundariesGateTests(unittest.TestCase):
    def test_alias_import_to_db_blocks(self):
        with tempfile.TemporaryDirectory() as tmp:
            write_file(tmp, "src/components/ProductCard.tsx", "import { db } from '@/lib/db/client'\n")
            config = {
                "rules": [
                    {
                        "name": "client-no-server",
                        "from": "src/components/**",
                        "forbid_imports": ["server-only", "src/lib/db/**"],
                        "reason": "Client must not import database",
                    }
                ],
                "baseline": [],
            }
            violations = gate.find_violations(Path(tmp), config)
            self.assertEqual(len(violations), 1)
            self.assertEqual(violations[0]["normalized"], "src/lib/db/client")

    def test_relative_deep_import_resolves(self):
        with tempfile.TemporaryDirectory() as tmp:
            write_file(
                tmp,
                "src/features/checkout/cart.ts",
                "import { price } from '../catalog/internal/pricing'\n",
            )
            config = {
                "rules": [
                    {
                        "name": "checkout-no-catalog-internals",
                        "from": "src/features/checkout/**",
                        "forbid_imports": ["src/features/catalog/internal/**"],
                    }
                ]
            }
            violations = gate.find_violations(Path(tmp), config)
            self.assertEqual(len(violations), 1)

    def test_public_entry_point_passes(self):
        with tempfile.TemporaryDirectory() as tmp:
            write_file(
                tmp,
                "src/features/checkout/cart.ts",
                "import { price } from '../catalog'\n",
            )
            config = {
                "rules": [
                    {
                        "name": "checkout-no-catalog-internals",
                        "from": "src/features/checkout/**",
                        "forbid_imports": ["src/features/catalog/internal/**"],
                    }
                ]
            }
            self.assertEqual(gate.find_violations(Path(tmp), config), [])

    def test_allow_from_exempts_test_files(self):
        with tempfile.TemporaryDirectory() as tmp:
            write_file(tmp, "src/cart.ts", "import { fixture } from '../tests/fixture'\n")
            write_file(tmp, "src/cart.test.ts", "import { fixture } from '../tests/fixture'\n")
            config = {
                "rules": [
                    {
                        "name": "prod-no-tests",
                        "from": "src/**",
                        "allow_from": ["src/**/*.test.*"],
                        "forbid_imports": ["tests/**"],
                    }
                ]
            }
            violations = gate.find_violations(Path(tmp), config)
            self.assertEqual(len(violations), 1)
            self.assertEqual(violations[0]["file"], "src/cart.ts")

    def test_python_import_blocks(self):
        with tempfile.TemporaryDirectory() as tmp:
            write_file(tmp, "app/domain/order.py", "from fastapi import APIRouter\n")
            config = {
                "rules": [
                    {
                        "name": "domain-no-framework",
                        "from": "app/domain/**",
                        "forbid_imports": ["fastapi", "fastapi/**"],
                    }
                ]
            }
            violations = gate.find_violations(Path(tmp), config)
            self.assertEqual(len(violations), 1)

    def test_extract_and_normalize_imports(self):
        imports = gate.extract_imports(
            "src/a.ts",
            "import x from './x'\nconst y = require('../y')\nimport('z')\n",
        )
        self.assertEqual(imports, ["./x", "../y", "z"])
        self.assertEqual(
            gate.normalize_import("src/features/checkout/cart.ts", "../catalog/index.ts"),
            "src/features/catalog",
        )
        self.assertTrue(gate.match_pattern("src/server/**", "src/server"))
        self.assertFalse(gate.match_pattern("react", "react-dom"))
        self.assertTrue(gate.match_pattern("src/**/*.test.*", "src/cart.test.ts"))
        self.assertTrue(gate.match_pattern("src/**/*.test.*", "src/features/cart.test.ts"))
        self.assertTrue(gate.match_pattern("**/*.test.*", "cart.test.ts"))
        self.assertFalse(gate.match_pattern("src/**/*.test.*", "src/cart.ts"))


if __name__ == "__main__":
    unittest.main()
