import importlib.util
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location(
    "check_performance_budget", ROOT / "gates" / "check_performance_budget.py"
)
gate = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(gate)


def make_config(**overrides):
    config = {
        "routes": {
            "/": {"lcp_ms": 2500, "cls": 0.1, "js_kb_gzip": 200, "axe_serious": 0},
            "/checkout": {"lcp_ms": 2500, "cls": 0.1, "js_kb_gzip": 220, "axe_serious": 0},
        },
        "tolerance": {"lcp_ms": 100, "cls": 0.01, "js_kb_gzip": 5, "axe_serious": 0},
        "baseline": {},
    }
    config.update(overrides)
    return config


def make_metrics(home=None, checkout=None):
    routes = {
        "/": {"lcp_ms": 2100, "cls": 0.04, "js_kb_gzip": 164, "axe_serious": 0},
        "/checkout": {"lcp_ms": 2300, "cls": 0.03, "js_kb_gzip": 190, "axe_serious": 0},
    }
    if home is not None:
        routes["/"] = home
    if checkout is not None:
        routes["/checkout"] = checkout
    return {"routes": routes}


class PerformanceBudgetGateTests(unittest.TestCase):
    def test_within_budget_passes(self):
        failures, warnings = gate.evaluate(make_config(), make_metrics())
        self.assertEqual(failures, [])
        self.assertEqual(warnings, [])

    def test_lcp_over_budget_blocks(self):
        metrics = make_metrics(home={"lcp_ms": 3200, "cls": 0.04, "js_kb_gzip": 164, "axe_serious": 0})
        failures, _ = gate.evaluate(make_config(), metrics)
        self.assertEqual([item["key"] for item in failures], ["over-budget:/:lcp_ms"])

    def test_axe_serious_blocks(self):
        metrics = make_metrics(
            checkout={"lcp_ms": 2300, "cls": 0.03, "js_kb_gzip": 190, "axe_serious": 2}
        )
        failures, _ = gate.evaluate(make_config(), metrics)
        self.assertEqual([item["key"] for item in failures], ["over-budget:/checkout:axe_serious"])

    def test_missing_route_blocks(self):
        metrics = {"routes": {"/": {"lcp_ms": 2100, "cls": 0.04, "js_kb_gzip": 164, "axe_serious": 0}}}
        failures, _ = gate.evaluate(make_config(), metrics)
        self.assertEqual([item["key"] for item in failures], ["missing-route:/checkout"])

    def test_missing_metric_blocks(self):
        metrics = make_metrics(home={"lcp_ms": 2100, "js_kb_gzip": 164, "axe_serious": 0})
        failures, _ = gate.evaluate(make_config(), metrics)
        self.assertEqual([item["key"] for item in failures], ["missing-metric:/:cls"])

    def test_regression_beyond_tolerance_blocks(self):
        config = make_config(
            baseline={
                "/": {"lcp_ms": 2000, "cls": 0.04, "js_kb_gzip": 164, "axe_serious": 0},
                "/checkout": {"lcp_ms": 2300, "cls": 0.03, "js_kb_gzip": 190, "axe_serious": 0},
            }
        )
        metrics = make_metrics(home={"lcp_ms": 2250, "cls": 0.04, "js_kb_gzip": 164, "axe_serious": 0})
        failures, _ = gate.evaluate(config, metrics)
        self.assertEqual([item["key"] for item in failures], ["regression:/:lcp_ms"])

    def test_regression_within_tolerance_passes(self):
        config = make_config(
            baseline={
                "/": {"lcp_ms": 2050, "cls": 0.04, "js_kb_gzip": 164, "axe_serious": 0},
                "/checkout": {"lcp_ms": 2300, "cls": 0.03, "js_kb_gzip": 190, "axe_serious": 0},
            }
        )
        failures, _ = gate.evaluate(config, make_metrics())
        self.assertEqual(failures, [])

    def test_unbudgeted_route_warns_only(self):
        metrics = make_metrics()
        metrics["routes"]["/about"] = {"lcp_ms": 9000}
        failures, warnings = gate.evaluate(make_config(), metrics)
        self.assertEqual(failures, [])
        self.assertEqual([item["key"] for item in warnings], ["unbudgeted-route:/about"])


if __name__ == "__main__":
    unittest.main()
