#!/usr/bin/env python3
"""Backward-compatible entry point.

Real CLI lives in engineering_os.py. This file keeps old commands working:
python3 tools/os.py doctor --project .
"""

from engineering_os import main

if __name__ == "__main__":
    raise SystemExit(main())
