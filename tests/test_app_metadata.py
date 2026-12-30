"""Tests for manahost About runtime metadata."""

import manahost.app as app_module
import pytest
from types import SimpleNamespace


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


@pytest.mark.parametrize("full_screen", [False, True])
def test_main_applies_full_screen_before_opening_dialog(monkeypatch, full_screen):
    import manahost.dialog as dialog_module
    import manahost.hostname_state as state_module

    calls = []

    class Application:
        def setFullScreen(self, enabled):
            calls.append(("fullscreen", enabled))

    class Dialog:
        def __init__(self, _snapshot):
            calls.append(("dialog", None))

        def run(self):
            pass

    monkeypatch.setattr(app_module.MUI.YUI, "app", lambda: Application())
    monkeypatch.setattr(app_module, "_configure_application_metadata", lambda: None)
    monkeypatch.setattr(app_module, "_configure_logging", lambda args: None)
    monkeypatch.setattr(
        state_module.HostnameStatus, "load", lambda: SimpleNamespace(source="test")
    )
    monkeypatch.setattr(dialog_module, "HostnameDialog", Dialog)
    args = ["--qt"] + (["--full-screen"] if full_screen else [])

    assert app_module.main(args) == 0
    assert calls == ([("fullscreen", True)] if full_screen else []) + [("dialog", None)]
