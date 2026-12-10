import os
from pathlib import Path
from .config import load, save

def _index(entries, target):
    if target.isdigit():
        n = int(target)
        return n - 1 if 1 <= n <= len(entries) else None
    return next((i for i, x in enumerate(entries) if x["name"].casefold() == target.casefold()), None)

def resolve(target):
    entries = load(); i = _index(entries, target)
    if i is None: raise ValueError(f"Запись «{target}» не найдена. Используйте tp --list.")
    p = Path(entries[i]["path"]).expanduser()
    if not p.is_dir(): raise ValueError(f"Директория больше не существует: {p}")
    return str(p.resolve())

def add(name, directory=None):
    name = name.strip()
    if not name: raise ValueError("Название не может быть пустым.")
    entries = load()
    if any(x["name"].casefold() == name.casefold() for x in entries):
        raise ValueError(f"Запись «{name}» уже существует.")
    p = Path(directory or os.environ.get("TP_CWD") or Path.cwd()).expanduser().resolve()
    if not p.is_dir(): raise ValueError(f"Директория не существует: {p}")
    item = {"name": name, "path": str(p)}
    entries.append(item); save(entries)
    return item

def delete(target):
    entries = load(); i = _index(entries, target)
    if i is None: raise ValueError(f"Запись «{target}» не найдена.")
    item = entries.pop(i); save(entries)
    return item

def list_entries():
    return load()
