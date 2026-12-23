# Puku Editor — SWE-bench Verified benchmarking environment & results

Everything for this benchmark lives in this one folder:
`D:\Poridhi Lab\SWE-bench\Puku-Benchmark\`

This folder now contains the full setup **and executed results** for the
official **SWE-bench Verified** dataset (500 tasks, 12 repositories), tested
manually with the **Puku Editor** following
[`docs\Puku-Editor-Benchmarking.pdf`](docs/Puku-Editor-Benchmarking.pdf).
The sample result inside the PDF is illustrative only and is **not** recorded
in `data\results.csv`. Gold patches/tests stay private in `data\raw\` and were
never given to the model — attempts used only the problem statement.

## Current status (23 Dec 2026) — assignment 101–200

- **Attempts: 100/100 Finished** (101–200 continuous), each with evidence
  (`changes.zip` + `result-report.md`) under `evidence\<instance_id>\`.
- **Official grading: 99 graded — 79 resolved True, 20 False.**
  The one exception is #118 (`django__django-13513`): already fixed at the base
  commit, so its patch is empty and the eval script exits with "no diff"
  (recorded as a grading error, no resolved value written).
- #169 was re-graded once after a patch tweak (first run False, re-run True);
  CSV/evidence reflect the re-run. Both `report.json` files remain in `logs\`.
- **Screenshots: 0/100 captured** — still pending tester capture (PDF evidence).
- **Cleanup done:** all task containers/images deleted after grading
  (re-pull needed for any re-grade). Docker holds only `postgres`/`hello-world`.
- **GitHub:** everything synced to `mdtareqhasan/puku-swe-bench`, branch
  `tareq`, folder `Tareq Hasan/` (see `TEAM_EXPLANATION.md` there / in `docs\`).

Re-grade one task at a time (pull → eval → record → delete):

```cmd
.venv\Scripts\python.exe scripts\08_pull_batch_images.py --instance-id <id>
.venv_eval\Scripts\python.exe scripts\07_official_eval.py --instance-id <id> --run-id official-<num> --workers 1 --timeout 3600 --skip-build
REM copy logs\evaluation\official-<num>\<model>\<id>\report.json to evidence, update CSV resolved/F2P/P2P from it, then:
docker rmi swebench/sweb.eval.x86_64.django_1776_<id>:latest
```

- Dataset: https://huggingface.co/datasets/princeton-nlp/SWE-bench_Verified
- SWE-bench harness (reference copy): `reference\SWE-bench\` — https://github.com/swe-bench/SWE-bench
- Docs: https://www.swebench.com/

## Layout (one folder)

```
Puku-Benchmark\
  .venv\                  Python 3.15.3 virtualenv (pre-existing, datasets/pandas installed)
  docs\
    Puku-Editor-Benchmarking.pdf   QA-team editor instructions (source of truth for the workflow)
    TEAM_EXPLANATION.md            team-facing summary of setup, workflow, results, Qwen performance
    QWEN_AUTOMATION.md             detailed prepare/test/finish automation guide for Qwen
  reference\
    SWE-bench\            official SWE-bench repo checkout @02e7a74f (reference only; not installed/run here)
  scripts\
    _common.py            shared helpers (paths, safe atomic writers)
    01_prepare_dataset.py download + validate dataset, inventories, metadata, templates, results.csv
    02_setup_repositories.py  bare Git mirrors in mirrors\ for all 12 repos (resumable)
    03_create_workspace.py    isolated worktree per task at its exact base_commit
    04_check_status.py        readiness report -> reports\status.json
    05_get_prompt.py          write prompts\<instance_id>.txt for ONE assigned task (on demand)
    06_make_assignment.py     assignment slice -> data\assignments\tasks-<start>-<end>.csv/.json
    07_build_images_manual.py fallback local image builder (v5 heredoc workaround)
    08_pull_batch_images.py   pull official instance images for a batch (+smoke)
    09_start_batch_containers.py start ready qwen-<id> containers for a batch (+smoke)
    10_qwen_workflow.py       Qwen driver: prepare / test / finish (+evidence, cleanup)
  data\
    task-inventory.csv/.json  500 tasks, NON-sensitive fields only
    repositories.csv/.json    12 repos + task counts + mirror paths
    dataset-summary.json/.md  counts per repo/version/difficulty + validation result
    results.csv               PDF report columns; assignment 101-200 filled (see Current status)
    assignments\            tasks-101-200.csv/.json (current assignment slice, if generated)
    raw\swebench_verified.jsonl  PRIVATE raw dataset - contains gold patches/tests.
                                 NEVER give this folder/file to the editor/tester workspace.
  metadata\tasks\         500 x <instance_id>.json (non-sensitive fields + workspace/mirror/prompt paths, status=pending)
  prompts\                README.md only until generated; <instance_id>.txt per assigned task (script 05)
  templates\              task-result.json / task-result.md report templates (PDF §04 shape)
  mirrors\                <owner>__<repo>.git bare mirrors (created by script 02)
  workspaces\             <instance_id>\ git worktrees at base_commit (created on demand by script 03)
  reports\status.json     generated by script 04
  requirements.txt        datasets>=5.2,<6
