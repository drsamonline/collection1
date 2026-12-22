# Session state — 2026-12-21 (end of session)

**Read this first, then `PLAN-INTEGRATION.md` Part 4 (the checklist, which is the authority for what
is open), then Part 10 (the re-plan), then `PROGRESS.md` (what was done and the evidence).**

## The numbers, derived rather than written

| | |
|---|---|
| Tasks | **56 of 72 closed** (55 shipped + 1 cancelled), 16 open |
| Phase split | P0 13/13 · P1 26/35 · P2 14/20 · P3 3/4 |
| The count gate | `python3 tools/check-progress.py` — derives every count from Part 4's checkboxes and refuses to let the three documents disagree |
| Coverage | `coverage.json` — one line per repository; `python3 tools/build-coverage.py` renders and verifies it |
| Waiting on you | [`OWNER-QUESTIONS.md`](OWNER-QUESTIONS.md) — **19 open**, rendered from the `question` field, never typed |
| Fleet | **235 repositories** |
| Checked by `gate-kit` | **112 (48%)** — derived from `coverage.json` |
| Not run | **123** — 111 exempt with a reason, 12 pending, **all 12 blocked on a toolchain** |

## What this session did (2026-12-19 → 21)

| Area | Outcome |
|---|---|
| P2-05, P2-06 | `Terminal` `a5098e7` (pane tree + keymap, 48 assertions; the binary is Rust and not built), `data-workbench` `8d1b3d1` (CSV/TSV/JSON, documented SQL subset, SVG chart, 56 assertions) |
| P2-19 | badges drawn locally in i18n-kit, dashboard, profile-kit, HMS, CLDR, The_Browser, open-materia-medica, MATERIA-MEDICA-BUILDER, neon-games, MyChrome, SmartNotes, TTB, aethelgard-games, UWO |
| P2-20 | `ClinicDesk` `ef2376c` and `Homeopathy` `f97cdbc` recorded as siblings, with the content rule |
| P2-17 | **30 increments, the thirtieth R1's first six batches**: 43 repositories run, 38 fixed and pushed, 2 suites that had been red since the sponsor block, 1 README count in a shape no check could read, 1 broken self-test, and coverage moved out of the prose into `coverage.json` where the checker derives it. Before that, **29 increments**: `gate-kit` went from five checks to five checks that read the fleet's dialects — a worker's list name, a changelog's heading format, a suite's language and both Python test conventions, a dev dependency, four licence families and two grants written in prose, a template placeholder, a test corpus, an application's own URL scheme, `%sveltekit.assets%`, a GATE.json runner override, and `GATE.json` itself as a way for a repository to declare what is not a page |
| P2-18 | `check-sw` in a2z, NIDHI, smlz, abhilekh; found `chce-wasm.js` uncached in a2z, five files uncached in NIDHI, `repertory-kit.js` and `licence-pubkey.js` uncached in all three abhilekh copies |
| The biggest finds | `LARGE_GLOBE`: **20,680 internal links missing `.html`** across 1,056 pages. `smartbill-app`: an **offline-first** billing app loading Tailwind and Vue **from CDNs**. `HMS`: a tests badge **1,028 tests out of date** and four tests pinning a stale migration head. `open-materia-medica`: 15,140 broken refs, all in a stale root `remedies/` copy — nothing deleted, the question recorded instead |

## What is open, and why (Part 10 has the order)

| # | Task | Blocker |
|---|---|---|
| R1 | **Coverage sweep — done as far as this machine allows**: 112 checked, 111 exempt with a reason, 12 blocked on a toolchain, **0 runnable** | none — see Part 12 |
| R2 | **P2-16 keygen**: a signing key inside a `workflow_dispatch` build artifact | **owner token** (branch protection is 403) |
| R3 | **P2-17 close-out — done**: a four-point definition of done, measured; **one point is not met** — the checks run in **47 of the 112** checked repositories plus both kits, against 0 when it was measured (Part 12) | none |
| R4 | P2-18 tail: four apps with no service worker | partly owner |
| R5 | P1-16 remaining ports (nodus, sorex, volumen, The_Browser) | C/C++ toolchain |
| R6 | P1-15 volumen vs webclaw | C/C++ + 20 pages |
| R7 | P1-28 CLDR palette (3 of 8 already exist) | Rust toolchain |
| R8 | P1-03, P1-04, P1-05, P1-06 | Rust toolchain |
| R9 | P1-19, P1-20 | Rust toolchain |
| R10 | P3-03 lini measurement | Rust toolchain |
| R11 | P2-08 board half | an Arduino board |
| R12 | P2-10 microsoft/mxc | a Windows machine |
| R13 | P2-11 volumen serialiser | volumen's own phase (Jan–Feb 2027) |

