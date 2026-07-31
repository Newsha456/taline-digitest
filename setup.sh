#!/usr/bin/env bash

set -e
echo "Setting up project..."
python3 -m venv .venv
echo "Virtual environment created"
source .venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
playwright install chromium
echo "Running tests..."

pytest

echo ""
echo "Setup completed successfully"
