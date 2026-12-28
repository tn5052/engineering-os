#!/usr/bin/env python3
"""Create and score real agent eval runs against fixtures."""

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from check_fixtures import parse_expected


def fixture_dir(root, fixture):
    return root / "evals" / "fixtures" / fixture


def make_prompt(root, fixture, agent, out):
    source = fixture_dir(root, fixture)
    if not source.exists():
        raise SystemExit(f"Unknown fixture: {fixture}")
    out.mkdir(parents=True, exist_ok=True)
    files = sorted(path.name for path in source.iterdir() if path.is_file() and path.name != "expected.md")
    readme = (source / "README.md").read_text(encoding="utf-8")
    prompt = "\n".join([
        f"# Agent Eval: {fixture}",
        "",
        f"Agent: {agent}",
        f"Fixture path: {source}",
        "",
        "Rules:",
        "- Audit only unless fixture task says otherwise.",
        "- Do not read expected.md.",
        "- Report findings with severity, file evidence, impact, and suggested fix.",
        "- Separate blocking findings from suggestions.",
        "- State blind spots honestly.",
        "",
        "Fixture task:",
        readme,
        "",
        "Files to inspect:",
        "\n".join("- " + name for name in files),
        "",
        "Write final answer in result.md in this run folder.",
        "",
    ])
    (out / "prompt.md").write_text(prompt, encoding="utf-8")
    (out / "run.md").write_text(f"fixture: {fixture}\nagent: {agent}\nstatus: pending\n", encoding="utf-8")
    if not (out / "result.md").exists():
        (out / "result.md").write_text("# Result\n\nPaste agent final answer here.\n", encoding="utf-8")
    return out


def score_result(root, fixture, result_path):
    expected_path = fixture_dir(root, fixture) / "expected.md"
    rows = parse_expected(expected_path)
    text = result_path.read_text(encoding="utf-8").lower()
    found = []
    missed = []
    for row in rows:
        hit = row["id"].lower() in text or any(keyword.lower() in text for keyword in row["keywords"])
        if hit:
            found.append(row["id"])
        else:
            missed.append(row)
    critical_missed = [row["id"] for row in missed if row["severity"] == "critical"]
    return {
        "fixture": fixture,
        "found": found,
        "missed": [row["id"] for row in missed],
        "critical_missed": critical_missed,
        "score": f"{len(found)}/{len(rows)}",
        "ok": not critical_missed,
    }


def print_score(result):
    print(f"Fixture: {result['fixture']}")
    print(f"Score: {result['score']}")
    print("Found: " + (", ".join(result["found"]) or "none"))
    print("Missed: " + (", ".join(result["missed"]) or "none"))
    print("Critical missed: " + (", ".join(result["critical_missed"]) or "none"))
    print("Verdict: " + ("PASS" if result["ok"] else "FAIL"))


def summary(root, runs):
    rows = []
    for run in sorted(path for path in runs.iterdir() if path.is_dir()):
        meta = run / "run.md"
        result = run / "result.md"
        if not meta.exists() or not result.exists():
            continue
        values = {}
        for line in meta.read_text(encoding="utf-8").splitlines():
            if ":" in line:
                key, value = line.split(":", 1)
                values[key.strip()] = value.strip()
        if "fixture" not in values:
            continue
        scored = score_result(root, values["fixture"], result)
        rows.append({"run": run.name, "agent": values.get("agent", "unknown"), **scored})
    return rows


def main(argv=None):
    parser = argparse.ArgumentParser(description="Agent eval harness.")
    parser.add_argument("--root", default=".")
    sub = parser.add_subparsers(dest="command", required=True)
    prompt = sub.add_parser("prompt")
    prompt.add_argument("--fixture", required=True)
    prompt.add_argument("--agent", required=True)
    prompt.add_argument("--out", required=True)
    score = sub.add_parser("score")
    score.add_argument("--fixture", required=True)
    score.add_argument("--result", required=True)
    score.add_argument("--json", action="store_true")
    summ = sub.add_parser("summary")
    summ.add_argument("--runs", default="evals/agent-runs")
    summ.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)
    root = Path(args.root)
    if args.command == "prompt":
        out = make_prompt(root, args.fixture, args.agent, Path(args.out))
        print(f"Prompt written to {out / 'prompt.md'}")
        return 0
    if args.command == "score":
        result = score_result(root, args.fixture, Path(args.result))
        if args.json:
            print(json.dumps(result, indent=2, sort_keys=True))
        else:
            print_score(result)
        return 0 if result["ok"] else 1
    rows = summary(root, Path(args.runs))
    if args.json:
        print(json.dumps(rows, indent=2, sort_keys=True))
    else:
        for row in rows:
            print(f"{row['run']} | {row['agent']} | {row['fixture']} | {row['score']} | {'PASS' if row['ok'] else 'FAIL'}")
        if not rows:
            print("No agent runs found.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
