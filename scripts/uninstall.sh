#!/usr/bin/env bash
set -euo pipefail
rm -rf "${XDG_CONFIG_HOME:-$HOME/.config}/tp"
echo "Shell-файлы удалены. Удалите строки подключения из ~/.bashrc и ~/.zshrc."
echo "Пакет: python3 -m pip uninstall tp-shortcuts"
