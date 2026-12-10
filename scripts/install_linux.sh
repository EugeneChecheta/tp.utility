#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)"
PYTHON="${PYTHON:-python3}"
"$PYTHON" -c 'import sys; assert sys.version_info >= (3,10)' || { echo "Нужен Python 3.10+" >&2; exit 1; }
"$PYTHON" -m pip install --user "$ROOT"
CFG="${XDG_CONFIG_HOME:-$HOME/.config}/tp"
mkdir -p "$CFG"; cp "$ROOT/shell/tp.sh" "$CFG/"; cp "$ROOT/shell/tp.zsh" "$CFG/"
B='[ -f "${XDG_CONFIG_HOME:-$HOME/.config}/tp/tp.sh" ] && source "${XDG_CONFIG_HOME:-$HOME/.config}/tp/tp.sh"'
Z='[ -f "${XDG_CONFIG_HOME:-$HOME/.config}/tp/tp.zsh" ] && source "${XDG_CONFIG_HOME:-$HOME/.config}/tp/tp.zsh"'
touch "$HOME/.bashrc" "$HOME/.zshrc"
grep -Fqx "$B" "$HOME/.bashrc" || printf '\n%s\n' "$B" >> "$HOME/.bashrc"
grep -Fqx "$Z" "$HOME/.zshrc" || printf '\n%s\n' "$Z" >> "$HOME/.zshrc"
echo "Готово. Перезапустите терминал или source ~/.bashrc / source ~/.zshrc."