```

Sensitive source fields (`patch`, `test_patch`, `problem_statement`, `hints_text`,
`FAIL_TO_PASS`, `PASS_TO_PASS`) never appear in the inventory, metadata, templates
or `results.csv`. `problem_statement` exists only in the private raw file and in a
prompt file generated on demand for an assigned task (script 05, outside the workspace).

## Puku Editor workflow (from the PDF)

1. **Setup** — sign in to the staging editor, record editor version (About),
   select the assigned model and displayed effort setting.
2. **Workspace** — fresh copy of the assigned repo at its `base_commit`
   (script 03); open it in Puku Editor via **File → Open Folder**. Keep the
   original archive/mirror unchanged.
3. **One attempt** — fresh chat, check model, paste `prompts\<instance_id>.txt`
   contents, press **Send**. Timing starts at Send. No hints, edits, approvals
   or retries. Record any lookup of an upstream fix (`lookup_upstream_fix=yes`
   → exclude from unaided scores).
4. **Stop** — at final answer, blocking error, blocking approval, or time limit.
   Status: `Finished` | `Error` | `Timed out` | `Blocked`. `N/A` for unavailable details.
5. **Evidence/submit** — final screenshot + updated project ZIP (incl. new files);
   lead grades independently (`resolved` is the lead/verifier's, never guessed).
   Execution must be in an isolated test environment with no personal files/secrets.

Terminal-Bench 4.1 (also in the PDF) is **not** prepared here — only SWE-bench
Verified is. For Terminal-Bench tasks use the lead's sandbox instructions and
mark `Blocked` if terminal/file tools cannot be confirmed inside the sandbox.

## Safety / resumability rules built into the scripts

- Derived files (`task-inventory.*`, `repositories.*`, summaries) refuse overwrite unless `--force` (script 01).
- `data\results.csv` is never overwritten once any outcome column is filled.
- Existing prompt file is not overwritten unless `--force` (script 05).
- Mirrors clone to `mirrors\*.tmp-clone`, validate, then rename — re-running script 02 skips valid mirrors (`--update` fetches).
- Workspaces: correct commit → skipped; wrong commit/dirty → **refused**, never deleted/overwritten by scripts.
- Scripts never delete folders (except promoting their own temp clone/prompt temp file).

## Windows CMD — setup (run from this folder)

```cmd
cd /d "D:\Poridhi Lab\SWE-bench\Puku-Benchmark"
.venv\Scripts\activate
python --version
git --version
python -m pip install -r requirements.txt

REM 1) Download + validate the 500-task dataset; inventories, metadata, templates, blank results.csv
python scripts\01_prepare_dataset.py

REM 2) Clone reusable bare mirrors for all 12 repositories (resumable)
python scripts\02_setup_repositories.py --all
REM    single repo:  python scripts\02_setup_repositories.py --repo django/django
REM    refresh:      python scripts\02_setup_repositories.py --all --update

