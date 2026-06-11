#!/usr/bin/env bash
# Bootstrap AgentLens development environment.
# Requires: curl (for UV install) or an existing Python 3.11+ on PATH.

set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"

install_uv() {
  if command -v uv >/dev/null 2>&1; then
    echo "UV already installed: $(uv --version)"
    return
  fi
  echo "Installing UV..."
  curl -LsSf https://astral.sh/uv/install.sh | sh
  export PATH="$HOME/.local/bin:$PATH"
}

setup_with_uv() {
  install_uv
  uv python install 3.12
  uv venv --python 3.12
  source .venv/bin/activate
  uv pip install -e ".[dev]"
  echo ""
  echo "Setup complete. Activate with: source .venv/bin/activate"
  echo "Run tests with: pytest"
}

setup_with_system_python() {
  local py=""
  for candidate in python3.12 python3.11 python3; do
    if command -v "$candidate" >/dev/null 2>&1; then
      version=$("$candidate" -c 'import sys; print(f"{sys.version_info.major}.{sys.version_info.minor}")')
      major=${version%%.*}
      minor=${version##*.}
      if [ "$major" -ge 3 ] && [ "$minor" -ge 11 ]; then
        py=$candidate
        break
      fi
    fi
  done

  if [ -z "$py" ]; then
    echo "ERROR: Python 3.11+ required. Install via:"
    echo "  - UV: curl -LsSf https://astral.sh/uv/install.sh | sh && uv python install 3.12"
    echo "  - Homebrew: brew install python@3.12"
    exit 1
  fi

  "$py" -m venv .venv
  source .venv/bin/activate
  pip install --upgrade pip
  pip install -e ".[dev]"
  echo ""
  echo "Setup complete with $py. Activate with: source .venv/bin/activate"
}

if command -v uv >/dev/null 2>&1 || [ "${USE_UV:-1}" = "1" ]; then
  setup_with_uv
else
  setup_with_system_python
fi
