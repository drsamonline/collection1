# Questions waiting on the owner

**0 open.** Rendered from [`coverage.json`](coverage.json) by `python3 tools/build-coverage.py`.

The `question` field on a repository is the only place a question lives; `tools/check-progress.py` fails when this file and that field disagree. **To answer one, edit the field or remove it, then re-run the generator** — do not edit this table, because the next run overwrites it and the answer would be lost.

| # | Repository | Question | Coverage status | Gate still red |
|---|---|---|---|---|

**A question is not a failure.** Each one is a decision this sweep could not make on the
owner's behalf — a licence only he can name, a number only he knows, a build layout only he
can confirm. Every repository that carries one has had everything else fixed: the asset
manifest, the runner, the count, the licence line. The gate that stays red is the one the
answer unblocks.
