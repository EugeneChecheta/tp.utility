# Подключите этот файл из ~/.bashrc
tp() {
  if [ "$#" -eq 0 ]; then ${TP_PYTHON:-python3} -m tp.cli --help; return $?; fi
  case "$1" in
    --help|-h|--list|-l|--names|-n|--add|--delete|--version|-*)
      TP_CWD="$PWD" ${TP_PYTHON:-python3} -m tp.cli "$@"; return $? ;;
    *)
      local dest
      dest="$(TP_CWD="$PWD" ${TP_PYTHON:-python3} -m tp.cli --resolve "$*")" || return $?
      cd -- "$dest" ;;
  esac
}
