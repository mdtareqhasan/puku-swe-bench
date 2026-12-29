# Reproducibility

How to reproduce this benchmark end to end.

## 1. Clone this repository

```bash
git clone -b tanim git@github.com:mdtareqhasan/puku-swe-bench.git
cd puku-swe-bench
```

## 2. Obtain the official dataset

Download `data/test-00000-of-00001.parquet` (split `test`, 500 rows) from
[`princeton-nlp/SWE-bench_Verified`](https://huggingface.co/datasets/princeton-nlp/SWE-bench_Verified)
(e.g. via `huggingface_hub` or the dataset page's "Download" button).

```python
from huggingface_hub import hf_hub_download
path = hf_hub_download(
    repo_id="princeton-nlp/SWE-bench_Verified",
    filename="data/test-00000-of-00001.parquet",
    repo_type="dataset",
)
```

Rows are in lexicographic `instance_id` order; positions 401–500 (1-based)
are this benchmark's allocation (positions 401–495 executed so far).

## 3. Prepare a fresh task workspace

```bash
git clone <repository-url> task-<NNN>
cd task-<NNN>
git checkout <base_commit>   # repository and full SHA: TASK_ALLOCATION.md
```

Environment per task block:

- Tasks 401–412: system/venv Python available in the benchmarking environment.
- Tasks 413–420: Python 3.9.25 (uv-managed venv), docutils 0.17.1, and
  py39-compatible sphinx test dependency pins — the base Sphinx code requires
  Python ≤ 3.9.

Install the project in editable mode plus test dependencies
(`pip install -e . && pip install pytest`, plus the pins noted per task in
`TASK_ALLOCATION.md`).

## 4. Run the Puku Agent benchmark

Open a fresh Puku Editor session. Give the agent **only** the verbatim
`problem_statement` of the instance (mirrored locally for selected tasks under
`dataset-tanim/problem_statement_<NNNN>.txt`; extract any instance verbatim
from the dataset otherwise). Do not supply gold patches, hints, or upstream fix
commits.

## 5. Execute relevant tests

Run the instance's FAIL_TO_PASS / PASS_TO_PASS tests. The official `test_patch`
used for each executed task is preserved under
`reports-tanim/evidence-<instance>/`; selected historical mirrors also remain
in `dataset-tanim/`. Run the relevant project suites and capture base-vs-fix
A/B results using `git stash` to compare failure sets.

## 6. Run the authorized SWE-bench verifier (optional)

Only the official Docker evaluation harness
([SWE-bench](https://github.com/SWE-bench/SWE-bench)) produces the official
`resolved` verdict. It was unavailable for positions 401–452, whose values are
N/A. Positions 453–495 were run through swebench 5.0.2 and carry actual harness
verdicts. Run the harness per its official instructions and record its output
verbatim for any new task.

## 7. Generate a report

Use a `dataset-tanim/generate_report_<NNNN>.py` script as the template
(reportlab-based); keep the generator alongside the PDF.

## 8. Publish

Commit the PDF to the working branch, push, and verify the file is reachable
on the remote (byte-identical check recommended). Record the publication
commit hash in the manifest.

## Full local workspaces

The complete workspaces (with venvs and full logs) live on the benchmarking
machine under `workspaces-tanim/task-<NNN>/` and are not committed; they are
reconstructible from steps 2–3 above.