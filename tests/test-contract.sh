#!/usr/bin/env bash
set -euo pipefail
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
python3 "$SCRIPT_DIR/test-contract.py"
python3 "$SCRIPT_DIR/test-templates-contract.py"
python3 "$SCRIPT_DIR/test-parser-robustness.py"