## Waiting on the owner (five decisions)

| # | Question | Repository |
|---|---|---|
| 1 | Which `LICENSE`, and which TS runner? | `drsohil-site` (carries no LICENSE, tests are `.test.ts` with no runner) |
| 2 | What shipped in 4.2.0 and 4.3.0? | `All4ONE` (VERSION is 4.3.0, changelog's newest heading is 4.1.0) |
| 3 | Is the root `remedies/` a leftover or the source of a build? | `open-materia-medica` (`docs/STALE-COPY-remedies.md` sets out both readings) |
| 4 | What are these three assets, and under what licence? | `book-kit` (`concept.svg`, `support-portrait.jpg`, `upi-qr.svg`) |
| 5 | Admin token for branch protection | `keygen` (P2-16) |

## The rules this session ran under

| Rule | Detail |
|---|---|
| Verify before building | read the repo's ROADMAP, CHANGELOG and code first; run the verification command and read its output before claiming anything |
| Write the finding back | into the repository that made the claim, then tick Part 4, add a `PROGRESS.md` entry with the commit hash, push |
| Ask before creating a repository | this token cannot create repositories; the owner creates them and sends the link |
| Push to the repos, not into the chat | no archives, no files in chat |
| Report as tables only | the standing reply format |
| Commit messages with backticks | use `git commit -F <file>` — the shell eats them |
| A blocked red beats a false green | `claims` is red only where a suite cannot run here, and every one says why |
| Nothing destructive without the owner | 344 stale files were left in place with the question written down |

## Durable handles

| Path | What |
|---|---|
| `/scratch/work/collection1/` | `PLAN-INTEGRATION.md` (Part 4 checklist, Part 9 fleet, **Part 10 re-plan**), `PROGRESS.md`, `SESSION-STATE.md`, `tools/check-progress.py` |
| `/scratch/work/gate-kit/` | the five checks, `GATE.json` support, 58 assertions |
| `/scratch/work/badge-kit/` | local badges: `B.write`, `B.row`, `B.check` |
| `/scratch/work/sw-kit/` | the service worker generator and its check, 60 assertions |
| `/scratch/work/Print-kit/` + `/scratch/work/bin/typst` | the PDF path |
| `/scratch/work/collection1/tools/check-progress.py` | the count gate; `--self-test` mutates five ways |

## Coverage, corrected 2026-12-21


| | |
|---|---|
| Fleet | **235 repositories** |
| Checked by `gate-kit` | **112 (48%)** — derived from `coverage.json` |
| Not run | **123** — 111 exempt with a reason, 12 pending, **all 12 blocked on a toolchain** |
| The plan said, twice | 118 (50%) and then 102 (43%) — both written down by hand, neither reproducible |
| The record | [`coverage.json`](coverage.json) — one line per repository: what was run, or why it was not |

**The rule, so it does not drift again:** a coverage figure is derived from the trees that were
actually run, and `tools/check-progress.py` must be able to reproduce it. That is now enforced rather
than promised: `coverage.json` is the only place a repository's status lives, `python3
tools/check-progress.py --coverage` prints the figure from it, and the plain run fails when the prose
states anything else. A number written down by hand drifts in the flattering direction — this plan
did it three times (45 closed when Part 4 held 43, 118 checked when the tree held 102, and 102
checked when no run recorded which repositories those were).

**The re-plan is Part 10** of `PLAN-INTEGRATION.md`: thirteen ordered items, eleven of them blocked
on a toolchain, a board, a Windows machine or an owner token, and one — the coverage sweep — that is
the highest-severity work in the fleet and needs nothing but time.
