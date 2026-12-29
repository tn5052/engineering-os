#!/usr/bin/env bash
set -euo pipefail

EOS_REPO="${EOS_REPO:-https://github.com/tn5052/engineering-os.git}"
EOS_BRANCH="${EOS_BRANCH:-main}"
EOS_HOME="${EOS_HOME:-$HOME/.engineering-os-toolkit}"

if ! command -v git >/dev/null 2>&1; then
  echo "Error: git is required. Please install git first." >&2
  exit 1
fi

if ! command -v python3 >/dev/null 2>&1; then
  echo "Error: python3 (3.9+) is required. Please install Python 3 first." >&2
  exit 1
fi

if [ -d "$EOS_HOME/.git" ]; then
  git -C "$EOS_HOME" pull --ff-only --quiet || true
else
  mkdir -p "$(dirname "$EOS_HOME")"
  git clone --depth 1 --branch "$EOS_BRANCH" "$EOS_REPO" "$EOS_HOME"
fi

if [ "${1:-}" = "update" ]; then
  echo "Engineering OS toolkit updated at: $EOS_HOME"
  exit 0
fi

if [ "$#" -eq 0 ]; then
  exec python3 "$EOS_HOME/tools/install_adapter.py" codex --project "$PWD"
fi

exec python3 "$EOS_HOME/tools/install_adapter.py" "$@" --project "$PWD"
