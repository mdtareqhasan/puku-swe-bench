# workspaces-tanim — Workspace Index & Reconstruction Guide

The benchmark was executed in fresh, per-task workspaces: a full clone of the
instance repository checked out at its official base commit.
The complete workspaces (including virtual environments and full test logs,
~4.7 GB total) are kept **locally** in the benchmarking machine under
`workspaces-tanim/task-<NNN>/` and are intentionally **not committed** to this
repository — they are duplicated clones of a public repository plus venvs,
which `.gitignore` excludes.

## Task → Workspace mapping

Each workspace directory is named `task-<NNN>` (NNN = dataset position 401–500).
Execution start/end timestamps are captured in the workspace evidence and in
[`../TASK_ALLOCATION.md`](../TASK_ALLOCATION.md) (UTC, ISO 8601).

| Task | Instance ID | Base commit | Instance issue |
|---|---|---|---|
| task-401 | sphinx-doc__sphinx-8120 | `795747bdb6b8fb7d717d5bbfc2c3316869e66a73` | sphinx-doc#8120 |
| task-402 | sphinx-doc__sphinx-8265 | `b428cd2404675475a5c3dc2a2b0790ba57676202` | sphinx-doc#8265 |
| task-403 | sphinx-doc__sphinx-8269 | `1e2ccd8f0eca0870cf6f8fce6934e2da8eba9b72` | sphinx-doc#8269 |
| task-404 | sphinx-doc__sphinx-8459 | `68aa4fb29e7dfe521749e1e14f750d7afabb3481` | sphinx-doc#8459 |
| task-405 | sphinx-doc__sphinx-8475 | `3ea1ec84cc610f7a9f4f6b354e264565254923ff` | sphinx-doc#8475 |
| task-406 | sphinx-doc__sphinx-8548 | `dd1615c59dc6fff633e27dbb3861f2d27e1fb976` | sphinx-doc#8548 |
| task-407 | sphinx-doc__sphinx-8551 | `57ed10c68057c96491acbd3e62254ccfaf9e3861` | sphinx-doc#8551 |
| task-408 | sphinx-doc__sphinx-8593 | `07983a5a8704ad91ae855218ecbda1c8598200ca` | sphinx-doc#8593 |
| task-409 | sphinx-doc__sphinx-8595 | `b19bce971e82f2497d67fdacdeca8db08ae0ba56` | sphinx-doc#8595 |
| task-410 | sphinx-doc__sphinx-8621 | `21698c14461d27933864d73e6fba568a154e83b3` | sphinx-doc#8621 |
| task-411 | sphinx-doc__sphinx-8638 | `4b452338f914d4f6b54704222d70ae8a746e3db5` | sphinx-doc#8638 |
| task-412 | sphinx-doc__sphinx-8721 | `82ef497a8c88f0f6e50d84520e7276bfbf65025d` | sphinx-doc#8721 |
| task-413 | sphinx-doc__sphinx-9229 | `876fa81e0a038cda466925b85ccf6c5452e0f685` | sphinx-doc#9229 |
| task-414 | sphinx-doc__sphinx-9230 | `567ff22716ac258b9edd2c1711d766b440ac0b11` | sphinx-doc#9230 |
| task-415 | sphinx-doc__sphinx-9258 | `06107f838c28ab6ca6bfc2cc208e15997fcb2146` | sphinx-doc#9258 |
| task-416 | sphinx-doc__sphinx-9281 | `8ec06e9a1bd862cd713b9db748e039ccc7b3e15b` | sphinx-doc#9281 |
| task-417 | sphinx-doc__sphinx-9320 | `e05cef574b8f23ab1b57f57e7da6dee509a4e230` | sphinx-doc#9320 |
| task-418 | sphinx-doc__sphinx-9367 | `6918e69600810a4664e53653d6ff0290c3c4a788` | sphinx-doc#9367 |
| task-419 | sphinx-doc__sphinx-9461 | `939c7bb7ff7c53a4d27df067cea637540f0e1dad` | sphinx-doc#9461 |
| task-420 | sphinx-doc__sphinx-9591 | `9ed054279aeffd5b1d0642e2d24a8800389de29f` | sphinx-doc#9591 |
| task-459 | sympy__sympy-16886 | `c50643a49811e9fe2f4851adff4313ad46f7325e` | sympy/sympy#16886 |
| task-495 | sympy__sympy-24066 | `514579c655bf22e2af14f0743376ae1d7befe345` | sympy/sympy#24066 |
| task-496 | sympy__sympy-24213 | `e8c22f6eac7314be8d92590bfff92ced79ee03e2` | sympy/sympy#24213 |
| task-497 | sympy__sympy-24443 | `809c53c077485ca48a206cee78340389cb83b7f1` | sympy/sympy#24443 |
| task-498 | sympy__sympy-24539 | `193e3825645d93c73e31cdceb6d742cc6919624d` | sympy/sympy#24539 |
| task-499 | sympy__sympy-24562 | `b1cb676cf92dd1a48365b731979833375b188bf2` | sympy/sympy#24562 |
| task-500 | sympy__sympy-24661 | `a36caf5c74fe654cedc488e8a8a05fad388f8406` | sympy/sympy#24661 |

## Reconstructing any workspace

Every workspace is reconstructible from public information:

```bash
git clone <repository-url> task-<NNN>
cd task-<NNN>
git checkout <base-commit>   # exact repository and SHA from TASK_ALLOCATION.md
python -m venv .venv         # or: uv venv (tasks 413–420 used Python 3.9.25)
.venv/bin/pip install -e .   # plus py39-compatible pins for sphinx test deps
```

Lightweight per-task artifacts that are committed instead of the full
workspaces live in [`../reports-tanim/`](../reports-tanim/): the exact
agent-produced source patch (`agent-patch-<NNNN>.diff`), per-task evidence,
and change-set ZIPs for each task.