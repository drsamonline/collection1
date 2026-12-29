# Questions waiting on the owner

**20 open.** Rendered from [`coverage.json`](coverage.json) by `python3 tools/build-coverage.py`.

The `question` field on a repository is the only place a question lives; `tools/check-progress.py` fails when this file and that field disagree. **To answer one, edit the field or remove it, then re-run the generator** — do not edit this table, because the next run overwrites it and the answer would be lost.

| # | Repository | Question | Coverage status | Gate still red |
|---|---|---|---|---|
| 1 | **ai-bridge** | what should step 1 of the debate diagram say, given that no build status was measured? | checked | links, claims |
| 2 | **All4ONE** | what shipped in 4.2.0 and 4.3.0? VERSION is 4.3.0 and the changelog's newest heading is 4.1.0 | checked | meta |
| 3 | **bmi-bmr-tdee-macros-fluid-calculator** | the build strips an a11y comment that the committed docs/play/index.html carries (the rule survives). Keep the comment in the source and let the build drop it, or teach the build to keep it? | checked | — |
| 4 | **book-kit** | what are `concept.svg`, `support-portrait.jpg` and `upi-qr.svg`, and under what licence? They are declared `unverified`, which the assets gate refuses | exempt | — |
| 5 | **drsohil-site** | which LICENSE, and which TypeScript runner? The repository carries no licence file and its `.test.ts` files have no runner | exempt | — |
| 6 | **holistic** | is `docs/play/` and `landing/` built from a source or hand-copied? It decides where the 27-reference link fix belongs | checked | links |
| 7 | **keygen** | an admin token for branch protection — this token gets 403 on the protection API | exempt | — |
| 8 | **kinemorph** | is `docs/play/` built from a source or hand-copied? It decides where the 14-reference link fix belongs | checked | links, claims |
| 9 | **musicgen** | is `docs/play/` built from a source or hand-copied? It decides where the 7-reference link fix belongs | checked | links |
| 10 | **neon-engine** | drop the shields.io counters, move them to the README, or declare the exception in GATE.json | checked | links |
| 11 | **neon-runner** | drop the shields.io counters, move them to the README, or declare the exception in GATE.json | checked | links, claims |
| 12 | **open-materia-medica** | is the root `remedies/` a leftover or the source of a build? `docs/STALE-COPY-remedies.md` sets out both readings, and 15,140 references depend on the answer | exempt | — |
| 13 | **planner-pro** | is `docs/play/` built from a source or hand-copied? It decides where the 15-reference link fix belongs | checked | links, claims |
| 14 | **remedy-relationship-explorer** | which two files does `docs/index.html` mean, and should the five badges be drawn locally? | checked | links |
| 15 | **skin-case-tracker** | drop the shields.io counters, move them to the README, or declare the exception in GATE.json | checked | links |
| 16 | **smartnote-scheduler** | pin vite to 5, add `legacy-peer-deps`, or commit a lockfile? The suite cannot install without one of the three | checked | claims |
| 17 | **smlz** | counts stay out of the documentation (check_docs.py forbids one) or one stated count is allowed in the README so gate-kit's claims check can read it? | checked | claims |
| 18 | **the-symphony-companion** | drop the shields.io counters, move them to the README, or declare the exception in GATE.json — and say what the two files the page asks for should be | checked | links |
| 19 | **unstoppable-mind-companion** | drop the shields.io counters, move them to the README, or declare the exception in GATE.json | checked | links, claims |
| 20 | **whispering-body-first-aid** | drop the shields.io counters, move them to the README, or declare the exception in GATE.json | checked | links |

**A question is not a failure.** Each one is a decision this sweep could not make on the
owner's behalf — a licence only he can name, a number only he knows, a build layout only he
can confirm. Every repository that carries one has had everything else fixed: the asset
manifest, the runner, the count, the licence line. The gate that stays red is the one the
answer unblocks.
