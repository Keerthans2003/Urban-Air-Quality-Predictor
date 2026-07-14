#!/usr/bin/env bash
set -euo pipefail

PROJECT_ROOT="${1:-$(pwd)}"
source "$PROJECT_ROOT/venv/bin/activate"
cd "$PROJECT_ROOT/backend"
python run.py