REM 3) Readiness report (reports\status.json)
python scripts\04_check_status.py
```

## Windows CMD — prepare ONE assigned task

```cmd
python scripts\03_create_workspace.py --instance-id <instance_id>
python scripts\05_get_prompt.py --instance-id <instance_id>
REM    opens: workspaces\<instance_id>\ at exact base_commit (clean)
REM    prompt: prompts\<instance_id>.txt (paste contents into a fresh editor chat)
```

## Assignment slice 101–200 (current assignment)

Positions are 1-based over inventory order (= HF dataset order for Verified).
101–200 = 100 tasks, **all `django/django`**, versions 3.2 (33) / 4.0 (36) /
4.1 (31) — only 3 repo+version environments, not all ~60. Generated list:
`data\assignments\tasks-101-200.csv/.json` (`python scripts\06_make_assignment.py --start 101 --end 200`).

```cmd
python scripts\03_create_workspace.py --range 101-200 --dry-run
python scripts\03_create_workspace.py --range 101-200
```

For the lead's later Docker grading of **only this slice**, the harness only
needs the Django environment images for those 3 versions plus instance images
for the 100 submitted tasks — use a predictions file with just these 100 and
`--instance_ids` from the assignment (old API) / `-i` (v5 CLI), with
`--cache_level env --clean True` and low `--max_workers` (2–4). Do **not** use
`--cache_level instance` (caches every instance image; ~2,000 GB for all 500).
Testers do not run Docker at all — see the PDF workflow above.

### Batch workflow (20 at a time) + Qwen prompt

Work in batches of 20 (101–120, then 121–140, …), **one task image at a time**:
Qwen pulls that task's official image (`image:` field in its
`reference\swe-bench-tasks\tasks\<id>\task.yaml`), tests inside a container with
the workspace bind-mounted at `/testbed`, deletes the image, and only then does
the next task start. No upfront image builds, no host venvs. Per batch:

```cmd
python scripts\03_create_workspace.py --range 101-120
python scripts\05_get_prompt.py --instance-id <each id in batch>
```

For testing with a model (e.g. Qwen) inside Puku Editor, use
`prompts\QWEN_PROMPT.md` (repeat per task): fill the `<<<...>>>` header fields
(incl. tester/editor version/model/effort/time limit), paste the task's
`prompts\<instance_id>.txt`, send in a fresh chat (one attempt). The prompt makes
Qwen itself: stamp real UTC start/finish + elapsed (`date -u`), pull → run tests
in the container (`conda run -n testbed`) → `docker rmi` the image, create
`evidence\<instance_id>\changes.zip` + `result-report.md`, and return a complete
`RESULT` block (incl. explicit `lookup_upstream_fix: yes|no`). Tester then
captures `evidence\<instance_id>\result.png`, copies RESULT into `data\results.csv`,
and only after evidence is saved deletes the workspace before the next task.

Fallback if pulling is unavailable: `scripts\07_build_images_manual.py --range 101-120`
builds the same instance images locally from the official generated Dockerfiles
(v5 heredoc builds fail on this Docker Desktop: `/dev/pipes/EOF_...: not found`;
script 07 rewrites heredocs as `COPY`+`RUN bash`). Harness notes if needed:
`reference\SWE-bench\.venv` (uv), `set PYTHONUTF8=1` on Windows, plus a no-op
`resource.py` stub in that venv (RLIMIT_NOFILE only).

## Windows CMD — starting the actual benchmark LATER (per task, manual in Puku Editor)

```cmd
cd /d "D:\Poridhi Lab\SWE-bench\Puku-Benchmark"
.venv\Scripts\activate

python scripts\03_create_workspace.py --instance-id <instance_id>
python scripts\05_get_prompt.py --instance-id <instance_id>

REM  In Puku Editor: File > Open Folder > workspaces\<instance_id>
REM  Fresh chat > check model/effort > paste prompts\<instance_id>.txt > Send (start UTC timing)
REM  ... one attempt, no hints/retries ... screenshot + ZIP the updated project ...

REM  Record the run as one row in data\results.csv (see templates\task-result.md):
REM  tester, editor_version, model, effort, status, started/finished UTC, elapsed, evidence paths.
REM  Leave resolved blank - the lead grades independently.

python scripts\04_check_status.py
```

Repeat per task. Official SWE-bench evaluation (Docker/Linux harness in
`reference\SWE-bench\`) is not run/set up by preparation; grades come from the lead.

## Environment inspected before preparation

- Python 3.15.3 (`.venv`), pip 26.3.1; `datasets 5.2.0`, `pandas 3.1.2`, `huggingface_hub 2.8.0` installed
- Git 2.49.0.windows.1; network to huggingface.co/github.com reachable; ~100 GB free on `D:`
- Parent folder reorganized: the QA PDF moved to `docs\` and the official
  `SWE-bench` checkout moved to `reference\SWE-bench\` (HEAD unchanged, clean),
  so `D:\Poridhi Lab\SWE-bench\` now contains only `Puku-Benchmark\`.

## Remaining issues / notes

- Official evaluation harness is intentionally **not** installed or run.
- Creating all 500 workspaces up-front is supported (`03_create_workspace.py --all`)
  but not done — one verified sample workspace (`pallets__flask-5014`, clean at
  its base_commit) is kept as a smoke test. Delete/recreate it freely.
- Full (non-partial) mirrors are default so checkouts work offline; `--partial` on script 02 needs network on checkout.
- A test prompt was generated for `pallets__flask-5014` to verify script 05, then removed; `prompts\` contains no prompt files by default.
