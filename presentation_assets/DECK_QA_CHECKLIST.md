# Deck QA Checklist (40 Slides)

Deck: `agents.pptx`  
Deck size baseline: `40` slides (as documented in `speaker_notes.md` on 2026-12-19)

## Pass/Fail Gates
- `Title consistency`: Every slide title matches the final outline text and casing pattern; intentional exceptions are explicitly approved.
- `Image presence`: Every slide has at least one visible, non-broken visual asset.
- `References footer`: Every slide has a footer citation band with three columns following `citation_style_spec.md`.
- `Factual-risk hotspots`: High/medium-risk claim slides are re-validated against primary sources and date-stamped.
- `Demo readiness`: Demo-critical slides have rehearsed flow, working commands, and fallback artifacts.

## Global Sign-off
- [ ] 40/40 slide titles checked against final outline.
- [ ] 40/40 slides have image(s) present and correctly positioned.
- [ ] 40/40 slides have references footer in correct format and contrast.
- [ ] All `High` factual-risk slides re-validated in the last 24 hours.
- [ ] Final QA command flow completed in sequence (no skipped gates).
- [ ] `scripts/run_repo_smoke.sh` exits `0` and prints `[smoke] PASS`.
- [ ] `link_audit_final.tsv` unresolved row count is `0`.
- [ ] Hotspot completeness check returns no reference/audit gaps.
- [ ] Full demo flow rehearsed once on target machine.
- [ ] Offline/backup path tested for every demo-critical step.

## Final QA Run Metadata
- QA owner:
- Run timestamp (local):
- Repo commit (optional):
- Result: `PASS` / `FAIL`
- Notes:

## Final QA Command Flow (Run in Order)

### Gate 1 - Structural + Coverage Smoke
- [ ] Run:
```bash
bash scripts/run_repo_smoke.sh
```
- [ ] Confirm output includes:
  - `deck_slides=40 mapped_images=40`
  - `[smoke] PASS`

### Gate 2 - In-deck Image + Reference Footer Presence
- [ ] Run:
```bash
python3 - <<'PY'
from pptx import Presentation
from pptx.enum.shapes import MSO_SHAPE_TYPE
from pptx.util import Inches

prs = Presentation("agents.pptx")
footer_threshold = prs.slide_height - Inches(0.9)
missing_images = []
missing_refs = []

for index, slide in enumerate(prs.slides, start=1):
    has_picture = any(shape.shape_type == MSO_SHAPE_TYPE.PICTURE for shape in slide.shapes)
    if not has_picture:
        missing_images.append(index)

    has_footer_refs = False
    for shape in slide.shapes:
        if not getattr(shape, "has_text_frame", False) or not shape.has_text_frame:
            continue
        if shape.top < footer_threshold:
            continue
        text = (shape.text_frame.text or "").lower()
        if "http" in text or "refs:" in text:
            has_footer_refs = True
            break
    if not has_footer_refs:
        missing_refs.append(index)

print(f"missing_images={missing_images}")
print(f"missing_reference_footers={missing_refs}")
PY
```
- [ ] Confirm:
  - `missing_images=[]`
  - `missing_reference_footers=[]`

### Gate 3 - Reference Link Audit Artifact
- [ ] Run:
```bash
awk -F '\t' 'NR==1 || $4 != "true" {print $0}' presentation_assets/link_audit_final.tsv
awk -F '\t' 'NR>1 && $4 != "true" {print $0}' presentation_assets/link_audit_final.tsv | wc -l
```
- [ ] Confirm:
  - First command prints header only.
  - Second command prints `0`.

### Gate 4 - Factual-risk Hotspot Completeness
- [ ] Run:
```bash
python3 - <<'PY'
import json
from pathlib import Path

# The archived audit includes an agenda at position 3.
hotspots = [3, 6, 9, 11, 12, 14, 32, 33, 38, 39]
refs = json.loads(Path("presentation_assets/slide_references.json").read_text(encoding="utf-8"))
audit = Path("presentation_assets/agents_factual_risk_audit.md").read_text(encoding="utf-8")

ref_issues = [(slide, len(refs.get(str(slide), []))) for slide in hotspots if len(refs.get(str(slide), [])) != 3]
missing_audit_sections = [slide for slide in hotspots if f"## Slide {slide + 1}:" not in audit]

print(f"hotspot_ref_rows_not_equal_3={ref_issues}")
print(f"hotspot_missing_audit_sections={missing_audit_sections}")
PY
```
- [ ] Confirm:
  - `hotspot_ref_rows_not_equal_3=[]`
  - `hotspot_missing_audit_sections=[]`

### Gate 5 - Manual Factual Spot-check
- [ ] Re-open slides `3, 6, 9, 11, 12, 14, 32, 33, 38, 39`.
- [ ] Confirm date-sensitive claims are "as of Feb 26, 2026" (or softened wording).
- [ ] If any edit is needed, rerun Gates 1-4 before final sign-off.

## Per-slide QA Tracker
Legend: mark `Title`, `Image`, `Refs`, and `Demo` with `[x]` when complete.

