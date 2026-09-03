from __future__ import annotations

import subprocess
from pathlib import Path
from types import SimpleNamespace

from app.game_counter import count_games


def test_count_games_uses_pgn_extract_check_only_summary_mode(monkeypatch) -> None:
    captured: dict[str, object] = {}

    def fake_run(arguments, **kwargs):  # type: ignore[no-untyped-def]
        captured["arguments"] = arguments
        captured["kwargs"] = kwargs
        return SimpleNamespace(returncode=0, stdout="", stderr="2 games matched out of 2.\n")

    monkeypatch.setattr("app.game_counter.subprocess.run", fake_run)

    binary = Path(r"C:\\pgn-extract\\pgn-extract.exe")
    source = Path(r"C:\\games\\sample.pgn")
    assert count_games(binary, [source]) == 2
    assert captured["arguments"] == [
        str(binary),
        "-r",
        "--quiet",
        "--summary",
        str(source),
    ]
    assert captured["kwargs"] == {
        "cwd": str(binary.parent),
        "stdin": subprocess.DEVNULL,
        "capture_output": True,
        "text": True,
        "encoding": "utf-8",
        "errors": "replace",
        "check": False,
        "shell": False,
        "creationflags": getattr(subprocess, "CREATE_NO_WINDOW", 0),
    }
