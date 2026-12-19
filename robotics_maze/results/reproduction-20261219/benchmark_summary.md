# Benchmark Summary

- Generated (UTC): 2026-12-19T00:01:25+00:00
- Runtime: CPython 3.11.13, Windows-10-10.0.26300-SP0
- CPU: Intel64 Family 6 Model 198 Stepping 2, GenuineIntel, 24 logical processors
- Mazes: 50
- Maze size (cells): 15x15
- Maze algorithm: backtracker
- Seed: 7
- Top planner: r1_weighted_astar
- Comparable mazes: mazes solved by every planner (shared-success set).
- Ranking policy: success rate (desc), comparable solve time (asc), mean expansions (asc), mean solve time (asc), planner name (asc).

| Rank | Planner | Success Rate | Comparable Mazes | Comparable Solve Time (ms) | Delta vs #1 (ms) | Comparable Path Length | Mean Expansions |
|---:|---|---:|---:|---:|---:|---:|---:|
| 1 | r1_weighted_astar | 100.0% (50/50) | 50 | 0.27 | +0.00 | 142.72 | 187.16 |
| 2 | r7_beam_search | 100.0% (50/50) | 50 | 0.31 | +0.05 | 142.72 | 198.36 |
| 3 | r5_jump_point_search | 100.0% (50/50) | 50 | 0.33 | +0.06 | 142.72 | 57.26 |
| 4 | greedy_best_first | 100.0% (50/50) | 50 | 0.35 | +0.08 | 142.72 | 171.96 |
| 5 | r8_fringe_search | 100.0% (50/50) | 50 | 0.39 | +0.12 | 142.72 | 190.30 |
| 6 | astar | 100.0% (50/50) | 50 | 0.40 | +0.13 | 142.72 | 189.06 |
| 7 | dijkstra | 100.0% (50/50) | 50 | 0.41 | +0.14 | 142.72 | 200.52 |
| 8 | r9_bidirectional_bfs | 100.0% (50/50) | 50 | 0.42 | +0.15 | 142.72 | 201.52 |
| 9 | r2_bidirectional_astar | 100.0% (50/50) | 50 | 0.94 | +0.68 | 142.72 | 468.02 |
| 10 | r3_theta_star | 100.0% (50/50) | 50 | 1.02 | +0.75 | 97.96 | 189.18 |
| 11 | r6_lpa_star | 100.0% (50/50) | 50 | 2.89 | +2.63 | 142.72 | 295.10 |
| 12 | r4_idastar | 100.0% (50/50) | 50 | 17.59 | +17.32 | 142.72 | 7061.34 |

## Solve times across all attempts (ms)

P95 uses linear interpolation. Sample standard deviation requires at least two trials.

| Planner | Median | Sample SD | P95 |
|---|---:|---:|---:|
| r1_weighted_astar | 0.23 | 0.15 | 0.50 |
| r7_beam_search | 0.28 | 0.19 | 0.61 |
| r5_jump_point_search | 0.28 | 0.20 | 0.63 |
| greedy_best_first | 0.28 | 0.21 | 0.67 |
| r8_fringe_search | 0.34 | 0.23 | 0.74 |
| astar | 0.33 | 0.23 | 0.79 |
| dijkstra | 0.36 | 0.27 | 0.78 |
| r9_bidirectional_bfs | 0.33 | 0.33 | 0.70 |
| r2_bidirectional_astar | 0.99 | 0.53 | 1.59 |
| r3_theta_star | 0.88 | 0.60 | 1.97 |
| r6_lpa_star | 2.60 | 1.19 | 4.69 |
| r4_idastar | 8.44 | 17.56 | 45.94 |
