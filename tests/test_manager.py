import pytest
from tp import config, manager

@pytest.fixture
def isolated(tmp_path, monkeypatch):
    monkeypatch.setattr(config, "config_dir", lambda: tmp_path / "cfg")
    return tmp_path

def test_add_resolve(isolated):
    folder = isolated / "folder"; folder.mkdir()
    manager.add("work", str(folder))
    assert manager.resolve("work") == str(folder.resolve())
    assert manager.resolve("1") == str(folder.resolve())

def test_duplicate_casefold(isolated):
    folder = isolated / "folder"; folder.mkdir()
    manager.add("Work", str(folder))
    with pytest.raises(ValueError): manager.add("work", str(folder))

def test_delete(isolated):
    folder = isolated / "folder"; folder.mkdir()
    manager.add("work", str(folder))
    assert manager.delete("1")["name"] == "work"
    assert manager.list_entries() == []
