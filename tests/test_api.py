from pathlib import Path

from fastapi.testclient import TestClient

from app.main import create_app
from app.paths import get_app_paths

PROJECT_ROOT = Path(__file__).resolve().parents[1]
SAMPLE_GAMES = PROJECT_ROOT / "tests" / "fixtures" / "sample_games.pgn"


def test_api_starts_with_the_bundled_binary_and_saves_a_preset(tmp_path: Path) -> None:
    paths = get_app_paths(root_dir=PROJECT_ROOT, data_dir=tmp_path / "data")
    app = create_app(paths=paths)

    with TestClient(app) as client:
        health = client.get("/api/health")
        assert health.status_code == 200
        assert health.json()["binary"]["compatible"] is True
        assert health.json()["binary"]["version"] == "26-06"

        response = client.post(
            "/api/presets",
            json={"name": "Only main line", "form": {"formatting": {"variations": "mainline"}}},
        )
        assert response.status_code == 201
        assert response.json()["form"]["formatting"]["variations"] == "mainline"

        presets = client.get("/api/presets")
        assert presets.status_code == 200
        assert presets.json()["presets"][0]["name"] == "Only main line"


def test_game_count_uses_selected_input_files_without_creating_output(tmp_path: Path) -> None:
    paths = get_app_paths(root_dir=PROJECT_ROOT, data_dir=tmp_path / "data")
    app = create_app(paths=paths)
    sentinel_output = tmp_path / "should-not-exist.pgn"

    with TestClient(app) as client:
        response = client.post(
            "/api/game-count",
            json={"input_files": [str(SAMPLE_GAMES), str(SAMPLE_GAMES)]},
        )

    assert response.status_code == 200
    assert response.json() == {"game_count": 4, "input_file_count": 2}
    assert not sentinel_output.exists()


def test_game_count_rejects_a_missing_input_file(tmp_path: Path) -> None:
    paths = get_app_paths(root_dir=PROJECT_ROOT, data_dir=tmp_path / "data")
    app = create_app(paths=paths)

    with TestClient(app) as client:
        response = client.post(
            "/api/game-count",
            json={"input_files": [str(tmp_path / "missing.pgn")]},
        )

    assert response.status_code == 400
    assert "does not exist" in response.json()["detail"]


def test_validation_mode_is_not_saved_for_the_next_startup(tmp_path: Path) -> None:
    paths = get_app_paths(root_dir=PROJECT_ROOT, data_dir=tmp_path / "data")
    app = create_app(paths=paths)
    validation_form = {
        "input_files": [str(SAMPLE_GAMES)],
        "validation_only": True,
        "formatting": {},
    }

    with TestClient(app) as client:
        preview = client.post("/api/command/preview", json={"form": validation_form})
        assert preview.status_code == 200
        assert "-r" in preview.json()["argv"]

        run = client.post("/api/runs", json={"form": validation_form})
        assert run.status_code == 201

        settings = client.get("/api/settings")
        assert settings.status_code == 200
        assert settings.json()["form"]["validation_only"] is False
