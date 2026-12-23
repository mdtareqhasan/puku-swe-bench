# Poridhi Team Explanation — Puku Editor SWE-bench Verified Setup

_Status snapshot: 23 Dec 2026. Assignment tasks 101–200 (all Django) attempted and officially graded except #118 (see §9)._

## One-minute version

We benchmark Puku Editor on SWE-bench Verified (500 real GitHub issues). Each task
is an old Django checkout at the exact commit before its fix. The model (Qwen in
Puku Editor) gets only the issue text, must fix the code in an isolated workspace,
and prove it by running Django's own relevant tests inside the official Docker
environment for that task. Everything — workspace, prompt, Docker image, container,
evidence zip, result report and CSV row — is prepared by scripts in this folder.
Official grading (FAIL_TO_PASS / PASS_TO_PASS inside Docker) is a separate lead
step; by 23 Dec, 99 of 101–200 have official harness results (78 resolved True, 21 False; #118 grading error, empty patch).

## 1. Where everything came from

- **Dataset:** HuggingFace `princeton-nlp/SWE-bench_Verified` — 500 tasks, 12 repos
  (Django 231, SymPy 75, Sphinx 44, ...). This assignment (101–200) is all Django.
- **Harness:** GitHub `swe-bench/SWE-bench`, kept at `reference\SWE-bench\`.
- **Task specs:** `swe-bench-tasks` repo — gives each task's official Docker image name.
- **Team instructions:** `docs\Puku-Editor-Benchmarking.pdf` — one attempt per task,
  paste `prompt.txt` in a fresh chat, timing starts at Send, status is
  Finished/Error/Timed out/Blocked, evidence = screenshot + updated-project ZIP,
  lead grades independently.
- **Raw dataset privacy:** the HF dataset also contains gold patches and grading
  tests. That copy lives only in `data\raw\` (private). Inventories, metadata and
  everything the model sees contain non-sensitive fields only.

## 2. Setup that was built (everything in one folder)

`D:\Poridhi Lab\SWE-bench\Puku-Benchmark\` — scripts in `scripts\`:

1. **01_prepare_dataset.py** — downloads/validates the 500-task dataset; writes
   `data\task-inventory.csv/.json`, `repositories.*`, `dataset-summary.*`,
   500 per-task metadata files, report templates, and blank `data\results.csv`.
2. **02_setup_repositories.py** — bare Git mirrors of all 12 upstream repos (~1.7 GB)
   so any task's exact `base_commit` can be checked out offline.
3. **03_create_workspace.py** — one isolated workspace per task (`git worktree`)
   at its exact base commit. Never touches the mirrors.
4. **04_check_status.py** — readiness report (`reports\status.json`).
5. **05_get_prompt.py** — writes `prompts\<instance_id>.txt` (problem statement only)
   for an assigned task, on demand.
6. **06_make_assignment.py** — assignment slices in inventory order
   (e.g. `data\assignments\tasks-101-200.csv`).
7. **07_build_images_manual.py** — fallback local image builder (see Docker note).
8. **08_pull_batch_images.py** — pulls official Docker images for a batch + smoke test.
9. **09_start_batch_containers.py** — starts one ready container per task.

Safety rules built in: scripts never overwrite results once filled, never delete
workspaces automatically, and preparation never ran the model or any grading.

Disk note: Docker's data lives on `C:` (WSL2). `C:\Pixel 6 pro` (78 GB) was moved
to `D:\Pixel 6 pro` to free space; `C:` now has ~130 GB free.

## 3. Docker setup — how and why

- SWE-bench grading is Docker-based because each task needs its era-correct
  environment (old Python/dependencies). Host Windows Python cannot run them.
- Images have 3 layers: **base** (common), **environment** (repo+version, ~60 total),
  **instance** (per task). Official pre-built instance images are pulled from
  Docker Hub, e.g. `swebench/sweb.eval.x86_64.django_1776_django-13128:latest`
  (exact name read from the task's `task.yaml`).
- Local building was avoided: the v5 builder's heredoc Dockerfiles fail on this
  Docker Desktop (`/dev/pipes/EOF_...: not found`); script 07 is the fallback.
- A **container** is one running copy of an instance image with the task workspace
  bind-mounted at `/testbed`, named `qwen-<instance_id>`. Tests run inside via
  `docker exec ... conda run -n testbed python tests/runtests.py <labels>`.
- Machine checks: Docker Desktop 29.9.3 + WSL2 Ubuntu, `docker` group already
  configured (no sudo needed), logging driver `local` (rotating). The Linux
  post-install page mostly does not apply to Docker Desktop; only the Desktop
  AutoStart setting is optional/off.
- Harness venv: `reference\SWE-bench\.venv` (uv). Windows needs `PYTHONUTF8=1`
  and a small `resource` stub there (documented in README).

## 4. Data flow per task

HF dataset → inventory/metadata (safe fields) → workspace at base_commit
+ prompt.txt (issue text only) → model fixes code in workspace → tests inside
container → evidence (`changes.zip`, `result-report.md`, screenshot by tester)
→ row in `data\results.csv` → `reports\benchmark-summary.md` with per-task
Report links → pushed to GitHub `mdtareqhasan/puku-swe-bench` branch `tareq`,
folder `Tareq Hasan/` (report-link 404 fixed and pushed, commit `e6de093`).

Cleanup discipline: after a task, its container and image are deleted before the
next task's image is used; workspace is deleted only after evidence is saved.

## 5. How Qwen runs a test

1. Tester opens the workspace in Puku Editor, fresh chat, assigned model/effort,
   pastes the prompt (problem statement), presses **Send** — timing starts here.
2. Qwen verifies HEAD == base_commit and clean tree, understands the issue,
   reproduces it if feasible, writes the minimal fix.
3. Qwen finds relevant Django test modules by searching `tests/` and runs them
   **inside the container** (`tests/runtests.py <labels>`). It may iterate on its
   own failures inside the same chat — that is still one attempt.
4. Qwen must not look up the upstream fix or gold tests, must not edit tests to
   pass, must not use a host venv. If blocked, it reports `Blocked` honestly.
5. Qwen ends with a structured RESULT block + `result-report.md`; tester captures
   the final screenshot and copies the row into `results.csv`.

## 6. What is in a report

Per task (`result-report.md`, mirrored into `data\results.csv`):

- Metadata: instance, repo, base_commit, environment_setup_commit, version, difficulty
- Execution: tester, editor version, model, effort, time limit,
  started/finished UTC and elapsed (when recorded)
- Problem understood (root cause in the model's own words)
- Files modified and solution implemented
- Tests executed: environment (container/host), baseline, reproduction before/after,
  exact commands, counts (Ran X, OK, skipped), honest failure notes
  (pre-existing failures stash-verified, environment artifacts flagged)
- FAIL_TO_PASS / PASS_TO_PASS / resolved: `N/A (lead grading)` unless the official
  harness was run (only #101 so far: resolved True, F2P 7/7, P2P 134/134)
- Evidence locations: changes.zip, source-only patch where relevant, prompt path
- Limitations: e.g. SQLite only, other DB backends not exercised

## 7. What the tests actually are

Not synthetic tests and (except one regression test Qwen added) not Qwen-written.
They are **Django upstream's own test suite** at the base commit — e.g.
`expressions`, `servers`, `model_fields`, `queries.test_qs_combinators`,
`file_uploads`. Qwen runs the subset relevant to the issue subsystem.
Official grading (lead) is different: apply model patch to a fresh base checkout,
apply the hidden test patch, then FAIL_TO_PASS must pass and PASS_TO_PASS must
still pass — inside the official Docker image.

## 8. Qwen performance — observations from audits

Strengths seen:
- **#101 (django__django-13128):** minimal single-file fix for temporal-subtraction
  output-field resolution; likely the strongest result because tasks must reproduce
  this specific behavior.
- **#112 (django__django-13401):** discovered untouched (pristine workspace, no row),
  wrote a genuine fix (field equality discriminates by owning model), recovered from
  its own first-draft test failure within one attempt; container runs 403 + 964 OK.
- **#139 (django__django-14011) correction:** first fix (`block_on_close` only) passed
  on host Python 3.10 but failed in the official Python 3.8 container because
  `ThreadingMixIn._Threads.append()` ignores daemon threads. The correction tracked
  handler threads explicitly and joined them in `server_close()`; container servers
  suite 26 OK ×4; the invalid host attempt is disclosed in the report, host venv deleted.

Weaknesses / watch-outs:
- Early worker sessions had process gaps: approximate or missing timings, truncated
  evidence zips (later regenerated properly), `lookup_upstream_fix` sometimes `N/A`.
- Screenshots are still missing for all 100 tasks (tester must capture them).
- Recorded models are mixed (`Qwen 4`, `Qwen 3.7 Plus Max`, correction session
  `puku-ai-2.8`) — report performance per recorded model, not as one pooled claim.
- Attempt tests run on SQLite only; PostgreSQL/MySQL scenarios were not exercised.
- **"Finished" ≠ resolved.** Official grading exists for 99/100 tasks (see §9);
  quoting the Finished count (100) as a resolve rate would still be wrong —
  the resolved count is 78.

## 9. Current progress snapshot (23 Dec 2026)

- **Attempts: 101–200 all Finished** (100/100, continuous) in `results.csv`,
  each with valid evidence zip + result report.
- **Official grading: 99/100 graded** — **78 resolved True, 21 False**.
  The one exception is #118 (`django__django-13513`): already fixed at the base
  commit, so the patch is empty and the eval script exits with "no diff";
  recorded honestly as a grading error with no resolved value written.
- One re-grade note: #169 first official run failed (F2P 0/1), patch tweaked,
  re-run passed (1/1); CSV/evidence reflect the re-run, both reports are in logs.
- **Screenshots:** still pending tester capture (none fabricated).
- **Cleanup:** all task containers/images deleted after grading; Docker is empty
  of SWE-bench images (re-pull needed for any re-grade).

## 10. Key files for the team

- This folder's `README.md` — full Windows CMD instructions
- `scripts\` 01–10 — dataset, mirrors, workspaces, prompts, assignment, images, containers, Qwen workflow driver
- `prompts\QWEN_PROMPT.md` — the exact tester prompt given to the model per task
- `data\task-inventory.csv`, `data\results.csv`, `data\assignments\tasks-101-200.csv`
- `reports\benchmark-summary.md` (+ `reports\individual\`) — human-readable results
- GitHub: `mdtareqhasan/puku-swe-bench` branch `tareq`, folder `Tareq Hasan/`
