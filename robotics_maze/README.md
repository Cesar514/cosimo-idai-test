# Robotics Maze Run Guide

Run commands from repository root (`cosimi-idai-test`) unless noted.

## Setup

```bash
pixi install --manifest-path config/pixi.toml
pixi task list --manifest-path config/pixi.toml
```

Use the workspace above for the complete environment. For a Python package install, run `python -m pip install ./robotics_maze` in a virtual environment. The package includes PyBullet. Use `python -m pip install "./robotics_maze[mujoco]"` to add MuJoCo and Pillow. Run `robotics-maze --planner astar --episodes 1 --seed 7 --no-gui-setup` from outside the source tree to check the installed entry point.

The workspace provides these tasks.

- `sim`
- `benchmark`

## GUI simulation (workspace task)

Default interactive GUI run:

```bash
pixi run --manifest-path config/pixi.toml sim
```

Automation-friendly GUI run (no setup dialog, short hold):

```bash
pixi run --manifest-path config/pixi.toml sim --no-gui-setup --gui-hold-seconds 0 --episodes 1 --maze-size 9 --seed 7
```

## Headless simulation (CLI)

There is no root `sim-cli` task. Use the root wrapper directly:

```bash
pixi run --manifest-path config/pixi.toml python scripts/sim_runner.py --planner astar --episodes 3 --maze-size 15 --seed 42 --no-gui-setup --physics-backend auto
```

## Backend selection

PyBullet (headless):

```bash
pixi run --manifest-path config/pixi.toml python scripts/sim_runner.py --planner astar --episodes 1 --maze-size 9 --seed 7 --no-gui-setup --physics-backend pybullet
```

MuJoCo (headless):

```bash
pixi run --manifest-path config/pixi.toml python scripts/sim_runner.py --planner astar --episodes 1 --maze-size 9 --seed 7 --no-gui-setup --physics-backend mujoco
```

PyBullet GUI:

```bash
pixi run --manifest-path config/pixi.toml sim --no-gui-setup --physics-backend pybullet --gui-hold-seconds 0 --episodes 1 --maze-size 9 --seed 7
```

Note: in this project, MuJoCo runs headless; GUI visualization is provided by PyBullet.

## Benchmarking

The default task writes to `robotics_maze/results/runs/default/`. Use a new output directory to retain each run. See the [benchmark records](results/README.md) for the paper data.

```bash
pixi run --manifest-path config/pixi.toml benchmark
```

Run benchmark with explicit overrides:

```bash
pixi run --manifest-path config/pixi.toml benchmark --mazes 1 --width 9 --height 9 --seed 7 --algorithm backtracker --output-dir robotics_maze/results/runs/small
```

## URDF selection

Use built-in `pybullet_data` URDF:

```bash
pixi run --manifest-path config/pixi.toml python scripts/sim_runner.py --planner astar --episodes 1 --maze-size 15 --seed 42 --gui --physics-backend pybullet --robot-urdf r2d2.urdf
```

Use downloaded external URDF:

```bash
./robotics_maze/scripts/fetch_urdfs.sh turtlebot3
pixi run --manifest-path config/pixi.toml python scripts/sim_runner.py --planner astar --episodes 1 --maze-size 15 --seed 42 --gui --physics-backend pybullet --robot-urdf robotics_maze/urdfs/external/turtlebot3/turtlebot3_description/urdf/turtlebot3_burger.urdf
```

If a provided URDF is invalid or missing, runtime logs a warning and falls back to the default robot.

## Argument passing note

When adding extra flags to workspace Pixi tasks, append them directly (for example, `pixi run --manifest-path config/pixi.toml sim --episodes 1 ...`).
