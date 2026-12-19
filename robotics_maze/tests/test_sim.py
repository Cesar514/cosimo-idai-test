import io
import sys
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
import main
import sim


class SimulationTests(unittest.TestCase):
    def run_cli(self, *args):
        output = io.StringIO()
        with redirect_stdout(output):
            code = main.main(["--no-gui-setup", "--seed", "7", "--episodes", "1",
                              "--maze-size", "9", "--planner", "astar", *args])
        return code, output.getvalue()

    def test_auto_reports_kinematic_fallback(self):
        with patch.multiple(sim, p=None, mujoco=None):
            code, output = self.run_cli()
        self.assertEqual(code, 0)
        self.assertIn("backend=kinematic", output)

    def test_engine_failure_cannot_be_a_kinematic_success(self):
        with (
            patch.multiple(sim, p=object(), pybullet_data=object(), mujoco=None),
            patch.object(sim, "PyBulletMazeSim", side_effect=RuntimeError("engine failed")),
        ):
            code, output = self.run_cli()
        self.assertEqual(code, 1)
        self.assertIn("engine failed", output)
        self.assertIn("status=fail", output)
        self.assertIn("backend=pybullet", output)

    def test_failed_mujoco_can_recover_with_pybullet(self):
        with (
            patch.multiple(sim, p=object(), pybullet_data=object(), mujoco=object()),
            patch.object(sim.MazeEpisodeSimulator, "_run_episode_with_mujoco",
                         side_effect=RuntimeError("bad model")),
            patch.object(sim, "PyBulletMazeSim") as engine,
        ):
            code, output = self.run_cli("--physics-backend", "mujoco")
        self.assertEqual(code, 0)
        self.assertIn("bad model", output)
        self.assertIn("backend=pybullet", output)
        engine.return_value.close.assert_called_once()

    def test_unknown_planner_does_not_run_a_stub(self):
        with patch.multiple(sim, p=None, mujoco=None):
            code, output = self.run_cli("--planner", "missing_planner_x")
        self.assertEqual(code, 1)
        self.assertIn("missing_planner_x", output)
