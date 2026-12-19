# Project history

Start with the [delivery summary](docs/generated/DELIVERY_SYNTHESIS.md) for what the team built, the [session timeline](robotics_maze/coordination/SESSION_TIMELINE.md) for the sequence of work, and the [prompt ledger](docs/generated/session_chat_prompt_ledger.md) for the requests behind it.

## Timeline

| Date | Work and evidence |
| --- | --- |
| 2026-02-26 | The first commit was `d28fee5`. The [session changelog](docs/CHANGELOG_SESSION.md) records the maze simulator, backend selection, presentation visuals, automation scripts and review work. |
| 2026-02-27 | Commit `7d8b28a` added the [paper](paper/ieee_tro_robotics_maze/README.md). Commits `77a4b1f` and `2233091` added skills. |
| 2026-02-28 | The team updated the [README](README.md) and configuration. The latest commit at cleanup was `b3b453e`. |
| 2026-08-12 | The Codex backup manifest records 223 tasks exported on this date. Later conversations may be absent. |
| 2026-12-12 | Moved the ignored `.codex-chats-backup` directory beside the repository. Project files went from 151.65 to 10.68 MiB including Git history. All 448 backup files matched by relative path, size and modification time. Git status was unchanged by the move. The backup still occupies 140.97 MiB on the same drive. |

## Trace a decision or result

1. Find the request in the prompt ledger and follow the [step-by-step record](docs/generated/repo_prompt_step_results_slideshow.md). Check the [event log](robotics_maze/coordination/session_event_log.csv) for individual actions.
2. Compare reported results with the [benchmark summary](robotics_maze/results/paper-20260227/benchmark_summary.md), [raw measurements](robotics_maze/results/paper-20260227/benchmark_results.csv) and [test log](robotics_maze/testing/TEST_RUN_LOG.md). For slide claims, see the [factual audit](presentation_assets/agents_factual_risk_audit.md).
3. Run these commands from the repository root. The working tree already contained edits and deletions at cleanup. Git history alone omits uncommitted work.

```powershell
git status --short
git diff HEAD --stat
git log --all --date=short --format="%ad %h %s" --reverse
git show --stat 7d8b28a
git log --follow -p -- robotics_maze/src/main.py
```

Replace the example commit or file path to inspect another change. To read a file removed locally, use `git show HEAD:path/to/file` with forward slashes.

## Read the archived chats

On 2026-12-12 the backup moved from beside the repository to `~/.Trash/cosimi-idai-test.codex-chats-backup-20261212`. All 448 files were verified after the move. Emptying this Trash folder removes the local chat archive. The project records linked above remain available independently. While the archive exists, use PowerShell to list tasks and open the first export.

```powershell
$backup = Resolve-Path "$HOME\.Trash\cosimi-idai-test.codex-chats-backup-20261212" -ErrorAction Stop
$tasks = (Get-Content -Raw -Encoding UTF8 (Join-Path $backup 'manifest.json') | ConvertFrom-Json).tasks
$tasks | Format-Table source_thread_id, name, turn_count
$id = $tasks[0].source_thread_id
Get-Content -Raw -Encoding UTF8 (Join-Path $backup "exports\$id.json") | Out-Host -Paging
```

Set `$id` to another listed thread ID to read its export. The corresponding raw events are in `threads\<id>.jsonl`. To find threads by keyword, run the following after setting `$backup`.

```powershell
Get-ChildItem (Join-Path $backup 'exports') -Filter '*.json' |
    Select-String -SimpleMatch 'benchmark' -List |
    Select-Object -ExpandProperty Filename
```

## Restore the original folder location

Reading the archive requires no restore. If a local tool expects the old location, run this from the repository root. It moves the folder back and stops if the destination exists. This restores the files only. It does not import chats into Codex.

```powershell
$source = (Resolve-Path "$HOME\.Trash\cosimi-idai-test.codex-chats-backup-20261212" -ErrorAction Stop).Path
$destination = Join-Path (Get-Location) '.codex-chats-backup'
if (Test-Path -LiteralPath $destination) { throw 'Backup destination already exists' }
[System.IO.Directory]::Move($source, $destination)
git check-ignore .codex-chats-backup/
```

Confirm Git prints the ignored folder name before staging any files.
