# Tools

Main CLI:

```bash
python3 tools/os.py --help
```

Commands:

```bash
python3 tools/os.py doctor --project /path/to/project
python3 tools/os.py audit --project /path/to/project --out /path/to/project/.engineering-os/audit
python3 tools/os.py new-task --id TASK-001 --title "Fix checkout" --out .evidence
python3 tools/os.py check-evidence --pack .evidence/TASK-001
python3 tools/os.py init-schemas --root .
python3 tools/os.py validate --root .
```

The CLI uses Python standard library only.
