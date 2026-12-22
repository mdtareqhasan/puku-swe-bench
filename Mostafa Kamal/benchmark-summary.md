# Puku Editor on SWE-bench Verified — Mostafa Kamal

**Assigned range:** tasks 201–300 (dataset order) · **Tested so far:** 2 · **Editor:** Puku 1.110.33 · **Model:** Qwen 4

## Scoreboard

**2 task(s) executed so far.** This list grows as more tasks are tested.

| Metric | Value |
|---|---|
| ✅ Resolved (official Docker grading) | **1** |
| ❌ Unresolved | **0** |
| ⚠️ Error / Timed out / Blocked | **1** |
| Pass rate (resolved ÷ executed) | **50%** |
| Unaided runs (no upstream-fix lookup) | 2 of 2 |
| Average time per executed task | 4m 55s |

> A task counts as passed only when the official SWE-bench Docker harness reports `resolved: True`. The editor saying "fixed" is not a pass.

## Task board

| # | Task | Grade | Fail→Pass | Pass→Pass | Time | Lookup | Report |
|---:|---|:---:|:---:|:---:|---:|:---:|:---:|
| 201 | `django__django-15572` | ✅ Resolved | 1/1 | 10/10 | ~3m (approx) | no | [open report](proof-of-work/201-django__django-15572/report.md) |
| 202 | `django__django-15629` | ⚠️ Error | N/A | N/A | 6m 51s | no | [open report](proof-of-work/202-django__django-15629/report.md) |

## Method

- One attempt per task, fresh chat, original prompt only, no hints or retries.
- Fix exported as `git diff` and graded with `swebench.harness.run_evaluation` in Docker.
- Times are UTC; each task's screenshots, patch and grading data are in `proof-of-work/<task>-<instance_id>/`.
