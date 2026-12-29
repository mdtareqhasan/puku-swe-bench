# Puku Agent — SWE-bench Verified Benchmark

An independent evaluation of the real-world software engineering capabilities of
**Puku Agent** (the coding agent in Puku Editor) using official
**SWE-bench Verified** GitHub issues.

Each benchmark task is assigned independently to Puku Agent, which must
investigate the original issue, implement a fix, run relevant tests, preserve
execution evidence, generate a professional PDF report, and publish that report
to this repository.

This repository contains the running results of the allocation covering dataset
positions **401–499** of the official 500-task SWE-bench Verified dataset: the
first 25 tasks were executed against the
[`sphinx-doc/sphinx`](https://github.com/sphinx-doc/sphinx) repository and the
next 74 against [`sympy/sympy`](https://github.com/sympy/sympy), each at its
official base commit, with one per-task PDF report published here.

---

## A. Project Overview

- **What SWE-bench Verified is:** a human-verified subset (500 instances) of the
  SWE-bench benchmark. Each instance pairs a real GitHub issue, the repository
  state at a base commit, and a test-based evaluation (FAIL_TO_PASS /
  PASS_TO_PASS tests). It measures whether an agent can resolve real software
  engineering problems end to end.
- **Why this project exists:** to evaluate Puku Agent under the same
  conditions independent evaluators use for LLM coding agents — fresh
  repositories, real bug reports, and no exposure to the reference patches.
- **Why Puku Agent:** Puku Agent is a full development agent (not just a chat
  model): it explores the repository, edits source, runs the project's own test
  suites, and produces evidence — so the benchmark tests an actual engineering
  workflow rather than a single code-completion turn.
- **What is measured:** issue comprehension, repository exploration,
  implementation correctness, test-based verification, execution time, and
  reproducibility of the process.
- **Why independent evaluation matters:** an agent that can resolve issues it
  was never hinted at demonstrates transferable engineering skill, which is the
  core promise of SWE-bench-style evaluation.

## B. Project Objectives

The evaluation exercises:

1. Understanding real GitHub issues (verbatim problem statements only)
2. Repository exploration and code analysis
3. Independent implementation of a fix
4. Debugging (A/B verification: reproduce failure at base, pass with fix)
5. Test execution (official FAIL_TO_PASS / PASS_TO_PASS where mirrored; broader
   project suites otherwise)
6. Correctness of generated patches (source-only diffs preserved per task)
7. SWE-bench verification methodology (see the honest-verifier caveat in
   section F)
8. Execution time (start/end timestamps captured per task)
9. Reproducibility (base commits, workspace reconstruction, report generators)

## C. Benchmark Dataset

- Official dataset:
  [`princeton-nlp/SWE-bench_Verified`](https://huggingface.co/datasets/princeton-nlp/SWE-bench_Verified)
  (Hugging Face mirror of the official `SWE-bench/SWE-bench_Verified` release)
- Framework and evaluation harness:
  [SWE-bench](https://github.com/SWE-bench/SWE-bench)
- File used: `data/test-00000-of-00001.parquet` (split `test`, 500 rows)
- Allocation: positions **401–500** (1-based) of the dataset's `instance_id`
  sorted order — the final 100 tasks:
  - **Positions 401–499 — executed** (99 tasks: 25 ×
    `sphinx-doc/sphinx`, 74 × `sympy/sympy`; results below).
  - **Position 500 — newly allocated, NOT started** (1 task: 1 ×
    `sympy/sympy`). Metadata only — collected,
    verified against the official dataset, and documented; no task in this
    block has been executed or solved. See
    [`dataset-tanim/TASK_METADATA_421_500.json`](dataset-tanim/TASK_METADATA_421_500.json)
    and
    [`dataset-tanim/PROBLEM_STATEMENTS_421_500.md`](dataset-tanim/PROBLEM_STATEMENTS_421_500.md).

Each instance carries `instance_id`, `repo`, `base_commit`,
`problem_statement`, `FAIL_TO_PASS`, `PASS_TO_PASS`, `test_patch`, and more.
The complete per-task metadata (base commits, verification notes, execution
timestamps) for all 100 allocated positions is in
[`TASK_ALLOCATION.md`](TASK_ALLOCATION.md); locally mirrored problem statements
and official test patches are in [`dataset-tanim/`](dataset-tanim/).

## D. Testing Environment

| Item | Value |
|---|---|
| Editor / agent | Puku Editor — Puku Agent |
| Model configuration | Puku catalog model as displayed in the editor UI; the exact underlying configuration is not restated here (see Limitations) |
| Displayed effort | Not uniformly captured across all tasks; where recorded it appears in the task report PDFs |
| Operating system | Linux (Ubuntu) |
| Python (early tasks) | System/venv Python per task workspace |
| Python (tasks 413–420) | Python 3.9.25 (uv-managed venv), docutils 0.17.1, py39-compatible dependency pins |
| Verification style | Local pytest A/B (fail at base commit → pass with fix) plus broader project test-suite regression comparison; from position 453 onward also the official SWE-bench Docker harness (`swebench` 5.0.2 + official eval image) |

**Unavailable / not captured:** official Docker evaluation harness output for
positions 401–452 (harness unavailable in those cycles), uniform model-effort
telemetry, and per-task hardware specs beyond OS. These are called out again in
[Limitations](#j-limitations).

## E. Benchmark Execution Methodology

```mermaid
flowchart TD
  A["Task selection (dataset positions 401-500)"] --> B["Metadata verification (fields + base commit)"]
  B --> C["Fresh workspace clone at base commit"]
  C --> D["Independent Puku Agent execution"]
  D --> E["Code changes (source-only patch)"]
  E --> F["Testing (F2P/P2P + regression A/B)"]
  F --> G["SWE-bench verification (official harness; N/A where unavailable)"]
  G --> H["PDF report generation"]
  H --> I["Publication to this repository"]
```

The lifecycle followed for every task:

1. **Task Selection** — take the instance from the official dataset order.
2. **Metadata Verification** — confirm all fields present and the base commit
   exists on GitHub (HTTP 200 check).
3. **Fresh Workspace** — clone `sphinx-doc/sphinx`, check out the exact base
   commit; no reference patches consulted.
4. **Independent Agent Execution** — Puku Agent reads the verbatim problem
   statement and solves the issue without hints from the gold patch.
5. **Code Changes** — minimal source-only fix; the diff is archived.
6. **Testing** — FAIL_TO_PASS reproduced at base and re-run with the fix;
   PASS_TO_PASS and broader suites compared A/B against the base commit to
   prove zero regressions.
7. **SWE-bench Verification** — the official `resolved` value is recorded
   per task and never fabricated: **N/A** for positions 401–452 (harness
   unavailable in those cycles) and a real `resolved: true` for positions
   453–499, which were run through the official harness.
8. **PDF Reporting** — a per-task PDF report is generated (generator scripts
   kept in `dataset-tanim/`).
9. **GitHub Publication** — the report is pushed to the `tanim` branch of this
   repository and verified on the remote.

## F. Result Classification

Two different things are recorded per task; they must not be conflated.

**Execution outcome** (what happened during the agent run):

| Outcome | Meaning |
|---|---|
| Finished | The agent completed its run and produced a source patch and test evidence |
| Error | The agent run encountered an error before completing |
| Timed out | The agent run exceeded its allotted time |
| Blocked | The task could not be attempted (e.g. environment/permission block) |

**Verifier result** (the official SWE-bench `resolved` verdict): computed by the
official Docker evaluation harness (apply model patch + test patch, run the
FAIL_TO_PASS/PASS_TO_PASS evaluation script). That harness was **not available**
in this benchmarking environment for positions 401–452, so their official
`resolved` value is **N/A**. For positions **453–499** the harness was available
and was run (`swebench` 5.0.2, official eval images for `sympy-15875`,
`sympy-15976`, `sympy-16450`, `sympy-16597`, `sympy-16766`, `sympy-16792`, `sympy-16886`, `sympy-17139`, `sympy-17318`, `sympy-17630`, `sympy-17655`, `sympy-18189`, `sympy-18199`, `sympy-18211`, `sympy-18698`, `sympy-18763`, `sympy-19040`, `sympy-19346`, `sympy-19495`, `sympy-19637`, `sympy-19783`, `sympy-19954`, `sympy-20154`, `sympy-20428`, `sympy-20438`, `sympy-20590`, `sympy-20801`, `sympy-20916`, `sympy-21379`, `sympy-21596`, `sympy-21612`, `sympy-21847`, `sympy-21930`, `sympy-22080`, `sympy-22456`, `sympy-22714`, `sympy-22914`, `sympy-23262`, `sympy-23413`, `sympy-23534`, `sympy-23824`, `sympy-23950`, `sympy-24066`, `sympy-24213`, `sympy-24443`, `sympy-24539` and `sympy-24562`, run ids
`puku453` / `puku454` / `puku455` / `puku456` / `puku457` / `puku458` / `puku459` / `puku460` / `puku461` / `puku462` / `puku463` / `puku464` / `puku465` / `puku466` / `puku467` / `puku468` / `puku469` / `puku470` / `puku471` / `puku472` / `puku473` / `puku474` / `puku475` / `puku476` / `puku477` / `puku478` / `puku479` / `puku480` / `puku481` / `puku482` / `puku483` / `puku484` / `puku485` / `puku486` / `puku487` / `puku488` / `puku489` / `puku490` / `puku491` / `puku492` / `puku493` / `puku494` / `puku495` / `puku496` / `puku497` / `puku498` / `puku499`), producing real
official verdicts: **`resolved: true`** for all forty-seven (position 453: FAIL_TO_PASS 1/1, PASS_TO_PASS 80/80; position 454:
FAIL_TO_PASS 1/1, PASS_TO_PASS 37/37; position 455: FAIL_TO_PASS 1/1,
PASS_TO_PASS 38/38; position 456: FAIL_TO_PASS 3/3, PASS_TO_PASS 74/74;
position 457: FAIL_TO_PASS 1/1, PASS_TO_PASS 7/7; position 458: FAIL_TO_PASS 1/1,
PASS_TO_PASS 54/54; position 459: FAIL_TO_PASS 1/1, PASS_TO_PASS 42/42;
position 460: FAIL_TO_PASS 2/2, PASS_TO_PASS 67/67; position 461: FAIL_TO_PASS 1/1,
PASS_TO_PASS 10/10; position 462: FAIL_TO_PASS 2/2, PASS_TO_PASS 19/19; position 463:
FAIL_TO_PASS 2/2, PASS_TO_PASS 9/9; position 464: FAIL_TO_PASS 1/1, PASS_TO_PASS 41/41;
position 465: FAIL_TO_PASS 1/1, PASS_TO_PASS 113/113; position 466: FAIL_TO_PASS 1/1,
PASS_TO_PASS 54/54; position 467: FAIL_TO_PASS 1/1, PASS_TO_PASS 147/147; position 468: FAIL_TO_PASS 1/1, PASS_TO_PASS 141/141; position 469: FAIL_TO_PASS 1/1, PASS_TO_PASS 148/148; position 470: FAIL_TO_PASS 1/1, PASS_TO_PASS 40/40; position 471: FAIL_TO_PASS 1/1, PASS_TO_PASS 8/8; position 472: FAIL_TO_PASS 1/1, PASS_TO_PASS 40/40; position 473: FAIL_TO_PASS 2/2, PASS_TO_PASS 9/9; position 474: FAIL_TO_PASS 1/1, PASS_TO_PASS 56/56; position 475: FAIL_TO_PASS 2/2, PASS_TO_PASS 40/40; position 476: FAIL_TO_PASS 1/1, PASS_TO_PASS 154/154; position 477: FAIL_TO_PASS 2/2, PASS_TO_PASS 93/93; position 478: FAIL_TO_PASS 1/1, PASS_TO_PASS 21/21; position 479: FAIL_TO_PASS 1/1, PASS_TO_PASS 96/96; position 480: FAIL_TO_PASS 1/1, PASS_TO_PASS 1/1; position 481: FAIL_TO_PASS 1/1, PASS_TO_PASS 91/91; position 482: FAIL_TO_PASS 1/1, PASS_TO_PASS 46/46; position 483: FAIL_TO_PASS 1/1, PASS_TO_PASS 98/98; position 484: FAIL_TO_PASS 1/1, PASS_TO_PASS 9/9; position 485: FAIL_TO_PASS 6/6, PASS_TO_PASS 45/45; position 486: FAIL_TO_PASS 3/3, PASS_TO_PASS 91/91; position 487: FAIL_TO_PASS 1/1, PASS_TO_PASS 29/29; position 488: FAIL_TO_PASS 1/1, PASS_TO_PASS 11/11; position 489: FAIL_TO_PASS 1/1, PASS_TO_PASS 17/17; position 490: FAIL_TO_PASS 1/1, PASS_TO_PASS 61/61; position 491: FAIL_TO_PASS 1/1, PASS_TO_PASS 2/2; position 492: FAIL_TO_PASS 1/1, PASS_TO_PASS 11/11; position 493: FAIL_TO_PASS
1/1, PASS_TO_PASS 2/2; position 494: FAIL_TO_PASS 1/1, PASS_TO_PASS 4/4; position 495: FAIL_TO_PASS 1/1, PASS_TO_PASS 30/30; position 496: FAIL_TO_PASS 1/1, PASS_TO_PASS 31/31; position 497: FAIL_TO_PASS 1/1, PASS_TO_PASS 1/1; position 498: FAIL_TO_PASS 1/1, PASS_TO_PASS 62/62; position 499: FAIL_TO_PASS 1/1, PASS_TO_PASS 105/105). Local
pytest evidence (F2P green with fix, red at base; P2P and regression suites
unchanged) is reported for every task; for positions 453–499 it is *supporting
evidence* alongside the official verdict.

All 99 executed tasks (positions 401–499) finished; none errored, timed out, or
was blocked in the final recorded runs.

## G. Repository Structure

```
puku-swe-bench/
├── README.md                  ← this file
├── TASK_ALLOCATION.md         ← authoritative per-task manifest (100 positions)
├── RESULTS_INDEX.md           ← machine-friendly results table (100 positions)
├── results_index.csv          ← same data as CSV
├── Puku-Editor-Benchmarking.pdf  ← benchmark program-level report
├── task-4NN-Report.pdf / SWE-bench-Verified_*_Puku-Editor-Report.pdf
│                                 ← task report PDFs (root)
├── .gitignore
├── dataset-tanim/             ← dataset provenance, mirrored problem
│                                 statements, official test patches, report
│                                 generator scripts
├── reports-tanim/             ← supporting evidence: agent patches (.diff)
│                                 and workspace change ZIPs per task
├── workspaces-tanim/          ← workspace index + task↔base-commit mapping
│                                 (full clones kept locally, not committed)
└── docs/
    ├── BENCHMARK_METHODOLOGY.md
    ├── TASK_EXECUTION_WORKFLOW.md
    ├── RESULT_CLASSIFICATION.md
    ├── REPORTING_AND_EVIDENCE.md
    └── REPRODUCIBILITY.md
```

The task report PDFs live at the repository root with consistent names
(`task-4NN-Report.pdf`) and are preserved unchanged; see
[`reports-tanim/`](reports-tanim/) for each task's supporting artifacts.

## H. Completed Benchmark Reports

All data below is taken verbatim from [`TASK_ALLOCATION.md`](TASK_ALLOCATION.md)
and the published reports. All 99 executed tasks: repositories
`sphinx-doc/sphinx` and `sympy/sympy`, execution outcome **Finished**, official
verifier result **N/A** for positions 401–452 (harness unavailable) and
**`resolved: true`** for positions 453–499. These are the only benchmark *results* in this
repository — remaining allocated positions are listed only as metadata until
executed.

| # | Instance ID | Base commit (short) | Outcome | Verifier | Report |
|---|---|---|---|---|---|
| 401 | sphinx-doc__sphinx-8120 | `795747bdb6b8` | Finished | N/A | [task-401-Report.pdf](task-401-Report.pdf) |
| 402 | sphinx-doc__sphinx-8265 | `b428cd240467` | Finished | N/A | [task-402-Report.pdf](task-402-Report.pdf) |
| 403 | sphinx-doc__sphinx-8269 | `1e2ccd8f0eca` | Finished | N/A | [task-403-Report.pdf](task-403-Report.pdf) |
| 404 | sphinx-doc__sphinx-8459 | `68aa4fb29e7d` | Finished | N/A | [task-404-Report.pdf](task-404-Report.pdf) |
| 405 | sphinx-doc__sphinx-8475 | `3ea1ec84cc61` | Finished | N/A | [task-405-Report.pdf](task-405-Report.pdf) |
| 406 | sphinx-doc__sphinx-8548 | `dd1615c59dc6` | Finished | N/A | [task-406-Report.pdf](task-406-Report.pdf) |
| 407 | sphinx-doc__sphinx-8551 | `57ed10c68057` | Finished | N/A | [task-407-Report.pdf](task-407-Report.pdf) |
| 408 | sphinx-doc__sphinx-8593 | `07983a5a8704` | Finished | N/A | [task-408-Report.pdf](task-408-Report.pdf) |
| 409 | sphinx-doc__sphinx-8595 | `b19bce971e82` | Finished | N/A | [task-409-Report.pdf](task-409-Report.pdf) |
| 410 | sphinx-doc__sphinx-8621 | `21698c14461d` | Finished | N/A | [task-410-Report.pdf](task-410-Report.pdf) |
| 411 | sphinx-doc__sphinx-8638 | `4b452338f914` | Finished | N/A | [task-411-Report.pdf](task-411-Report.pdf) |
| 412 | sphinx-doc__sphinx-8721 | `82ef497a8c88` | Finished | N/A | [task-412-Report.pdf](task-412-Report.pdf) |
| 413 | sphinx-doc__sphinx-9229 | `876fa81e0a03` | Finished | N/A | [task-413-Report.pdf](task-413-Report.pdf) |
| 414 | sphinx-doc__sphinx-9230 | `567ff22716ac` | Finished | N/A | [task-414-Report.pdf](task-414-Report.pdf) |
| 415 | sphinx-doc__sphinx-9258 | `06107f838c28` | Finished | N/A | [task-415-Report.pdf](task-415-Report.pdf) |
| 416 | sphinx-doc__sphinx-9281 | `8ec06e9a1bd8` | Finished | N/A | [task-416-Report.pdf](task-416-Report.pdf) |
| 417 | sphinx-doc__sphinx-9320 | `e05cef574b8f` | Finished | N/A | [task-417-Report.pdf](task-417-Report.pdf) |
| 418 | sphinx-doc__sphinx-9367 | `6918e6960081` | Finished | N/A | [task-418-Report.pdf](task-418-Report.pdf) |
| 419 | sphinx-doc__sphinx-9461 | `939c7bb7ff7c` | Finished | N/A | [task-419-Report.pdf](task-419-Report.pdf) |
| 420 | sphinx-doc__sphinx-9591 | `9ed054279aef` | Finished | N/A | [task-420-Report.pdf](task-420-Report.pdf) |
| 421 | sphinx-doc__sphinx-9602 | `6c38f68dae22` | Finished | N/A | [task-421-Report.pdf](task-421-Report.pdf) |
| 422 | sphinx-doc__sphinx-9658 | `232dbe41c525` | Finished | N/A | [task-422-Report.pdf](task-422-Report.pdf) |
| 423 | sphinx-doc__sphinx-9673 | `5fb51fb1467d` | Finished | N/A | [task-423-Report.pdf](task-423-Report.pdf) |
| 424 | sphinx-doc__sphinx-9698 | `f050a7775dfc` | Finished | N/A | [task-424-Report.pdf](task-424-Report.pdf) |
| 425 | sphinx-doc__sphinx-9711 | `81a4fd973d4c` | Finished | N/A | [task-425-Report.pdf](task-425-Report.pdf) |
| 426 | sympy__sympy-11618 | `360290c4c401` | Finished | N/A | [task-427-Report.pdf](task-427-Report.pdf) |
| 427 | sympy__sympy-12096 | `d7c304511569` | Finished | N/A | [SWE-bench-Verified_sympy__sympy-12096_Puku-Editor-Report.pdf](SWE-bench-Verified_sympy__sympy-12096_Puku-Editor-Report.pdf) |
| 428 | sympy__sympy-12419 | `479939f8c65c` | Finished | N/A | [SWE-bench-Verified_sympy__sympy-12419_Puku-Editor-Report.pdf](task-428-Report.pdf) — later renamed externally; history preserved |
| 429 | sympy__sympy-12481 | `c807dfe75696` | Finished | N/A | [SWE-bench-Verified_sympy__sympy-12481_Puku-Editor-Report.pdf](task-429-Report.pdf) — later renamed externally; history preserved |
| 430 | sympy__sympy-12489 | `aa9780761ad8` | Finished | N/A | [SWE-bench-Verified_sympy__sympy-12489_Puku-Editor-Report.pdf](task-430-Report.pdf) — later renamed externally; history preserved |
| 431 | sympy__sympy-13031 | `2dfa7457f20e` | Finished | N/A | [task-431-Report.pdf](task-431-Report.pdf) |
| 432 | sympy__sympy-13091 | `d1320814eda` | Finished | N/A | [SWE-bench-Verified_sympy__sympy-13091_Puku-Editor-Report.pdf](task-432-Report.pdf) — later renamed externally; history preserved |
| 433 | sympy__sympy-13372 | `30379ea6e225` | Finished | N/A | [SWE-bench-Verified_sympy__sympy-13372_Puku-Editor-Report.pdf](SWE-bench-Verified_sympy__sympy-13372_Puku-Editor-Report.pdf) |
| 434 | sympy__sympy-13480 | `f57fe3f4b3f2` | Finished | N/A | [task-434-Report.pdf](task-434-Report.pdf) |
| 435 | sympy__sympy-13551 | `9476425b9e34` | Finished | N/A | [task-435-Report.pdf](task-435-Report.pdf) |
| 436 | sympy__sympy-13615 | `50d8a102f073` | Finished | N/A | [task-436-Report.pdf](task-436-Report.pdf) |
| 437 | sympy__sympy-13647 | `67e3c956083d` | Finished | N/A | [task-437-Report.pdf](task-437-Report.pdf) |
| 438 | sympy__sympy-13757 | `a5e6a101869e` | Finished | N/A | [task-438-Report.pdf](task-438-Report.pdf) |
| 439 | sympy__sympy-13798 | `7121bdf1facd` | Finished | N/A | [task-439-Report.pdf](task-439-Report.pdf) |
| 440 | sympy__sympy-13852 | `c935e1d10674` | Finished | N/A | [task-440-Report.pdf](task-440-Report.pdf) |
| 441 | sympy__sympy-13877 | `165971200181` | Finished | N/A | [task-441-Report.pdf](task-441-Report.pdf) |
| 442 | sympy__sympy-13878 | `7b127bdf71a3` | Finished | N/A | [task-442-Report.pdf](task-442-Report.pdf) |
| 443 | sympy__sympy-13974 | `84c125972ad5` | Finished | N/A | [task-443-Report.pdf](task-443-Report.pdf) |
| 444 | sympy__sympy-14248 | `9986b38181cd` | Finished | N/A | [task-444-Report.pdf](task-444-Report.pdf) |
| 445 | sympy__sympy-14531 | `205da7970063` | Finished | N/A | [task-445-Report.pdf](task-445-Report.pdf) |
| 446 | sympy__sympy-14711 | `c6753448b5c3` | Finished | N/A | [task-446-Report.pdf](task-446-Report.pdf) |
| 447 | sympy__sympy-14976 | `9cbea134220b` | Finished | N/A | [task-447-Report.pdf](task-447-Report.pdf) |
| 448 | sympy__sympy-15017 | `6810dee42694` | Finished | N/A | [task-448-Report.pdf](task-448-Report.pdf) |
| 449 | sympy__sympy-15345 | `9ef28fba5b4d` | Finished | N/A | [task-449-Report.pdf](task-449-Report.pdf) |
| 450 | sympy__sympy-15349 | `768da1c6f6ec` | Finished | N/A | [task-450-Report.pdf](task-450-Report.pdf) |
| 451 | sympy__sympy-15599 | `5e17a90c19f7` | Finished | N/A | [task-451-Report.pdf](task-451-Report.pdf) |
| 452 | sympy__sympy-15809 | `28d913d3cead` | Finished | N/A | [task-452-Report.pdf](task-452-Report.pdf) |
| 453 | sympy__sympy-15875 | `b506169ad727` | Finished | **true** | [task-453-Report.pdf](task-453-Report.pdf) |
| 454 | sympy__sympy-15976 | `701441853569` | Finished | **true** | [task-454-Report.pdf](task-454-Report.pdf) |
| 455 | sympy__sympy-16450 | `aefdd023dc4f` | Finished | **true** | [task-455-Report.pdf](task-455-Report.pdf) |
| 456 | sympy__sympy-16597 | `6fd65310fa31` | Finished | **true** | [task-456-Report.pdf](task-456-Report.pdf) |
| 457 | sympy__sympy-16766 | `b8fe457a02cc` | Finished | **true** | [task-457-Report.pdf](task-457-Report.pdf) |
| 458 | sympy__sympy-16792 | `09786a173e7a` | Finished | **true** | [task-458-Report.pdf](task-458-Report.pdf) |
| 459 | sympy__sympy-16886 | `c50643a49811` | Finished | **true** | [task-459-Report.pdf](task-459-Report.pdf) |
| 460 | sympy__sympy-17139 | `1d3327b8e90a` | Finished | **true** | [task-460-Report.pdf](task-460-Report.pdf) |
| 461 | sympy__sympy-17318 | `d4e0231b0814` | Finished | **true** | [task-461-Report.pdf](task-461-Report.pdf) |
| 462 | sympy__sympy-17630 | `58e78209c857` | Finished | **true** | [task-462-Report.pdf](task-462-Report.pdf) |
| 463 | sympy__sympy-17655 | `f5e965947af2` | Finished | **true** | [task-463-Report.pdf](task-463-Report.pdf) |
| 464 | sympy__sympy-18189 | `1923822ddf82` | Finished | **true** | [task-464-Report.pdf](task-464-Report.pdf) |
| 465 | sympy__sympy-18199 | `ba80d1e493f2` | Finished | **true** | [task-465-Report.pdf](task-465-Report.pdf) |
| 466 | sympy__sympy-18211 | `b4f1aa3540fe` | Finished | **true** | [task-466-Report.pdf](task-466-Report.pdf) |
| 467 | sympy__sympy-18698 | `3dff1b98a78f` | Finished | **true** | [task-467-Report.pdf](task-467-Report.pdf) |
| 468 | sympy__sympy-18763 | `70381f282f2d` | Finished | **true** | [task-468-Report.pdf](task-468-Report.pdf) |
| 469 | sympy__sympy-19040 | `b9179e80d2da` | Finished | **true** | [task-469-Report.pdf](task-469-Report.pdf) |
| 470 | sympy__sympy-19346 | `94fb720696f5` | Finished | **true** | [task-470-Report.pdf](task-470-Report.pdf) |
| 471 | sympy__sympy-19495 | `25fbcce5b1a4` | Finished | **true** | [task-471-Report.pdf](task-471-Report.pdf) |
| 472 | sympy__sympy-19637 | `63f8f465d485` | Finished | **true** | [task-472-Report.pdf](task-472-Report.pdf) |
| 473 | sympy__sympy-19783 | `586a43201d03` | Finished | **true** | [task-473-Report.pdf](task-473-Report.pdf) |
| 474 | sympy__sympy-19954 | `6f54459aa024` | Finished | **true** | [task-474-Report.pdf](task-474-Report.pdf) |
| 475 | sympy__sympy-20154 | `bdb49c4abfb3` | Finished | **true** | [task-475-Report.pdf](task-475-Report.pdf) |
| 476 | sympy__sympy-20428 | `c0e85160406f` | Finished | **true** | [task-476-Report.pdf](task-476-Report.pdf) |
| 477 | sympy__sympy-20438 | `33b47e4bd60e` | Finished | **true** | [task-477-Report.pdf](task-477-Report.pdf) |
| 478 | sympy__sympy-20590 | `cffd4e0f86fe` | Finished | **true** | [task-478-Report.pdf](task-478-Report.pdf) |
| 479 | sympy__sympy-20801 | `e11d3fed7821` | Finished | **true** | [task-479-Report.pdf](task-479-Report.pdf) |
| 480 | sympy__sympy-20916 | `82298df6a514` | Finished | **true** | [task-480-Report.pdf](task-480-Report.pdf) |
| 481 | sympy__sympy-21379 | `624217179aaf` | Finished | **true** | [task-481-Report.pdf](task-481-Report.pdf) |
| 482 | sympy__sympy-21596 | `110997fe18b9` | Finished | **true** | [task-482-Report.pdf](task-482-Report.pdf) |
| 483 | sympy__sympy-21612 | `b4777fdcef46` | Finished | **true** | [task-483-Report.pdf](task-483-Report.pdf) |
| 484 | sympy__sympy-21847 | `d9b18c518d64` | Finished | **true** | [task-484-Report.pdf](task-484-Report.pdf) |
| 485 | sympy__sympy-21930 | `de446c6d85f6` | Finished | **true** | [task-485-Report.pdf](task-485-Report.pdf) |
| 486 | sympy__sympy-22080 | `3f8c8c2377cb` | Finished | **true** | [task-486-Report.pdf](task-486-Report.pdf) |
| 487 | sympy__sympy-22456 | `a3475b3f9ac66` | Finished | **true** | [task-487-Report.pdf](task-487-Report.pdf) |
| 488 | sympy__sympy-22714 | `3ff4717b6aef` | Finished | **true** | [task-488-Report.pdf](task-488-Report.pdf) |
| 489 | sympy__sympy-22914 | `c4e836cdf73f` | Finished | **true** | [task-489-Report.pdf](task-489-Report.pdf) |
| 490 | sympy__sympy-23262 | `fdc707f73a65` | Finished | **true** | [task-490-Report.pdf](task-490-Report.pdf) |
| 491 | sympy__sympy-23413 | `10de1a18a0ef` | Finished | **true** | [task-491-Report.pdf](task-491-Report.pdf) |
| 492 | sympy__sympy-23534 | `832c24fec104` | Finished | **true** | [task-492-Report.pdf](task-492-Report.pdf) |
| 493 | sympy__sympy-23824 | `39de9a2698ad` | Finished | **true** | [task-493-Report.pdf](task-493-Report.pdf) |
| 494 | sympy__sympy-23950 | `88664e6e0b78` | Finished | **true** | [task-494-Report.pdf](task-494-Report.pdf) |
| 495 | sympy__sympy-24066 | `514579c655bf` | Finished | **true** | [task-495-Report.pdf](task-495-Report.pdf) |
| 496 | sympy__sympy-24213 | `e8c22f6eac73` | Finished | **true** | [task-496-Report.pdf](task-496-Report.pdf) |
| 497 | sympy__sympy-24443 | `809c53c07748` | Finished | **true** | [task-497-Report.pdf](task-497-Report.pdf) |
| 498 | sympy__sympy-24539 | `193e3825645d` | Finished | **true** | [task-498-Report.pdf](task-498-Report.pdf) |
| 499 | sympy__sympy-24562 | `b1cb676cf92d` | Finished | **true** | [task-499-Report.pdf](task-499-Report.pdf) |

Execution times range from 0m16s (task-434) to 39m56s (task-442) excluding task-424
(8h03m17s total, dominated by a host-reboot interruption ~04:13–11:13 UTC that wiped /tmp;
active solve and verification before and after the reboot); tasks 434–496 record
solve+verify spans only (positions 463, 464, 465 and 467 include session interruptions),
while tasks 497–499 record their reproduction-to-patch spans. Full
start/end timestamps per task are in [`TASK_ALLOCATION.md`](TASK_ALLOCATION.md)
and [`workspaces-tanim/`](workspaces-tanim/).

### Allocated but not started (position 500)

1 additional task has been allocated and their metadata collected and
verified against the official dataset, but **it has not been executed**. It
is documented as an allocation block — 1 × `sympy/sympy`
(position 500) — in
[`TASK_ALLOCATION.md`](TASK_ALLOCATION.md), with verbatim problem statements
in [`dataset-tanim/PROBLEM_STATEMENTS_421_500.md`](dataset-tanim/PROBLEM_STATEMENTS_421_500.md)
and machine-readable metadata in
[`dataset-tanim/TASK_METADATA_421_500.json`](dataset-tanim/TASK_METADATA_421_500.json).
All remaining entries carry execution status **Not Started**, verifier result **N/A**,
report filename **Pending**, publication status **Not Started** (positions 421–499 are
excepted — executed and published above).

## I. Reproduction Guide

1. **Clone this repository:**
   `git clone -b tanim git@github.com:mdtareqhasan/puku-swe-bench.git`
2. **Obtain the official dataset:** download `data/test-00000-of-00001.parquet`
   from
   [`princeton-nlp/SWE-bench_Verified`](https://huggingface.co/datasets/princeton-nlp/SWE-bench_Verified).
   Details in [`docs/REPRODUCIBILITY.md`](docs/REPRODUCIBILITY.md).
3. **Prepare a fresh task workspace:** clone `https://github.com/sphinx-doc/sphinx`
   and `git checkout <base_commit>` — the mapping is in
   [`workspaces-tanim/README.md`](workspaces-tanim/README.md).
4. **Run the Puku Agent benchmark:** open a fresh Puku Editor session and give
   the agent only the verbatim `problem_statement` from
   [`dataset-tanim/`](dataset-tanim/) (or the dataset row). Do not provide
   gold patches or hints.
5. **Execute relevant tests:** run the instance's FAIL_TO_PASS / PASS_TO_PASS
   tests (the official test patches used for each execution are preserved in
   `reports-tanim/evidence-<instance>/`) plus the relevant project suites;
   capture base-vs-fix A/B results.
6. **Run the authorized SWE-bench verifier (optional):** if you have the
   official harness available, run it exactly as documented in
   [`docs/REPRODUCIBILITY.md`](docs/REPRODUCIBILITY.md); its verdict is the
   only official `resolved` value.
7. **Generate a report:** use a `generate_report_*.py` script in
   [`dataset-tanim/`](dataset-tanim/) as the template.
8. **Publish the report:** commit the PDF to this repository's working branch
   and push, then verify the file is reachable on the remote.

## J. Limitations

- **Official verifier not run for positions 401–452.** The SWE-bench Docker
  evaluation harness was unavailable in those cycles, so no official `resolved`
  verdict exists for them and their values are honestly recorded as N/A.
  Positions 453–499 were run through the official harness and carry real
  `resolved: true` verdicts.
- **Repository sample.** The 99 executed tasks comprise 25
  `sphinx-doc/sphinx` and 74 `sympy/sympy` instances; results may not
  generalize to other repositories.
- **Python-version drift.** Several Sphinx suites carry pre-existing failures
  on newer Python versions; A/B comparison against the base commit was used to
  separate pre-existing failures from regressions.
- **Model telemetry not fully observable.** Model-effort and internal model
  configuration are not uniformly exposed by the editor UI and were not
  captured for every task.
- **Verifier infrastructure limits.** Network-dependent suites (linkcheck /
  extlinks) were excluded from regression comparisons as flaky.

## K. Future Work

- Execute the remaining allocated position 500 (1 `sympy/sympy` task)
  with Puku Agent.
- After reaching 100 tasks, extend toward earlier dataset blocks for broader
  repository coverage.
- Extend the official SWE-bench Docker harness usage (first used at position
  453) to the remaining allocated tasks so every future verdict is a real
  `resolved` value.
- Track uniform telemetry (model, effort, timing) per task in a structured
  results file.
- Add cross-repository diversity to reduce the single-project bias.

## L. Acknowledgements and References

- **SWE-bench framework:** [github.com/SWE-bench/SWE-bench](https://github.com/SWE-bench/SWE-bench)
- **Official dataset:**
  [princeton-nlp/SWE-bench_Verified](https://huggingface.co/datasets/princeton-nlp/SWE-bench_Verified)
- **Benchmarked repositories:** [sphinx-doc/sphinx](https://github.com/sphinx-doc/sphinx)
  and [sympy/sympy](https://github.com/sympy/sympy)

This is an independent evaluation project. It is not affiliated with,
endorsed by, or reviewed by the SWE-bench maintainers or Princeton University.
All benchmark outcomes reported here are the responsibility of this project.