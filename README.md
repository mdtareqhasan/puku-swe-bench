# Puku Editor — SWE-bench Verified Benchmark Results (branch: tareq)

- **Tester:** Md Tareq Hasan
- **Editor:** Puku Editor 1.110.33
- **Model (tester-supplied label):** Qwen 4
- **Suite:** SWE-bench Verified
- **Completed tasks:** #101–#121 (21 tasks, all django/django), each in an isolated workspace at its exact base commit, one task per fresh chat.

## Contents

- `reports/performance-test-report.md` — full methodology + results + agent performance assessment (start here)
- `reports/benchmark-summary.md` — generated benchmark summary
- `reports/results-summary.csv` — per-task status summary (task_number first column)
- `reports/docker-eval-progress.jsonl` — Docker verification checkpoint log
- `reports/individual/` — 21 individual task reports (task-number prefixed)
- `data/results.csv` — central results table (122 rows × 23 columns)
- `evidence/<instance_id>/` — changes.zip (zip-verified full project snapshot) + result-report.md per task; #101 adds official-report.json
- `workspaces/<instance_id>/` — result-report.md + fix.patch (the genuine code change per task)

## Key results

- All 21 tasks: genuine fixes (no gold patch / upstream diff used), tests verified inside the official SWE-bench Docker images.
- #101 django__django-13128: official harness run — FAIL_TO_PASS 7/7, PASS_TO_PASS 134/134, resolved=True.
- #118 django__django-13513: already fixed at base commit (honestly recorded, no code change).
- #108 django__django-13343: one container failure documented as a root-user environment artifact.
- Remaining scope #122–#200: pending.
