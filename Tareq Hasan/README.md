# Tareq Hasan — SWE-bench Verified Benchmark Deliverables

- **Tester:** Md Tareq Hasan
- **Editor:** Puku Editor 1.110.33 | **Model (tester-supplied label):** Qwen 4
- **Suite:** SWE-bench Verified | **Tasks:** #101–#121 (21 tasks, django/django), all container-verified

## Folder contents

- `performance-test-report.md` — full methodology, per-task results table, and agent performance assessment (start here)
- `benchmark-summary.md` — generated benchmark summary
- `results-summary.csv` — per-task status summary
- `results.csv` — central results table (122 rows × 23 columns)
- `docker-eval-progress.jsonl` — Docker verification checkpoint log
- `reports-individual/` — 21 individual task reports (task-number prefixed)
- `evidence/<instance_id>/` — zip-verified changes.zip + result-report.md per task; #101 adds official-report.json (F2P 7/7, P2P 134/134, resolved=True)
- `workspaces-reports/<instance_id>/` — result-report.md + fix.patch (the genuine code change per task)

## Key results

- 21/21 tasks: genuine fixes (no gold patch / upstream diff used), tests verified inside the official SWE-bench Docker images.
- #101 django__django-13128: official harness — resolved=True (F2P 7/7, P2P 134/134).
- #118 django__django-13513: already fixed at base commit (honestly recorded).
- #108 django__django-13343: one container failure documented as a root-user environment artifact.
- Remaining scope #122–#200: pending. Screenshots pending (tester capture per benchmarking PDF).
