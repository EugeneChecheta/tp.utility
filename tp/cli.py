import sys
from . import __version__
from .config import config_file, load
from .manager import add, delete, resolve

HELP = """TP — быстрые переходы между директориями

Использование:
  tp [номер|название]          Перейти в сохранённую директорию
  tp --help                    Показать справку
  tp --list, -l                Показать номера, названия и абсолютные пути
  tp --names, -n               Показать номера и названия
  tp --add НАЗВАНИЕ            Сохранить текущую директорию
  tp --delete НАЗВАНИЕ|НОМЕР   Удалить с подтверждением
  tp --delete -y НАЗВАНИЕ      Удалить без подтверждения
  tp --version                 Показать версию

Примеры:
  tp 1
  tp backend
  tp --add backend
  tp --delete backend
  tp --delete -y 2

Файл данных: {config}
"""

def main(argv=None):
    a = list(sys.argv[1:] if argv is None else argv)
    try:
        if not a or a[0] in ("--help", "-h"):
            print(HELP.format(config=config_file())); return 0
        if a[0] == "--version":
            print(f"tp {__version__}"); return 0
        if a[0] == "--resolve":
            if len(a) != 2: raise ValueError("Внутренняя ошибка аргументов.")
            print(resolve(a[1])); return 0
        if a[0] in ("--list", "-l"):
            if len(a) != 1: raise ValueError("Флаг --list не принимает аргументы.")
            entries = load()
            if not entries: print("Список пуст. Добавьте запись: tp --add НАЗВАНИЕ")
            for i, x in enumerate(entries, 1): print(f'{i}. {x["name"]} — {x["path"]}')
            return 0
        if a[0] in ("--names", "-n"):
            if len(a) != 1: raise ValueError("Флаг --names не принимает аргументы.")
            entries = load()
            if not entries: print("Список пуст.")
            for i, x in enumerate(entries, 1): print(f'{i}. {x["name"]}')
            return 0
        if a[0] == "--add":
            if len(a) < 2: raise ValueError("Укажите название: tp --add НАЗВАНИЕ")
            x = add(" ".join(a[1:])); print(f'{x["name"]} → {x["path"]}'); return 0
        if a[0] == "--delete":
            rest = a[1:]; yes = False
            if rest and rest[0] in ("-y", "--yes"): yes, rest = True, rest[1:]
            elif rest and rest[-1] in ("-y", "--yes"): yes, rest = True, rest[:-1]
            if not rest: raise ValueError("Укажите название или номер.")
            target = " ".join(rest)
            if not yes and input(f'Удалить запись «{target}»? [y/N]: ').strip().casefold() not in ("y", "yes", "д", "да"):
                print("Удаление отменено."); return 0
            x = delete(target); print(f'Удалено: {x["name"]}'); return 0
        if a[0].startswith("-"): raise ValueError(f"Неизвестный флаг {a[0]}. Используйте tp --help.")
        print(resolve(" ".join(a))); return 0
    except (ValueError, RuntimeError) as e:
        print(f"tp: ошибка: {e}", file=sys.stderr); return 1
    except KeyboardInterrupt:
        print("Операция прервана.", file=sys.stderr); return 130

if __name__ == "__main__":
    raise SystemExit(main())
