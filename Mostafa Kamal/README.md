<h1 align="center">Puku Editor × SWE-bench Verified</h1>
<p align="center"><b>Mostafa Kamal</b> · tasks 201–300 · isolated, independently graded runs</p>

<p align="center">
  <img alt="Tasks" src="https://img.shields.io/badge/Tasks-201%E2%80%93300-blue?style=for-the-badge">
  <img alt="Editor" src="https://img.shields.io/badge/Editor-Puku%201.110.33-informational?style=for-the-badge">
  <img alt="Model" src="https://img.shields.io/badge/Model-Qwen%204%20High-purple?style=for-the-badge">
  <img alt="Grading" src="https://img.shields.io/badge/Grading-Official%20Docker%20harness-success?style=for-the-badge">
  <img alt="Isolation" src="https://img.shields.io/badge/Runs-Separate%20Linux%20user-orange?style=for-the-badge">
</p>

> [!IMPORTANT]
> A task is **passed only when the official SWE-bench Docker harness reports `resolved: True`**. The editor saying "fixed" is never counted, and failures are recorded rather than retried.

## Where to look

| I want to… | Open |
|---|---|
| See the scoreboard and every tested task | [benchmark-summary.md](benchmark-summary.md) |
| Read one task in full (grading, patch, screenshots) | `proof-of-work/<task>-<instance_id>/report.md` |
| See discarded runs and why | [invalid-attempts/](invalid-attempts/) |

## Test setup

| Item | Value |
|---|---|
| Machine | Kali Linux installed on a dedicated SSD (not a VM) |
| Editor | Puku Editor 1.110.33 (staging build) |
| Model | Qwen 4, effort **High** as shown in the model picker |
| Benchmark | SWE-bench Verified (Hugging Face `SWE-bench/SWE-bench_Verified`), dataset order |
| Grader | `swebench.harness.run_evaluation` running in Docker |

## How every run is kept clean

The editor runs with **Run Everything** enabled, so it can execute commands without asking. That is why it only ever runs inside a locked-down account.

```text
 NORMAL ACCOUNT                    USER "bench"                      DROP FOLDER
┌────────────────────┐          ┌────────────────────────┐        ┌──────────────────┐
│ 1. download task   │          │ 2. Puku edits the repo │        │ fix.diff         │
│    prompt + repo   │ ───────▶ │    fresh chat,         │ ─────▶ │ screenshots      │
│    at base commit  │          │    original prompt     │        │ timing           │
└────────────────────┘          └────────────────────────┘        └────────┬─────────┘
                                                                           │
                    GITHUB                          NORMAL ACCOUNT         ▼
              ┌──────────────────┐             ┌──────────────────────────────────┐
              │ 5. report.md and │ ◀────────── │ 3. official Docker grading       │
              │    summary pushed│             │ 4. report + summary generated    │
              └──────────────────┘             └──────────────────────────────────┘
```

| Layer | What it does | Why it matters |
|---|---|---|
| Separate user `bench` | The editor is used only in this account: no `sudo`, not in the `docker` group, no personal files, keys or browser sessions | A runaway command cannot touch real data |
| Locked home folder | The normal account's home is `chmod 700` | `bench` cannot read it |
| Clean workspace per task | `git init` + `git fetch --depth 1` of the task's `base_commit` | The upstream fix is not in the history |
| Gold patch never opened | The dataset's `patch` and `test_patch` fields are not read | The answer and the tests stay hidden |
| Fresh chat per task | Only the original `prompt.txt` is pasted | No hints, no carried-over context |
| One-way hand-over | `bench` writes results to a drop folder; grading happens in the normal account | The editor never grades itself |

> [!NOTE]
> **Planned extra isolation (not in effect yet):** running on a second Kali user, or a separate machine, that is reset between batches so no chat history, remembered folders or caches carry over. When this is done it will be recorded here and in the affected reports.

## Procedure per task

1. **Download** the task: prompt plus the repo at its base commit.
2. **Open** the task's `repo` folder in Puku as `bench` and confirm the folder name in Puku's bottom bar.
3. **Start** a new chat, check the model and Run Everything, paste the prompt, press Send. The timer and the first screenshot start at Send.
4. **Wait** without hints, approvals or retries. At the end the second screenshot and `fix.diff` are saved.
5. **Grade** with the Docker harness and generate the report and the summary.

<details>
<summary><b>Screenshot naming</b></summary>

The first screenshot is named after the task, the rest count up: `202.png`, `202.1.png`, `202.2.png`, …

</details>

## Rules followed

- [x] One attempt per task, fresh chat, original prompt only
- [x] No hints, edits or retries to chase a pass
- [x] Lookup of the upstream fix is recorded; such a run is excluded from unaided scores
- [x] Times in UTC
- [x] Mistakes in setup are disclosed, never deleted

## Folder map

```text
Mostafa Kamal/
├── README.md                  this page
├── benchmark-summary.md       scoreboard + task board
├── proof-of-work/
│   └── <task>-<instance_id>/  report.md · screenshots · fix.diff · official-report.json
└── invalid-attempts/          runs discarded because of a setup mistake
```

## Incident log

> [!WARNING]
> Setup mistakes are listed here on purpose. They are not model results.

| Task | What happened | Handling |
|---|---|---|
| 202 `django__django-15629` | First attempt (2026-12-22, about 13:06–13:13 UTC) ran with Puku still open on the previous task's folder (`task201/repo`). The task's own repo was never modified, so the patch was empty, and the screenshots show the wrong folder in Puku's bottom bar. | **Invalid — wrong workspace**, not a model failure. Evidence kept in `invalid-attempts/`. The run script now warns on an empty patch and reminds the tester to check the folder name before Send. Re-run status is shown in the [summary](benchmark-summary.md). |

## Models used

| Tasks | Model | Effort | Why |
|---|---|---|---|
| 204–273, 296–300 | Qwen 4 | High | the assigned model; confirmed from the editor's own chat log (`or-qwen4-35b-a3b`) |
| 274–295 | Opus 4.8 | Auto | Qwen 4 disappeared from Puku's model picker before these tasks could run; the picker then offered only Puku-ai 2.8, Puku-ai 2.7, Opus 4.8 and DeepSeek-Flash |
| 201–203 | not verified as Qwen 4 | - | 202 and 203 ran on Puku-ai 2.8 per the chat log, 201 has no log; to be re-run with Qwen 4 |

Runs from 204 on used an automated UI flow: the model is selected by clicking and then confirmed by image comparison of the chat box before the prompt is sent. Every task folder also holds `agent-trace.md`, read from the editor's chat log, which records the model id and flags any web/fetch or upstream-lookup activity.
