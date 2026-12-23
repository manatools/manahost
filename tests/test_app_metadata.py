"""Tests for manahost About runtime metadata."""

import manahost.app as app_module


def test_runtime_about_information_includes_framework_and_backend(monkeypatch):
    monkeypatch.setattr(app_module, "_python_manatools_version", lambda: "0.99.6")
    monkeypatch.setattr(
        app_module.MUI.YUI,
        "backend_name",
        lambda: "qt",
        raising=False,
    )

    information = app_module._runtime_about_information()

    assert "<b>python-manatools:</b> 0.99.6" in information
    assert "<b>User interface backend:</b> qt" in information
