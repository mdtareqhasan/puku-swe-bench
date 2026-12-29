# Result Classification

Two independent axes are recorded per task. Conflating them would misrepresent
the benchmark; this document defines both.

## Axis 1 — Execution outcome

Describes what happened during the Puku Agent run itself:

| Outcome | Definition |
|---|---|
| **Finished** | The agent completed its run, produced a source patch, and captured test evidence. |
| **Error** | The agent run crashed or hit an unrecoverable error before completing. |
| **Timed out** | The run exceeded its time budget without completing. |
| **Blocked** | The task could not be attempted (e.g. environment, permissions, or infrastructure block). An earlier blocked cycle for task-401 was later superseded by a finished run; the manifest records the supersession. |

For the 100 executed tasks: **100 Finished, 0 Error, 0 Timed out, 0 Blocked**
(final recorded runs).

## Axis 2 — Verifier result (official `resolved`)

In SWE-bench, `resolved` is produced by the **official Docker evaluation
harness**: apply the model patch to the base commit, apply the instance's test
patch, run the evaluation script, and mark the instance resolved only if all
FAIL_TO_PASS tests pass and all PASS_TO_PASS tests still pass.

**The official harness was unavailable for the earlier cycles.** Therefore:

- `resolved = N/A` for positions 401–452, where the official harness was
  unavailable; position 453 onward carries the real harness verdict
  (`resolved: true` for positions 453–500).
- N/A is never reported as success, failure, or "resolved".
- No verifier result anywhere in this repository is fabricated.

## Supporting local evidence (not the official verdict)

Per task, the reports document:

1. F2P evidence — the target test FAILED at the base commit and PASSED with
   the fix (git-stash A/B where the official test patch was not mirrored).
2. P2P evidence — the instance's pass-to-pass tests green with the fix.
3. Regression evidence — full project-suite failure sets identical at base and
   with the fix (modulo documented pre-existing Python-version failures and
   excluded network-flaky suites).

This evidence supports "the fix works and breaks nothing measurable locally";
it does **not** constitute the official SWE-bench verdict.