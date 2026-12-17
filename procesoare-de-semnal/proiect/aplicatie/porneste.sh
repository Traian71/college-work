#!/usr/bin/env bash
# Văzduh: pornește serverul, simulatorul de senzori și interfața cu o singură comandă (macOS, merge și pe Linux).
#   ./porneste.sh                 totul (prima dată instalează Python 3.12 și dependențele, ~1 minut)
#   ./porneste.sh --sursa demo    cu date sintetice, fără internet
#   ./porneste.sh --help          toate opțiunile
# Scris pentru bash 3.2 (cel din macOS).
set -eu
cd "$(dirname "$0")"

if ! command -v uv >/dev/null 2>&1; then
  for d in "$HOME/.local/bin" "$HOME/.cargo/bin" /opt/homebrew/bin /usr/local/bin; do
    if [ -x "$d/uv" ]; then PATH="$d:$PATH"; export PATH; break; fi
  done
fi

if ! command -v uv >/dev/null 2>&1; then
  if command -v brew >/dev/null 2>&1; then
    echo "[văzduh] instalez uv (managerul de Python) cu Homebrew..."
    brew install uv
  else
    PY=""
    for p in python3.13 python3.12 python3.11 python3; do
      if command -v "$p" >/dev/null 2>&1 && "$p" -c 'import sys; sys.exit(sys.version_info < (3, 11))' 2>/dev/null; then
        PY="$p"; break
      fi
    done
    if [ -z "$PY" ]; then
      echo "Lipsește uv (și nu am găsit Python 3.11+). Instalează-l cu una dintre comenzi, apoi rulează din nou ./porneste.sh:"
      echo "  brew install uv                                   # dacă ai Homebrew (https://brew.sh)"
      echo "  curl -LsSf https://astral.sh/uv/install.sh | sh   # fără Homebrew"
      exit 1
    fi
    echo "[văzduh] fără uv: folosesc $PY cu un mediu virtual în .venv"
    if [ ! -x .venv/bin/python ]; then
      "$PY" -m venv .venv
      .venv/bin/python -m pip install --quiet --upgrade pip
    fi
    .venv/bin/python -m pip install --quiet -r requirements.txt
    exec .venv/bin/python porneste.py "$@"
  fi
fi

# uv citește .python-version (3.12) și uv.lock: descarcă Python-ul dacă lipsește și instalează dependențele în .venv
exec uv run --quiet python porneste.py "$@"
