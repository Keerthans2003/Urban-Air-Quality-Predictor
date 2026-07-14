#!/usr/bin/env bash
set -euo pipefail

PROJECT_ROOT="${1:-$(pwd)}"

echo "Creating virtual environment..."
python3 -m venv "$PROJECT_ROOT/venv"

echo "Activating virtual environment and installing dependencies..."
source "$PROJECT_ROOT/venv/bin/activate"
pip install -r "$PROJECT_ROOT/requirements.txt"

if [ ! -f "$PROJECT_ROOT/.env" ] && [ -f "$PROJECT_ROOT/.env.example" ]; then
  cp "$PROJECT_ROOT/.env.example" "$PROJECT_ROOT/.env"
  echo ".env created from .env.example — please edit it with DB credentials and API keys."
else
  echo ".env already exists or .env.example missing."
fi

echo "Backend setup complete. Activate the venv with: source $PROJECT_ROOT/venv/bin/activate"
