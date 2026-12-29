# Questions waiting on the owner

**10 open.** Rendered from [`coverage.json`](coverage.json) by `python3 tools/build-coverage.py`.

The `question` field on a repository is the only place a question lives; `tools/check-progress.py` fails when this file and that field disagree. **To answer one, edit the field or remove it, then re-run the generator** — do not edit this table, because the next run overwrites it and the answer would be lost.

| # | Repository | Question | Coverage status | Gate still red |
|---|---|---|---|---|
| 1 | **neon-runner** | drop the shields.io counters, move them to the README, or declare the exception in GATE.json | checked | links, claims |
| 2 | **open-materia-medica** | is the root `remedies/` a leftover or the source of a build? `docs/STALE-COPY-remedies.md` sets out both readings, and 15,140 references depend on the answer | exempt | — |
| 3 | **planner-pro** | is `docs/play/` built from a source or hand-copied? It decides where the 15-reference link fix belongs | checked | links, claims |
| 4 | **remedy-relationship-explorer** | which two files does `docs/index.html` mean, and should the five badges be drawn locally? | checked | links |
| 5 | **skin-case-tracker** | drop the shields.io counters, move them to the README, or declare the exception in GATE.json | checked | links |
| 6 | **smartnote-scheduler** | pin vite to 5, add `legacy-peer-deps`, or commit a lockfile? The suite cannot install without one of the three | checked | claims |
| 7 | **smlz** | counts stay out of the documentation (check_docs.py forbids one) or one stated count is allowed in the README so gate-kit's claims check can read it? | checked | claims |
| 8 | **the-symphony-companion** | drop the shields.io counters, move them to the README, or declare the exception in GATE.json — and say what the two files the page asks for should be | checked | links |
| 9 | **unstoppable-mind-companion** | drop the shields.io counters, move them to the README, or declare the exception in GATE.json | checked | links, claims |
| 10 | **whispering-body-first-aid** | drop the shields.io counters, move them to the README, or declare the exception in GATE.json | checked | links |

**A question is not a failure.** Each one is a decision this sweep could not make on the
owner's behalf — a licence only he can name, a number only he knows, a build layout only he
can confirm. Every repository that carries one has had everything else fixed: the asset
manifest, the runner, the count, the licence line. The gate that stays red is the one the
answer unblocks.
