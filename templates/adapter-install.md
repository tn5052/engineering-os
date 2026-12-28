# Template: Adapter Install

Install into a project:

```bash
python3 tools/install_adapter.py --toolkit . --project /path/to/project --agent codex
python3 tools/install_adapter.py --toolkit . --project /path/to/project --agent claude
python3 tools/install_adapter.py --toolkit . --project /path/to/project --agent cursor
python3 tools/install_adapter.py --toolkit . --project /path/to/project --agent antigravity
```

Check drift:

```bash
python3 tools/install_adapter.py --project /path/to/project --check
```

Installer refuses to overwrite changed skill files unless `--force` is used after review.
Manifest lives at `.engineering-os/adapter-manifest.json` in target project.
