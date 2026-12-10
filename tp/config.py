import json, os, tempfile
from pathlib import Path

def config_dir():
    if os.name == "nt":
        return Path(os.environ.get("APPDATA", Path.home() / "AppData/Roaming")) / "tp"
    return Path(os.environ.get("XDG_CONFIG_HOME", Path.home() / ".config")) / "tp"

def config_file():
    return config_dir() / "config.json"

def load():
    p = config_file()
    if not p.exists(): return []
    try:
        data = json.loads(p.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as e:
        raise RuntimeError(f"Не удалось прочитать {p}: {e}") from e
    if not isinstance(data, list): raise RuntimeError("Некорректный формат config.json")
    return [x for x in data if isinstance(x, dict) and isinstance(x.get("name"), str) and isinstance(x.get("path"), str)]

def save(entries):
    p = config_file()
    p.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir=p.parent, prefix="config-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            json.dump(entries, f, ensure_ascii=False, indent=2)
            f.write("\n"); f.flush(); os.fsync(f.fileno())
        os.replace(tmp, p)
    except Exception:
        try: os.unlink(tmp)
        except OSError: pass
        raise
