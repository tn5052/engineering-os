#!/usr/bin/env python3
"""Apply completed third-party audit decisions to registry.json."""

import argparse
import json
import sys
from pathlib import Path

UPDATES = {
    "anthropic-webapp-testing": {
        "source_url": "https://github.com/anthropics/skills",
        "license": "Apache-2.0",
        "status": "eval",
        "risk": "medium",
        "audit_file": "third-party/audits/anthropic-webapp-testing.md",
        "eval_cases": ["broken-checkout browser flow", "server already running", "weak assertion conflict"],
        "conflicts_with": ["performance-accessibility-gate", "test-quality-gate"],
    },
    "anthropic-frontend-design": {
        "source_url": "https://github.com/anthropics/skills",
        "license": "Apache-2.0",
        "status": "adapted",
        "risk": "low",
        "audit_file": "third-party/audits/anthropic-frontend-design.md",
        "eval_cases": ["generic landing page", "existing brand system", "keyboard broken pretty UI"],
        "conflicts_with": ["design-system-gate", "performance-accessibility-gate"],
    },
    "anthropic-skill-creator": {
        "source_url": "https://github.com/anthropics/skills",
        "license": "Apache-2.0",
        "status": "eval",
        "risk": "medium",
        "audit_file": "third-party/audits/anthropic-skill-creator.md",
        "eval_cases": ["weak trigger improvement", "overfit trigger", "eval cost budget"],
        "conflicts_with": ["create-verify-skill", "token-cost-control"],
    },
    "anthropic-mcp-builder": {
        "source_url": "https://github.com/anthropics/skills",
        "license": "Apache-2.0",
        "status": "eval",
        "risk": "medium",
        "audit_file": "third-party/audits/anthropic-mcp-builder.md",
        "eval_cases": ["read-only MCP tool", "write tool approval", "secret access blocked"],
        "conflicts_with": ["security-audit", "dependency-guard"],
    },
    "superpowers": {
        "source_url": "https://github.com/obra/superpowers",
        "license": "MIT",
        "status": "adapted",
        "risk": "medium",
        "audit_file": "third-party/audits/obra-superpowers.md",
        "eval_cases": ["planning depth", "small fix stays small", "core router conflict"],
        "conflicts_with": ["mode-router", "think-before-code", "debugging-root-cause", "test-quality-gate"],
    },
    "vercel-react-best-practices": {
        "source_url": "https://github.com/vercel-labs/agent-skills",
        "license": "MIT declared in skill frontmatter, root LICENSE caution",
        "status": "eval",
        "risk": "low",
        "audit_file": "third-party/audits/vercel-react-best-practices.md",
        "eval_cases": ["waterfall issue", "small component over-optimization", "measured budget conflict"],
        "conflicts_with": ["performance-accessibility-gate", "code-bloat-control"],
    },
    "context7": {
        "source_url": "https://github.com/upstash/context7",
        "license": "MIT client, hosted backend service",
        "status": "eval",
        "risk": "medium",
        "audit_file": "third-party/audits/context7.md",
        "eval_cases": ["installed version docs", "wrong major version", "private code query blocked"],
        "conflicts_with": ["project-doctor", "token-cost-control", "security-audit"],
    },
    "cloudflare-security-audit": {
        "source_url": "https://github.com/cloudflare/security-audit-skill",
        "license": "MIT",
        "status": "adapted",
        "risk": "medium",
        "audit_file": "third-party/audits/cloudflare-security-audit.md",
        "eval_cases": ["IDOR finding", "false positive rejection", "secret redaction"],
        "conflicts_with": ["security-audit", "existing-project-audit", "token-cost-control"],
    },
    "pstack": {
        "source_url": "https://github.com/cursor/plugins/tree/main/pstack",
        "license": "MIT",
        "status": "adapted",
        "risk": "medium",
        "audit_file": "third-party/audits/cursor-pstack.md",
        "eval_cases": ["investigation depth", "small fix stays small", "core router conflict"],
        "conflicts_with": ["mode-router", "think-before-code", "token-cost-control"],
    },
}


def update_registry(root):
    path = root / "third-party" / "registry.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    changed = []
    for item in data.get("items", []):
        update = UPDATES.get(item.get("id"))
        if not update:
            continue
        item.update(update)
        item["last_checked"] = "2026-12-28"
        changed.append(item["id"])
    path.write_text(json.dumps(data, indent=2, sort_keys=False) + "\n", encoding="utf-8")
    return changed


def main(argv=None):
    parser = argparse.ArgumentParser(description="Apply third-party audit decisions to registry.")
    parser.add_argument("--root", default=".")
    args = parser.parse_args(argv)
    changed = update_registry(Path(args.root))
    print("Registry updated: " + ", ".join(changed))
    return 0


if __name__ == "__main__":
    sys.exit(main())
