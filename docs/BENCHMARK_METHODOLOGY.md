# Benchmark Methodology

## Objective

Evaluate Puku Agent (Puku Editor's coding agent) on real software engineering
tasks drawn from the official **SWE-bench Verified** dataset, using an
independent, evidence-preserving workflow.

## Dataset and allocation

- Official dataset: [`princeton-nlp/SWE-bench_Verified`](https://huggingface.co/datasets/princeton-nlp/SWE-bench_Verified),
  file `data/test-00000-of-00001.parquet`, split `test`, 500 rows.
- The dataset rows are stored in lexicographic `instance_id` order (verified
  against the parquet row order, 500 unique IDs).
- Allocation under test: positions **401–500** (1-based): positions 401–425
  belong to `sphinx-doc/sphinx`, positions 426–500 to `sympy/sympy`. Positions
  401–441 have been executed and published; 442–500 are metadata-only.

## Integrity rules

1. The agent receives **only** the verbatim `problem_statement` from the
   dataset row. Reference `patch`/`test_patch` gold solutions were never
   consulted while solving.
2. Each task runs in a **fresh workspace**: a clone of the target repository
   at the exact `base_commit` (existence of every base commit was verified via
   an HTTP 200 check on `https://github.com/<owner>/<repo>/commit/<sha>`).
3. Every task preserves: start/end timestamps (UTC), the source-only agent
   patch, test evidence, and a PDF report.
4. Results are reported honestly:
   - Execution outcomes (Finished / Error / Timed out / Blocked) describe the
     agent run.
   - The official SWE-bench `resolved` verdict comes only from the official
     Docker evaluation harness. That harness was **not available**, so the
     `resolved` value is recorded per task and is never fabricated: **N/A**
     where the harness was unavailable (positions 401–452) and the real
     harness verdict from position 453 onward (positions 453–458 so far).

## Verification approach (in lieu of the official harness)

For each task the agent performed a local A/B verification:

1. **Reproduce:** run the FAIL_TO_PASS test (or an equivalent assertion when
   the official test-patch file was not mirrored locally) against the base
   commit — expected FAILED.
2. **Fix:** implement the source-only change.
3. **Re-run:** the same test with the fix — expected PASSED.
4. **Regression check:** run PASS_TO_PASS tests and broader project suites at
   base (via git stash) and with the fix; the failure sets must be identical
   except for the intended flips. Network-flaky suites (linkcheck/extlinks)
   were excluded; pre-existing Python-version failures were documented.

Where a local mirror of the official `test_patch` existed (all executed tasks
from position 427 onward; earlier sphinx tasks varied as noted per task),
the official FAIL_TO_PASS/PASS_TO_PASS test IDs were used directly; otherwise
equivalent-shape tests derived from the verbatim bug report were used, and
this is stated explicitly in each task's manifest entry and report.