import sys
import time
from pathlib import Path

import pytest

from app.command_builder import CommandPlan, OutputTarget
from app.paths import get_app_paths
from app.run_manager import RunConflictError, RunManager


def test_runner_stages_then_replaces_confirmed_output(tmp_path: Path) -> None:
    paths = get_app_paths(root_dir=tmp_path / "install", data_dir=tmp_path / "data")
    output = tmp_path / "chosen-output.pgn"
    output.write_text("old data", encoding="utf-8")
    plan = CommandPlan(
        binary=Path(sys.executable),
        argv=[
            "-c",
            "from pathlib import Path; import sys; Path(sys.argv[1]).write_text('new data', encoding='utf-8')",
            "__PGN_EXTRACT_GUI_OUTPUT_0__",
        ],
        input_files=[],
        outputs=[OutputTarget("Matched games", output, mode="replace")],
    )
    manager = RunManager(paths)

    with pytest.raises(RunConflictError):
        manager.start(plan, confirm_overwrite=False)
    assert output.read_text(encoding="utf-8") == "old data"

    job = manager.start(plan, confirm_overwrite=True)
    deadline = time.monotonic() + 10
    while job.status in {"queued", "running", "cancelling"} and time.monotonic() < deadline:
        time.sleep(0.02)

    assert job.status == "succeeded", job.error
    assert output.read_text(encoding="utf-8") == "new data"
    assert job.outputs == [str(output)]


def test_default_create_never_replaces_an_existing_output(tmp_path: Path) -> None:
    paths = get_app_paths(root_dir=tmp_path / "install", data_dir=tmp_path / "data")
    output = tmp_path / "chosen-output.pgn"
    output.write_text("original data", encoding="utf-8")
    plan = CommandPlan(
        binary=Path(sys.executable),
        argv=[],
        input_files=[],
        outputs=[OutputTarget("Matched games", output)],
    )

    with pytest.raises(RunConflictError, match="Choose Overwrite or Append"):
        RunManager(paths).start(plan, confirm_overwrite=True)

    assert output.read_text(encoding="utf-8") == "original data"
