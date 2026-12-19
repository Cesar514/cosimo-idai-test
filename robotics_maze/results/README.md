# Benchmark Outputs

| Dataset | Workload | Records |
|---|---|---|
| Paper, 27 February 2026 | 50 backtracker mazes, 15 by 15 | [CSV](paper-20260227/benchmark_results.csv) and [summary](paper-20260227/benchmark_summary.md) |
| Windows reproduction, 19 December 2026 | Same 600 planner and maze pairs | [CSV](reproduction-20261219/benchmark_results.csv) and [summary](reproduction-20261219/benchmark_summary.md) |
| Small example | One 9 by 9 maze | [CSV](benchmark_results.csv) and [summary](benchmark_summary.md) |

The paper CSV comes from Git commit `7d8b28a`. Its SHA-256 matches the [figure manifest](../../paper/ieee_tro_robotics_maze/coordination/figure_manifest.csv), `aad1a3e07fdb0b3921e60f0b8e59ba60d6ea98484ad019fd8191f0acb98f9a30`.

All 600 trials succeeded in both runs. Every field except solve time matched. Weighted A* ranked first in both, averaging 0.35 ms in February and 0.27 ms in December. Each run timed each pair once. The difference cannot establish a speedup across machines. Theta* allows any-angle motion, which affects comparisons with cardinal-grid path lengths.

The recovered trials reproduce all 12 rows of the [main table](../../paper/ieee_tro_robotics_maze/tables/main_results_table.tex) to displayed precision and the 11 paired median differences and slower counts in the [comparison data](../../paper/ieee_tro_robotics_maze/coordination/inferential_runtime_comparison.csv). The four benchmark figures use the February data. The reproduction did not recompute the bootstrap intervals.

## Default benchmark contract

- Defaults: `--mazes 50 --width 15 --height 15 --seed 7 --algorithm backtracker`.
- Default planner run (when `--planner` is not provided and `--no-alt` is not set) requires this fixed set:
  - `astar`, `dijkstra`, `greedy_best_first`
  - `r1_weighted_astar`, `r2_bidirectional_astar`, `r3_theta_star`, `r4_idastar`, `r5_jump_point_search`, `r6_lpa_star`, `r7_beam_search`, `r8_fringe_search`, `r9_bidirectional_bfs`
- If that full default set is not discoverable, the CLI errors and asks for explicit `--planner` selection.
- `--no-alt` restricts discovery to baseline planners in `src/planners.py`.

## Run

```bash
python robotics_maze/src/benchmark.py --output-dir robotics_maze/results/runs/example
```

Choose a fresh output directory for each run. The direct Python command without `--output-dir` overwrites the small example. Use repeated `--planner <name>` flags to run an explicit subset.

## Output files

- `benchmark_results.csv`: One row per `(planner, maze)` trial.
- `benchmark_summary.md` includes a ranked comparison. New summaries record Python, platform, processor, median, sample standard deviation and interpolated 95th percentile across all attempts.

### `benchmark_results.csv` columns

`planner, maze_index, maze_seed, width, height, algorithm, success, solve_time_ms, path_length, expansions, error`

### Ranking policy (`benchmark_summary.md`)

- Primary sort: success rate (descending).
- Tie-breakers: comparable solve time (ascending), mean expansions (ascending), mean solve time (ascending), planner name (ascending).
- Comparable metrics use the shared-success set (mazes solved by every planner); comparable solve time falls back to mean solve time if needed.
