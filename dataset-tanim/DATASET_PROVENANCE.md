# Dataset Provenance — Positions 421–500 Metadata Collection

## Sources

| Item | Value |
|---|---|
| Official dataset | [princeton-nlp/SWE-bench_Verified](https://huggingface.co/datasets/princeton-nlp/SWE-bench_Verified) (official SWE-bench Verified release on Hugging Face) |
| Framework reference | [SWE-bench](https://github.com/SWE-bench/SWE-bench) |
| File | `data/test-00000-of-00001.parquet`, split `test`, 500 rows |
| Local extraction source | `swebench-verified-raworder.jsonl` — a row-order-preserving JSONL mirror of the official parquet (the parquet itself is not committed; both are reproducible from the official source) |
| Ordering convention | Dataset rows are stored in lexicographic `instance_id` order (verified: raw row order == sorted(instance_id) across all 500 unique IDs). Allocation positions are 1-based indices into this order. |
| Extraction date (UTC) | 2026-12-23 |

## Verification performed for each of the 80 tasks

1. Instance ID present in the official dataset (500 unique IDs; no duplicates anywhere in allocation 401–500).
2. Repository (`repo` field) read verbatim from the dataset row.
3. Base commit existence checked via HTTP HEAD against `https://github.com/<repo>/commit/<sha>` — **80/80 returned HTTP 200**.
4. `problem_statement`, `FAIL_TO_PASS`, and `environment_setup_commit` confirmed non-empty; values preserved byte-for-byte (76 statements contain CRLF line endings from the source and were kept exactly as-is).
5. `PASS_TO_PASS` recorded verbatim; one task (`sphinx-doc__sphinx-9711`, position 425) has an empty `[]` list in the official row — noted explicitly, never filled in or guessed.
6. `test_patch` presence confirmed for all 80 rows (the patches themselves are intentionally NOT copied into this repository to keep it lightweight; they are retrievable from the official dataset at execution time).

## Unresolved metadata issues

- None blocking. One documented quirk: position 425 (`sphinx-doc__sphinx-9711`) has an empty official PASS_TO_PASS list.

## Field policy

Official dataset values are preserved exactly. Gold reference patches (`patch` fields) were deliberately excluded from this repository per benchmark integrity rules. No unofficial or third-party task lists were used. **No benchmark task was executed as part of this collection.**
