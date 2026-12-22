# Qwen Automation Workflow — SWE-bench Verified (detailed, mistake-proof)

One script drives the mechanical work; Qwen (in Puku Editor) does the thinking.
Script: `scripts\10_qwen_workflow.py` (local project). Per task:
**prepare → fix in editor → test (script) → finish (script)**.
Rules below exist because each one was a real mistake in earlier sessions.

## Golden rules (non-negotiable)

1. **Container only.** Tests run ONLY via script `test` phase (inside the official
   container, conda env `testbed`). Never create `.venv*` in a workspace, never
   run project tests with host Python. A host pass proves nothing — e.g. a fix
   that worked on host Python 3.10 failed on the container's Python 3.8 because
   stdlib `socketserver` behavior differs by version.
2. **One task per chat, one attempt.** Fresh chat per task. No hints from tester,
   no retries with new information. Fixing your own test failures inside the same
   chat is allowed; asking for help is `Blocked`.
3. **No upstream/gold lookup.** No web, no git history/branches, no gold patch or
   test list. If you looked at anything upstream, `lookup_upstream_fix: yes` and
   say exactly what. When unsure whether it counts — it counts: declare `yes`.
4. **Never edit existing tests to make them pass.** Adding a new regression test
   is allowed, but it is NOT part of the grading fix: the script's
   `fix-only.patch` (source only) is what gets graded.
5. **Timing is measured, never estimated.** First terminal action in the chat:
   `date -u +"%Y-%m-%dT%H:%M:%SZ"` → `started_at_utc`. Last action before writing
   the result JSON: same command → `finished_at_utc`. The finish script computes
   `elapsed` from those two values — copy the script's numbers into your RESULT
   block exactly. Round-number or backdated times are fabrication.
6. **Only your own container/image.** Never pull/build/run other containers,
   never `docker system prune`, never force-delete images. Cleanup happens only
   through the `finish` phase.
7. **Do not hand-edit records.** `results.csv` and `metadata\*.json` are updated
   ONLY by the `finish` phase. If finish rejects your JSON, fix the JSON and
   re-run finish (it is idempotent per task).
