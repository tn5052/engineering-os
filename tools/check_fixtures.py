#!/usr/bin/env python3
"""Validate Engineering OS eval fixtures."""

import argparse
import json
import sys
from pathlib import Path

SEVERITIES = {"critical", "major", "minor"}


def parse_expected(path):
    rows = []
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line.startswith("|"):
            continue
        cells = [cell.strip() for cell in line.strip("|").split("|")]
        if len(cells) != 3 or cells[0] in {"ID", "---"}:
            continue
        rows.append({"id": cells[0], "severity": cells[1], "keywords": [item.strip() for item in cells[2].split(",") if item.strip()]})
    return rows


def validate(root):
    fixtures_dir = root / "evals" / "fixtures"
    errors = []
    fixtures = []
    if not fixtures_dir.exists():
        return {"ok": False, "fixtures": [], "errors": ["missing evals/fixtures"]}
    for fixture in sorted(path for path in fixtures_dir.iterdir() if path.is_dir()):
        fixtures.append(fixture.name)
        readme = fixture / "README.md"
        expected = fixture / "expected.md"
        if not readme.exists():
            errors.append(f"{fixture.name}: missing README.md")
        if not expected.exists():
            errors.append(f"{fixture.name}: missing expected.md")
            continue
        rows = parse_expected(expected)
        if not rows:
            errors.append(f"{fixture.name}: no expected findings")
        ids = [row["id"] for row in rows]
        if len(ids) != len(set(ids)):
            errors.append(f"{fixture.name}: duplicate expected id")
        for row in rows:
            if row["severity"] not in SEVERITIES:
                errors.append(f"{fixture.name}: bad severity for {row['id']}")
            if not row["keywords"]:
                errors.append(f"{fixture.name}: missing keywords for {row['id']}")
        sources = [path for path in fixture.iterdir() if path.is_file() and path.name not in {"README.md", "expected.md"}]
        if not sources:
            errors.append(f"{fixture.name}: no source files")
    return {"ok": not errors, "fixtures": fixtures, "errors": errors}


def main(argv=None):
    parser = argparse.ArgumentParser(description="Validate eval fixtures.")
    parser.add_argument("--root", default=".")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)
    result = validate(Path(args.root))
    if args.json:
        print(json.dumps(result, indent=2, sort_keys=True))
    elif result["ok"]:
        print("Fixtures OK: " + ", ".join(result["fixtures"]))
    else:
        print("Fixtures FAILED")
        for error in result["errors"]:
            print("- " + error)
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
