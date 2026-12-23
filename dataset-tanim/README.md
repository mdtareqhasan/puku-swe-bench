# dataset-tanim — Benchmark Dataset Materials

Provenance and retrieval information for the SWE-bench Verified dataset used in this
benchmark, plus the per-task extracts actually submitted to the agent.

## Official source

- Dataset: [`princeton-nlp/SWE-bench_Verified`](https://huggingface.co/datasets/princeton-nlp/SWE-bench_Verified)
  (mirror of the official `SWE-bench/SWE-bench_Verified` release on Hugging Face)
- Framework: [SWE-bench](https://github.com/SWE-bench/SWE-bench)
- File: `data/test-00000-of-00001.parquet` (split `test`, 500 rows)
- Retrieval: downloadable reproducibly from the Hugging Face dataset page; the local
  working copy (`swebench-verified.parquet`, ~6.3 MB) and its JSONL mirror
  (`swebench-verified-raworder.jsonl`, ~9.4 MB) are kept in the local benchmarking
  workspace (`workspaces`-side `dataset-tanim/` directory) and are intentionally
  **not** committed here to keep this repository lightweight. They can be re-downloaded
  from the official source at any time.

## Dataset ordering convention

The official dataset rows are stored sorted by `instance_id` (verified: the raw row
order equals lexicographic instance_id order across all 500 unique IDs). Allocation
positions 401–441 therefore correspond to the executed-and-published instances,
and positions 442–500 to the newly allocated (Not Started) instances listed in
[`../TASK_ALLOCATION.md`](../TASK_ALLOCATION.md).

## Contents of this directory

| File pattern | Purpose |
|---|---|
| `problem_statement_<NNNN>.txt` | Verbatim original problem statement extracted from the official dataset for each task whose statement was mirrored locally (10 tasks: 8120, 8265, 8269, 8459, 8475, 8548, 8551, 8593, 9461, 9591). For every task the complete statement was taken verbatim from the dataset; the full 500-row source is reproducible from the official dataset. |
| `test_patch_<NNNN>.diff` | Official `test_patch` field extracted verbatim from the dataset for tasks where the test patch was mirrored locally (10 tasks). Used to run the official FAIL_TO_PASS / PASS_TO_PASS tests where noted in the reports. |
| `generate_report_<NNNN>.py` | The reportlab generator script used to produce each task's PDF report, kept for reproducibility of the report documents. |
| `TASK_METADATA_421_500.json` | Machine-readable metadata for the newly allocated positions 421–500 (80 tasks): instance ID, repository, issue number, base commit, verbatim problem statement (+ sha256), FAIL_TO_PASS / PASS_TO_PASS identifiers, test-patch presence flag, and per-task verification notes. Allocation/metadata only — these tasks have NOT been executed. |
| `PROBLEM_STATEMENTS_421_500.md` | Human-readable verbatim problem statements for positions 421–500, delimited per instance ID. Byte-exact copies of the official dataset values (including original line endings). |

## Extraction method

All metadata (instance IDs, base commits, problem statements, test patches,
FAIL_TO_PASS/PASS_TO_PASS lists) were read verbatim from the official dataset rows.
The parquet could not be parsed in the benchmarking environment (pyarrow/pandas
unavailable), so a row-order-preserving JSONL mirror of the same dataset was used as
the extraction source; the parquet row order was separately verified to match.

No gold patches, reference solutions, or upstream fix commits were consulted while
solving any task.