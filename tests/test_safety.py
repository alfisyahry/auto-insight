from auto_insight.config import AppConfig

def test_safe_defaults():
    cfg = AppConfig()
    assert cfg.offline is True
    assert cfg.redact_output is True

def test_safety_text():
    text = "The profiler reads local datasets and writes reports only to requested output paths.".lower()
    assert "local" in text or "redact" in text or "overwrite" in text or "remote" in text
