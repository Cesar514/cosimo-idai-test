# Robotics maze and agentic engineering demo

Generate seeded mazes, compare path planners and run a simulated robot through a route. The [presentation](agents.pptx) and [paper](paper/ieee_tro_robotics_maze/submission/ieee_tro_robotics_maze_main.pdf) document the project. See [HISTORY.md](HISTORY.md) for the development timeline and [PLAN.md](PLAN.md) for the paper plan.

## Run a first maze

From the repository root with Python 3.11, run a headless A* episode.

```sh
python scripts/sim_runner.py --no-gui-setup --planner astar --episodes 1 --maze-size 9 --seed 7
```

Check `backend=` on each episode line. The start line shows the requested preference. PyBullet provides the GUI and MuJoCo runs headless. With neither engine installed, `kinematic` counts waypoint steps without simulating physics. If an installed engine raises an error, the simulator tries the other available engine and reports failure if neither completes.

## Set up Pixi

The [workspace manifest](config/pixi.toml) targets Windows and Linux x86-64 and macOS on Intel and Apple silicon. See the [simulation guide](robotics_maze/README.md) for backend and robot model options.

```sh
pixi install --manifest-path config/pixi.toml
pixi task list --manifest-path config/pixi.toml
pixi run --manifest-path config/pixi.toml sim
```

The `sim` task opens the setup dialog with A*, a 15 by 15 maze and seed 42. The separate [robotics workspace](robotics_maze/pixi.toml) includes screenshot generation tasks.

## Compare planners

All 12 planners solved all 50 mazes in the [paper benchmark](robotics_maze/results/paper-20260227/benchmark_summary.md) and the [Windows reproduction](robotics_maze/results/reproduction-20261219/benchmark_summary.md). Every trial matched on path length and expansions. See the [data and comparison](robotics_maze/results/README.md) for the timing differences and original measurements.

The Pixi task writes to `robotics_maze/results/runs/default/`. Choose a new `--output-dir` to keep successive runs.

```sh
pixi run --manifest-path config/pixi.toml benchmark
```

This task uses the backtracker generator, 15 by 15 mazes and seed 7. Use `--algorithm prim` to change generators. Repeat `--planner` to compare specific planners, or use `--no-alt` for the baseline set. For a short Python-only comparison, run

```sh
python robotics_maze/src/benchmark.py --mazes 3 --width 9 --height 9 --seed 7 --planner astar --planner dijkstra --output-dir robotics_maze/results/runs/example
```

The reports record success, solve time, path length and expansions. The ranking compares solve times on mazes solved by every selected planner.

## Verify and rebuild

```sh
pixi run --manifest-path config/pixi.toml python -m pytest robotics_maze/tests
python scripts/validate_deck_assets.py
pixi run --manifest-path config/pixi.toml bash scripts/run_repo_smoke.sh
```

The [CI workflow](.github/workflows/checks.yml) runs the tests, deck validation and smoke checks on Windows, Linux and macOS without physics engines. The shell checks require Bash. On Windows, use Git Bash with `PYTHON_BIN=python`.

For the full screenshot regression, run `pixi run --manifest-path config/pixi.toml bash robotics_maze/testing/run_sim_tests.sh` with MuJoCo installed. Each invocation stores its log and screenshots in a new directory under `robotics_maze/testing/runs/`.

To regenerate the local paper PDF with LaTeX and latexmk, run `make -C paper/ieee_tro_robotics_maze pdf`. The [submission archive](paper/ieee_tro_robotics_maze/submission/ieee_tro_robotics_maze_source.zip) preserves an earlier snapshot.

## Project files

- [Simulation source](robotics_maze/src/), [alternative planners](robotics_maze/src/alt_planners/) and [test records](robotics_maze/testing/)
- [Deck runbook](presentation_assets/deck_runbook.md), [factual audit](presentation_assets/agents_factual_risk_audit.md) and [slide image map](presentation_assets/slide_image_map.json)
- [Paper build guide](paper/ieee_tro_robotics_maze/README.md) and [manuscript](paper/ieee_tro_robotics_maze/main.tex)
- [Session changelog](docs/CHANGELOG_SESSION.md), [prompt records](docs/prompts/), [coordination dashboard](robotics_maze/coordination/AGENT_DASHBOARD.md) and [local skills](skills/README_LOCAL_SKILLS.md)

Contact [cac214@bham.ac.uk](mailto:cac214@bham.ac.uk).
