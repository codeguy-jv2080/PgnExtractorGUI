from __future__ import annotations

from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]


def test_approved_interface_cleanup_is_present() -> None:
    html = (PROJECT_ROOT / "app" / "static" / "index.html").read_text(encoding="utf-8")
    script = (PROJECT_ROOT / "app" / "static" / "app.js").read_text(encoding="utf-8")
    styles = (PROJECT_ROOT / "app" / "static" / "styles.css").read_text(encoding="utf-8")

    assert "I understand that the selected output action" not in html
    assert "Selected matched games" not in html
    assert "ECO classification uses the bundled" not in html
    assert "Runs locally on this computer." not in html
    assert "Start at input game" not in html
    assert "Process through input game" not in html
    assert "Clean and classify" not in html
    assert "backend-version" not in html
    assert "<footer" not in html
    assert ">Start at Game<" in html
    assert ">End with Game<" in html
    assert "Check PGN errors only (does not create an output file)" in html
    assert html.index('id="validation-only"') < html.index('id="output-path"')
    assert html.index("run-controls-panel") < html.index("run-panel")
    assert 'id="count-games"' in html
    assert 'id="count-games" class="secondary" type="button"' in html
    assert 'id="source-count" class="count-badge" aria-live="polite"' in html
    assert "confirm-overwrite" not in script
    assert "needsOverwriteConfirmation" not in script
    assert 'request("/api/game-count"' in script
    assert "--suppressmatched" not in script
    assert "applyForm(savedForm, { restoreValidation: false })" in script
    assert "#007BFF" in styles
