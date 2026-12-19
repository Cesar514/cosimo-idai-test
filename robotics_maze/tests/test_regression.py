from pathlib import Path
from unittest.mock import patch
import runpy
import subprocess

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "capture_regression_screenshots.py"
capture = runpy.run_path(str(SCRIPT))


def test_capture_dry_run_is_read_only(tmp_path):
    target = tmp_path / "screenshots"
    assert capture["main"](["--dry-run", "--output-dir", str(target)]) == 0
    assert not target.exists()


def test_capture_preserves_previous_run(tmp_path):
    previous = tmp_path / "fallback_sim_snapshot_1_astar.png"
    previous.write_bytes(b"previous run")
    with patch("subprocess.run") as run:
        assert capture["main"](["--output-dir", str(tmp_path)]) == 1
        run.assert_not_called()
    assert previous.read_bytes() == b"previous run"


def test_capture_rejects_corrupt_png(tmp_path):
    step = capture["CaptureStep"]("test", SCRIPT, "test_", ("image.png",), False)
    (tmp_path / "test_image.png").write_bytes(b"invalid")
    with patch("subprocess.run", return_value=subprocess.CompletedProcess([], 0)):
        ok, _ = capture["_run_step"](
            step=step, output_dir=tmp_path, require_mujoco=True, strict_expected_only=True
        )
    assert not ok
