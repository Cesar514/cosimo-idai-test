from __future__ import annotations

import csv
import hashlib
import importlib.util
import math
import sys
from pathlib import Path


def _load_benchmark_module():
    benchmark_path = Path(__file__).resolve().parents[1] / "src" / "benchmark.py"
    spec = importlib.util.spec_from_file_location("robotics_benchmark", benchmark_path)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


benchmark = _load_benchmark_module()


def test_maze_generation_smoke():
    grid_a, start_a, goal_a = benchmark.generate_benchmark_maze(
        width=10, height=8, seed=123, algorithm="backtracker"
    )
    grid_b, start_b, goal_b = benchmark.generate_benchmark_maze(
        width=10, height=8, seed=123, algorithm="backtracker"
    )

    assert grid_a == grid_b
    assert start_a == start_b == (1, 1)
    assert goal_a == goal_b == (9, 11)
    assert grid_a[start_a[0]][start_a[1]] == 0
    assert grid_a[goal_a[0]][goal_a[1]] == 0


def test_astar_solvability_assumption_smoke():
    planners = {"astar": benchmark.load_available_planners(include_alt=False)["astar"]}
    trials, _ = benchmark.run_benchmark(
        planners=planners,
        maze_count=5,
        width=12,
        height=12,
        seed=0,
        algorithm="backtracker",
    )

    assert len(trials) == 5
    assert all(trial.success for trial in trials)
    assert all((trial.path_length or 0) > 0 for trial in trials)
    assert all(trial.expansions >= 0 for trial in trials)


def test_benchmark_reports_written_to_output_dir(tmp_path):
    available = benchmark.load_available_planners(include_alt=False)
    planners = {"astar": available["astar"], "dijkstra": available["dijkstra"]}
    trials, summary, csv_path, summary_path = benchmark.run_benchmark_and_write_reports(
        planners=planners,
        maze_count=3,
        width=10,
        height=10,
        seed=9,
        algorithm="backtracker",
        output_dir=tmp_path,
    )

    assert len(trials) == 6
    assert len(summary) == 2
    assert csv_path.exists()
    assert summary_path.exists()

    csv_text = csv_path.read_text(encoding="utf-8")
    md_text = summary_path.read_text(encoding="utf-8")
    assert "solve_time_ms" in csv_text
    assert "algorithm" in csv_text
    assert "success_rate" not in csv_text  # CSV is per-trial detail.
    assert "| Planner | Success Rate |" in md_text
    assert "| Planner | Median | Sample SD | P95 |" in md_text


def test_runtime_distribution_and_single_trial():
    samples = [
        benchmark.TrialResult("example", i, i, 5, 5, "prim", True, ms, 4, 6)
        for i, ms in enumerate([1.0, 2.0, 3.0])
    ]
    row = benchmark.summarize_trials(samples)[0]
    assert row["median_ms"] == 2
    assert row["stdev_ms"] == 1
    assert row["p95_ms"] == 2.9
    single = benchmark.summarize_trials(samples[:1])[0]
    assert single["p95_ms"] == 1
    assert math.isnan(single["stdev_ms"])


def test_invalid_path_and_planner_exception():
    def broken(*args):
        raise RuntimeError("planner crashed")

    trials, _ = benchmark.run_benchmark(
        planners={"broken": broken, "invalid": lambda grid, start, goal: [start, (-1, 1), goal]},
        maze_count=1,
        algorithm="prim",
    )
    assert not any(t.success for t in trials)
    assert "planner crashed" in trials[0].error
    assert "out of bounds" in trials[1].error


def test_paper_benchmark_reproduction(tmp_path):
    results = Path(__file__).resolve().parents[1] / "results"
    original = results / "paper-20260227" / "benchmark_results.csv"
    assert hashlib.sha256(original.read_bytes()).hexdigest() == (
        "aad1a3e07fdb0b3921e60f0b8e59ba60d6ea98484ad019fd8191f0acb98f9a30"
    )

    def outcomes(path):
        with path.open(encoding="utf-8", newline="") as handle:
            rows = list(csv.DictReader(handle))
        assert len(rows) == 600
        for row in rows:
            assert float(row.pop("solve_time_ms")) >= 0
        return sorted(rows, key=lambda row: (row["planner"], row["maze_index"]))

    _, _, fresh, _ = benchmark.run_benchmark_and_write_reports(output_dir=tmp_path)
    assert outcomes(fresh) == outcomes(original)