| Slide | Title | Risk | Title | Image | Refs | Demo |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | Multi-agentic Workflows | Low | [ ] | [ ] | [ ] | N/A |
| 2 | Event Details and Scope | Low | [ ] | [ ] | [ ] | N/A |
| 3 | Why 2026 Is Different | High | [ ] | [ ] | [ ] | N/A |
| 4 | What Multi-agent Workflow Means | Medium | [ ] | [ ] | [ ] | N/A |
| 5 | Reference Architecture | Medium | [ ] | [ ] | [ ] | N/A |
| 6 | Tool Landscape (As of Feb 26, 2026) | High | [ ] | [ ] | [ ] | N/A |
| 7 | Codex CLI: High-Leverage Features | Medium | [ ] | [ ] | [ ] | N/A |
| 8 | GitHub Copilot Coding Agent | Medium | [ ] | [ ] | [ ] | N/A |
| 9 | Google Jules | High | [ ] | [ ] | [ ] | N/A |
| 10 | Gemini CLI in Multi-agent Stacks | Medium | [ ] | [ ] | [ ] | N/A |
| 11 | Codex vs Gemini CLI vs Claude: Choice Matters | High | [ ] | [ ] | [ ] | N/A |
| 12 | Using GPT-5.2 Pro (Why It Helps) | High | [ ] | [ ] | [ ] | N/A |
| 13 | Planning Mode: Codex and Gemini | Medium | [ ] | [ ] | [ ] | N/A |
| 14 | Subscription Prices Snapshot (US, Feb 26, 2026) | High | [ ] | [ ] | [ ] | N/A |
| 15 | Local Models: When and Why to Use Them | Medium | [ ] | [ ] | [ ] | N/A |
| 16 | Role Split: Planner vs Implementer vs Reviewer | Low | [ ] | [ ] | [ ] | N/A |
| 17 | Codex Spawn Tree: Agents, Subagents, Max Depth | Medium | [ ] | [ ] | [ ] | N/A |
| 18 | Codex Agent Types and Why This Is Marvelous | Low | [ ] | [ ] | [ ] | N/A |
| 19 | Hardcore Orchestration Pattern | Medium | [ ] | [ ] | [ ] | N/A |
| 20 | skills.md / SKILL.md Patterns | Low | [ ] | [ ] | [ ] | N/A |
| 21 | How to Create a Skill (skill-creator Workflow) | Low | [ ] | [ ] | [ ] | N/A |
| 22 | Skill Spotlight: create-plan | Low | [ ] | [ ] | [ ] | N/A |
| 23 | Skill Spotlight: github-agents-deploy | Medium | [ ] | [ ] | [ ] | N/A |
| 24 | Skill Spotlight: openai-docs | Medium | [ ] | [ ] | [ ] | N/A |
| 25 | Skill Spotlight: suggest-improve | Low | [ ] | [ ] | [ ] | N/A |
| 26 | Skill Spotlight: playwright | Medium | [ ] | [ ] | [ ] | N/A |
| 27 | Skill Spotlight: literature-review | Low | [ ] | [ ] | [ ] | N/A |
| 28 | Skill Spotlight: scientific-report-editor | Low | [ ] | [ ] | [ ] | N/A |
| 29 | Skill Spotlight: pr-merger | Low | [ ] | [ ] | [ ] | N/A |
| 30 | AGENTS.md as Behavioral Control Plane | Medium | [ ] | [ ] | [ ] | N/A |
| 31 | MCP Basics: Why It Matters | Medium | [ ] | [ ] | [ ] | N/A |
| 32 | MCP in Practice: Trust and Safety | High | [ ] | [ ] | [ ] | N/A |
| 33 | Live Walkthrough: Blank Repo to PoC | High | [ ] | [ ] | [ ] | [ ] |
| 34 | Cesar's Real Workflow (Control Loop) | Medium | [ ] | [ ] | [ ] | [ ] |
| 35 | Debug Loop with Agents | Medium | [ ] | [ ] | [ ] | [ ] |
| 36 | Testing Workflows with Agents | Medium | [ ] | [ ] | [ ] | [ ] |
| 37 | Research and Writing Workflows | Low | [ ] | [ ] | [ ] | N/A |
| 38 | Experimental Robotics: Real World as Tools | High | [ ] | [ ] | [ ] | [ ] |
| 39 | High Risk, High Reward in Robot Agent Systems | High | [ ] | [ ] | [ ] | [ ] |
| 40 | Ralph Wiggum Technique (Actual Definition) | Medium | [ ] | [ ] | [ ] | [ ] |

## Title Consistency Checks
- Confirm each title exactly matches the final order in `speaker_notes.md`.
- Keep punctuation and casing consistent (`Title Case` default, deliberate lowercase preserved where intended).
- Explicitly approve known intentional tone/style outliers before final export.

## Image Presence Checks
- Confirm every slide has at least one visible image/icon/diagram after final alignment.
- Check for broken links, empty placeholders, pixelated exports, and accidental cropping.
- Verify image-to-claim fit (visual supports the specific claim on the slide, not generic decoration).

## References Footer Checks
- Footer appears on all slides with top divider, three equal citation columns, and readable contrast.
- Use normalized URLs and truncate with middle ellipsis only when needed.
- If a slide has fewer than three sources, leave unused column(s) blank to preserve alignment.

## Factual-risk Hotspots (Must Re-validate)
- Slides `3, 6, 9, 11, 12, 14, 32, 33, 38, 39`.
- Re-check all “as-of” claims with explicit date labels (for example `Feb 26, 2026`).
- Verify pricing/product-tier claims on slide 14 against current public pricing pages on presentation day.
- Re-verify tool capability comparisons (slides 6, 9, 11, 12) against primary vendor docs.
- Re-verify safety/governance claims (slides 32, 38, 39) against primary frameworks/papers.

## Demo Readiness Checklist
- [ ] Demo machine environment verified (`repo`, dependencies, auth, network, display scaling).
- [ ] Command/script list finalized and copied to presenter notes.
- [ ] Dry run completed without edits on slides `33-36`.
- [ ] Robotics/video assets for slides `38-39` open locally with no buffering.
- [ ] Backup plan prepared: prerecorded run, static screenshots, and narration fallback.
- [ ] Recovery checkpoints defined (where to resume if a step fails live).
