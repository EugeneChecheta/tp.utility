from tp import config

def test_roundtrip(tmp_path, monkeypatch):
    monkeypatch.setattr(config, "config_dir", lambda: tmp_path)
    data = [{"name": "Проект", "path": str(tmp_path)}]
    config.save(data)
    assert config.load() == data