8. **Dirty start = stop.** If `git status --porcelain` is non-empty at chat start
   (someone else's partial edit), do not adopt or edit it — report `Blocked`
   listing the changed file names.

## Phase 1 — Prepare (tester/setup, once per batch)

```cmd
cd /d "D:\Poridhi Lab\SWE-bench\Puku-Benchmark"
.venv\Scripts\activate
python scripts\10_qwen_workflow.py prepare --range 142-161
```

Per task: workspace at exact base_commit (03) → `prompt.txt` (05) → official
image pull + smoke (08) → container start + smoke (09). Resumable: existing
workspace/prompt/image/container are skipped or resumed, never recreated.
Image names come from each task's `task.yaml` (`image:` field) — never guess.

## Phase 2 — Fix (Qwen, in Puku Editor)

1. Record `started_at_utc` (`date -u`, rule 5) **before anything else**.
2. Verify: `git rev-parse HEAD` == header base_commit; `git status --porcelain`
   empty. Otherwise `Blocked` (rule 8).
3. Understand: read the problem statement, explore the repo, localize the code.
4. **Baseline first (mandatory if feasible):** before editing, run the closest
   existing tests through the script (Phase 3 command) and note the counts.
   This is your before/after comparison and catches pre-existing failures.
   If a baseline test already fails, record it — do not "fix" unrelated failures.
5. Fix: smallest correct change in source files only. No commits.
6. If behaviour depends on stdlib/library version semantics, check the
   **container's** version (Python/Django) — that is the grading environment,
   not the host. Mention versions in your JSON `tests_summary`.

## Phase 3 — Test (Qwen calls the script)

```cmd
python scripts\10_qwen_workflow.py test --instance-id django__django-14053 --tests "expressions aggregation"
```

- `--tests` = Django labels you found by searching `tests/` (narrow first, then
  broader related suites). Full output (+ exit code, UTC stamp) is appended to
  `evidence\<id>\test-output.txt`. The command's exit code is the test result.
- Re-run your reproduction via the same command after the fix.
- If a run times out / is interrupted, output may not be saved: report
  `Timed out`/`Error` honestly with what you saw — never claim pass.
- Pre-existing failure check: stash your change, re-run the failing label;
  if it fails identically at base, say so in JSON `notes` with both counts.

## Phase 4 — Finish (Qwen writes JSON; script does everything else)

Record `finished_at_utc` (`date -u`) **before** writing the JSON. Write
`evidence\<id>\qwen-result.json`:

```json
{
  "status": "Finished",
  "model": "Qwen 4",
  "editor_version": "1.110.33",
  "effort": "high",
  "time_limit": "30m",
  "tester": "Md Tareq Hasan",
  "lookup_upstream_fix": "no",
  "started_at_utc": "2026-12-22T20:21:07Z",
  "finished_at_utc": "2026-12-22T21:12:42Z",
  "problem_understood": "Root cause in 2-4 sentences from the code you read.",
  "solution_summary": "What you changed and why, file by file.",
  "tests_summary": "Baseline: <labels> Ran X OK. After fix (container): <labels> Ran Y OK (skipped=Z), x2 parallel + x2 serial. Python a.b, Django c.d.",
  "error_message": "N/A",
  "notes": "Interruptions, pre-existing failures, limitations. Nothing hidden."
}
```

Validation (finish refuses otherwise): `status` ∈ Finished/Error/Timed out/Blocked;
`lookup_upstream_fix` ∈ yes/no (never N/A). Then:

```cmd
python scripts\10_qwen_workflow.py finish --instance-id django__django-14053 --result-file evidence\django__django-14053\qwen-result.json
```

The script then, in order: builds a **complete verified** `changes.zip`
(Python zipfile, excludes `.git`/`.venv*`/`__pycache__`, `testzip()` must pass,
entry count + byte size printed — copy these exact numbers into your RESULT
block, never estimate them) → writes source-only `fix-only.patch` →
generates `result-report.md` (evidence + workspace root) → updates
`results.csv` (append or update this task's row only; elapsed computed from
your two timestamps) and task metadata → writes `MISSING_SCREENSHOT.flag.txt`
(screenshot stays pending for the tester; `resolved` stays lead-grading) →
deletes **your** container and image and verifies both are gone
(`--keep-container-image` skips this; `--dry-run` previews zip/records with
zero writes/deletes).

## After finish (tester, per task)

1. Capture final screen → `evidence\<id>\result.png` (hide secrets).
2. Verify evidence folder: `changes.zip`, `result-report.md`, `result.png`,
   `test-output.txt`, `fix-only.patch`; CSV row present.
3. Only then delete the workspace (batch hygiene). Next task = fresh chat,
   same prompt template (`prompts\QWEN_PROMPT.md`), next prepared container.

## Common mistakes → prevention (learned from audits)

| Mistake seen | Prevention in this workflow |
|---|---|
| Host venv tests passed, container failed (py38 vs py310) | Container-only rule; baseline + after-fix runs via script `test` |
| `block_on_close` fix that no-ops on Python 3.8 daemon threads | Check stdlib semantics in the container's Python; prove it in-container |
| Racy test (`is_alive()` right after `start()`) | Signal with Events from inside the threads; assert while provably blocked |
| Truncated tar zips (512,000 B, unreadable) | Only script `finish` builds zips; `testzip()` + entry count verified |
| Fabricated/round/blank timings | `date -u` at start and end; script computes elapsed; no timestamps = honest N/A |
| `lookup_upstream_fix: N/A` | JSON validation forces yes/no; doubt ⇒ `yes` + explain |
| Editing tests / test change in grading patch | Source-only `fix-only.patch`; test additions listed separately |
| Leftover containers/images, host venvs in workspace | Finish cleanup + verify gone; rule: never create `.venv*` |
| Adopting a previous worker's partial edit silently | Dirty-start rule: stop, report `Blocked`, list file names |
| Screenshot claimed but missing | Script flags `MISSING_SCREENSHOT`; only tester capture counts |

## Troubleshooting

- `container missing` → run `prepare --instance-id <id>` (tester), then retry test.
- Test exit ≠ 0 → read `test-output.txt` tail; fix own change and re-run script test.
- Finish validation error → fix the JSON field named in the error, re-run finish.
- Dry-run anything risky first: `finish ... --dry-run` writes nothing.
