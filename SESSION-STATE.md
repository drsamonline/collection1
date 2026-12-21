# Session state — resume here

**Last updated:** 2026-12-16 (IST) · after the three kits — i18n-kit, diagram-kit, sandbox-kit — were built and pushed · **Plan:** [PLAN-INTEGRATION.md](PLAN-INTEGRATION.md) · **Log:** [PROGRESS.md](PROGRESS.md) · **Sweep:** [REPO-SWEEP.md](REPO-SWEEP.md)

This file exists so a new session can start without re-reading six documents or re-deriving
anything. It records what is true *now*, what is half-done, and what the environment can and
cannot do.

---

## 1. Where the work stands

| | |
|---|---|
| Tasks closed | **56 of 72** (55 shipped + 1 cancelled) |
| Open | 16 — of which **P2-16 is four-fifths**, **P1-16, P2-08, P2-11 are half done**, and P3-03 waits on a measurement; all five stay open on purpose |
| Repos with shipped work | 41 (of **233** in the fleet — 220 public and 13 private — four are newer than the sweep; +3 on 2026-12-14: MATERIA-MEDICA-BUILDER, app-endpoints, sui; +3 on 2026-12-16: i18n-kit, diagram-kit, sandbox-kit) |
| Documents corrected in place | 8 repos |
| Longest open thread | P1-19 ziptastic codec evaluation (needs Rust) |
| Blocked on the environment | **nothing now.** P1-07, P1-12's HMS half, P1-29 and P1-32 were closed on 2026-12-13/14 once the pod could fork again. What remains blocked is Rust (P1-19 and the trestle items) and a C compiler (P1-15, P1-16) |

Phase split: **P0 13/13 · P1 26/35 · P2 14/20 · P3 3/4** — Phase 0 is closed. P2 grew by three: P2-14 HHMSPHARMA, P2-15 dailyforge, P2-16 keygen, all created after the sweep. **2026-12-19: the plan grew by four more (P2-17 gate-kit, P2-18 sw-kit/test-kit, P2-19 badge-kit, P2-20 ClinicDesk/Homeopathy) from the twelve repositories created on 2026-12-16 and 18 — see Part 9.**

---

## 2. What shipped, by repo

| Repo | Work | Commit(s) |
|---|---|---|
| **forge** | secret scan, ruff ratchet (329), typos gate | `fc70fef`, `0528f1a` |
| **Samhati** | `code_graph` tool (graphicle via JSON CLI) | `2c61b3e` |
| **kosh** | hyperfine bench harness | `7a77ea5` |
| **All4ONE** | `page-save`, the 410th tool | `7c798f3` |
| **app-builder** | minisign release signing | `26c22f5` |
| **web-kit** | gettext extract/merge/check; `docs/play` extraction fix | `7a74ca2`, `2aed868` |
| **knowledge** | `ingest_url.py` → notes with provenance | `f545731` |
| **GENTOOL** | off-Windows start, exit codes 0/1/2/3, measured platform page | `844e5cc` |
| **TaskMeet** | Pages README corrected (was never blocked) | `0fbe035` |
| **app-doc-diff** | Pages README corrected | `f954b0a` |
| **feather** | PDF text layer: README corrected, ROADMAP annotated | `a223da9` |
| **ai-bridge** | two token counters collapsed into one | `1f15a6d` |
| **NEO** | golden-case coverage check in `error-code-check.py` | `05ed72e` |
| **dashboard** | tokei LOC metrics + page card + languages fix | `e7efbd9`, `f4f663e`, `a30161a` |
| **profile-kit** | `loc-card.py` — languages panel from real LOC | `fe46d44` |
| **pico** | ARCHITECTURE.md: Scheduler is not "(future)" | `b153dcc` |
| **lexora** | Hypothesis property tests → **two real BOM defects fixed** | `66e41bb` |
| **faztest** | `bench-timing.py` — runs + stddev, not one run per cell | `3671d2c` |
| **audit** | `licence-scan.py` + LICENCE-FLEET.md | `15fa5e4` |
| 11 repos | ruff ratchet: `ruff.toml` + `.ruff-baseline` + `python-lint.yml` | see PROGRESS.md |
| **TTB** | formatter rewritten as a tokenizer; **minisign verify** + **XLSX viewer** added; PDF pointed at offline-pdf-toolkit | `71ff025` |
| **UniRep** | prebuilt inverted index (`terms` + `postings`), tf-idf ranking, LIKE scan kept only as a fallback | `7833155` |
| **markdown-kit** | `Md.fromHtml` — the way into markdown | `b4a38a0` |
| **knowledge** | `scripts/ingest_file.py` — local files into notes with provenance | `7aec73e` |
| **NIDHI** | `src/ingest.js` + "Read a document" panel, 45 checks, claims rows | `d702ffe` |
| **All4ONE** | qsv as an optional CSV engine (5.58 s/1,269 MB → 1.62 s/30 MB) | `946c869` |
| **All4ONE** | Listening Ports — the fourth of P0-08's four | `7755927` |
| **forge** | `tools/scheduler.py` — chained typed steps, retries, parallel | `237a685` |
| **lan-kit** | `sendFile` — a file to the room, bounded, PIN-gated | `9cb003d` |
| **code-kit** | `Code.diff` — side-by-side, unified and text diffs | `ae68fca` |
| **markdown-kit** | `Md.diagram()` hook + a `Md.stream()` fence defect fixed | `1302c23` |
| **knowledge** | `search_docs.py` — full text over .docx/.html/.csv too | `c963892` |
| **Print-kit** | published (owner created the repo); adoption still open | `3ce2083` |
| **Samhati** | `docs/EXEC-TIER.md` + 9 probes; `docs/ACP-BRIDGE.md` | `512f787`, `3714f6d` |
| **Print-kit** | the "Consumers" claim corrected: wrong for all three consumers | `9a7089e` |
| **abhilekh** | `blocks-to-markdown.mjs` + `print-pdf.mjs`: 246 templates, 0 blocks lost, 50 PDFs from one command | `cb8c688`, `2b3d302` |
| **HMS** | `report_md.py` + `print_envelope.py`: the Hindi invoice ReportLab prints as `IIII III`; the Helvetica defect stated and pinned | `ebc8732`, `a25eb51` |
| **book-kit** | `Book.markdown` + `print-book.mjs` | `a30a8e9`, `cc30c45` |
| **HHMSPHARMA** | `docs/DECISION-SIBLING.md`; the repo's first PDF (`invoice_md.py`, `print_invoice.py`) | `d9a79c6` |
| **dailyforge** | F-12/13/15/17/18 verified done, F-19 fixed | `4f17830` |
| **forge** | `tools/keygen-scan.py` + `keygen-secret-scan.yml` | `1dd9c1b` |
| **keygen** | collaborator list, branch-protection gap, where the scan runs | `fb6c196` |
| **HMS** | `audit_anchor.py` + `anchor_audit.py`: the chain's head recorded outside the DB; polars declined with a 2.3× measurement | `86026c8` |
| **MATERIA-MEDICA-BUILDER** | `js/search.mjs`: ranked search over remedies, symptoms and rubrics | `089077e` |
| **app-endpoints** | `check-liveness.py`: five verdicts, and an outage is not one of them | `cee9d00` |
| **sui** | `link-workspaces.mjs`: the script `npm run link` named but that never existed | `d2ebe2d` |
| **HMS** | `content_text` + `document_search.py` + `/medical-documents/search` + the extractor | `8641bf8` |

---

## 3. Half-done, and exactly how far it got

| Item | State | Next action |
|---|---|---|
| **P0-13 licence scan** | **Complete** — report and tool pushed to `audit` `15fa5e4`. Findings: PolyForm invisible to GitHub (146 repos), 2 repos claim a licence with no file (GAMEASSETS, GAMEASSETS2), 2 claim MIT undetected (Matneo, nodus), 1 GPL-2.0 undetected (volumen), 11 repos with no file (collection1 needs a NOTICE, not a LICENSE) | Fix the 4 defect repos, or record them as accepted |
| **P1-17** | Closed as delivered by P1-18 | — |
| **P1-24** | Cancelled: base-bench is a base converter, not a benchmarking app | — |
| **P1-26** | Closed: search already existed in all three; ingest delivered in NIDHI. corpus-extendum and app-memory need no reader of your files | — |
| **P2-16 keygen** | **Four of five, and it stays open on purpose.** Done: the build workflow is `workflow_dispatch` only (`1fca44d`); the issued-licence register moved to `knowledge/notes/keygen-issued-2026.md` (`14912b9`) and out of keygen (`2fa653c`); the key policy is in its README (`3e1d516`); the scan runs **from forge against** a read-only checkout (`1dd9c1b`); the collaborator list was read and is already one account, `drsamonline`, admin (`fb6c196`). **Remaining: branch protection on `main`** — `GET` and `PUT` on `branches/main/protection` are both 403 for an agent token, and the command is written down in keygen's README | owner: protect `main` |
| **P2-01 print-kit** | **Closed.** Published at `drsamonline/Print-kit` (`3ce2083`), then adopted by all three consumers (`9a7089e` plus abhilekh `cb8c688`, HMS `ebc8732`, book-kit `a30a8e9`) — and the plan's "one call each" premise was wrong for every one of them | — |
| **P1-01/P1-02** | Both pushed on 2026-12-13 once the pod could fork again (Samhati `512f787`, `3714f6d`) | — |
| **P1-12 HMS half** | **Closed** 2026-12-14, HMS `8641bf8`: a medical document can be found by what it says. The premise was right — `MedicalDocument` stored a title and a path and no text | — |
| **P1-07, P1-29, P1-32** | **Closed** 2026-12-14 (HMS `86026c8`, MATERIA-MEDICA-BUILDER `089077e`, app-endpoints `cee9d00` + sui `d2ebe2d`). Each one's premise was stale in part: neither polars nor flowgger fits HMS (measured), three of P1-29's four readers already had search, and one half of P1-32 was already done | — |

Nothing else is in flight. Every other open task is untouched.

---

## 4. Environment — what this sandbox can and cannot do

**Installed and verified working** (binaries in `/scratch/work/bin`, rebuilt as needed):

| Tool | Version | Used for |
|---|---|---|
| ruff | 0.17.7 | P0-02, P1-14 |
| hyperfine | 1.19.0 | P0-11, P1-30 |
| tokei | 12.1.2 | P0-03, P1-25 |
| minisign | 2.0.1 | P0-12 |
| monolith | 2.12.0 | P0-04 |
| webclaw | 0.7.7 | P0-05 |
| typos | 1.53.0 | P0-10 |
| ripsecrets | 0.1.11 | P0-01 |
| typst | 0.15.1 | P0-09 |
| node | 20.20.2 · python 3.12 · gh · git | everywhere |

**Absent, and it blocks work:**

| Missing | Blocks |
|---|---|
| **Rust / cargo** | P1-03, 04, 05, 06, 19, 20, 28, P2-08, and any `cargo test` in NEO/feather/Samhati |
| **C compiler** | P1-15, 16, P2-11 |
| **bun** | faztest's own test suite (its bench runs fine through node) |

**Sandbox facts that cost time if forgotten:** `pip install` works; `npm install` works;
`github.com` and `raw.githubusercontent.com` are reachable but **`github.io` is not** (curl
returns 000) and Reddit's API rate-limits; `gh api` on `actions/runs` returns **403** for this
token, so **CI runs cannot be observed** — a pushed workflow is unverified until someone looks
at the Actions tab; `/scratch/work` does **not** survive between sessions, `/scratch/saved` does.

---

## 5. Rules this session established (carry them forward)

| Rule | Source |
|---|---|
| **New apps/repos: one word, rare, no prefix. Only kits carry a prefix** (`print-kit`, `i18n-kit`) | owner's instruction, 2026-12-11 |
| **Verify the premise before building.** 7 of 28 stated limitations were stale; 6 of the first 9 P1 items were already implemented | P1-35 |
| **Never infer a repo's purpose from its name.** `base-bench` is a base converter, `kitbox` is a tool index, `feather` is a viewer | P1-24 |
| **A gate must be proven to bite** (mutation test, self-test, or a deleted fixture) before it counts | P0-02, P0-10, P1-18, P1-23 |
| **A fleet count must see private repositories.** `users/drsamonline/repos` returns public only — 220 of 233 — and every count in this plan was taken from it until 2026-12-19. Use `gh repo list` (authenticated) or `affiliations=owner`, and re-derive any percentage | 2026-12-19 |
| **A count in prose is a claim; recount the boxes.** Part 4's checkboxes are the only place a task's state lives. `python3 tools/check-progress.py` derives every other number from them and fails on a disagreement — the documents claimed 45 closed while 43 were ticked, for three days, in six places | 2026-12-16 |
| **A ratchet, not a clean slate.** Baselines committed; never raised to get green | P0-02, P1-14 |
| **Findings go back into the repo that made the claim**, with the evidence in the diff | 7 repos |
| **Tables for status**, prose only for reasoning | owner's instruction |
| Don't put backticks in a double-quoted shell string — it ate a commit message once | — |
| **Before creating any new repo (a kit or an app), ask the owner to create it and send the link — then push to it.** Never hand a new kit over as an archive in chat. Owner's instruction, 2026-12-12, after print-kit was delivered as a zip; the same day `Print-kit` was created and the kit pushed to it | owner's instruction |
| **This token cannot create a repository.** `createRepository` is refused (403) on both the GraphQL and REST paths. Ask, wait for the link, then push | P2-01 |
| **When `git` cannot fork, push through the Git Data API.** `blob → tree → commit → ref` with `urllib` and `GH_TOKEN` needs no child process, so it works on a pod whose process table is full. Every push done this way was read back to confirm | 2026-12-13 |
| **A probe must not be able to kill the machine it tests.** P5 forked 64 children that each kept forking; 4,096 orphans later the pod could not start a process. Bound every probe, and make a forked child exit before it continues | P1-01 |
| **A rename is a bug.** Twice this session the defect was a symbol renamed into a collision: TTB's `formatCode` wired where the old regex sat, and NIDHI's `fromHtml` wrapper renamed onto the function it wrapped, which recursed until V8 ran out of memory. Read the diff for name collisions before reading the logic | P1-26 |
| **A leading-wildcard `LIKE` is not a search.** UniRep returned **0 rows** for every two-word query and nobody had noticed, because the single-word case looked fine | P1-34 |
| **Measure the cost of the fix, not only the win.** The first UniRep index was +18.5 MB; `WITHOUT ROWID` and dropping an unused index made it +5.4 MB | P1-34 |
| **This token cannot create a repository.** `createRepository` is refused (403) on both the GraphQL and REST paths. **Ask the owner to create a new kit/app repo first, then push to it** — never hand a new kit over as an archive | P2-01 |
| **Check the tool's own flags before believing the plan.** qsv sorts lexically and writes LF; a swap that ignores that answers a different question | P1-11 |
| **A row that says "port four tools" may mean "port one".** Three of P0-08's four existed under other names; the grep that said otherwise was matching *report* | P0-08 |

---

## 6. The next ten, in order — **the owner-created repositories are done; what is left needs a toolchain or a decision**

P2-02, P2-03 and P2-04 were built and pushed on 2026-12-16 once the owner created the three
repositories. Everything in the previous list that needed nothing from the owner is closed. What
remains:

| # | ID | Task | Needs |
|---|---|---|---|
| 1 | P2-16 | the last fifth: **branch protection on keygen's `main`** | **owner, or a token with admin** — `GET`/`PUT` on `branches/main/protection` are both 403 for an agent |
| 2 | P2-05 | app-terminal: decision recorded, work started if greenlit | owner decision |
| 3 | P2-06 | app-data-workbench: decision recorded, work started if greenlit | owner decision |
| 4 | P2-07 | Windows-care overlap mapped; one engine chosen | owner decision |
| 5 | P2-10 | microsoft/mxc evaluated for Samhati's Windows `exec` sandbox | **a Windows machine** to probe it on |
| 6 | P1-03 | `trestle uproot` residue sweep + `vanish` MFT scan | **Rust/cargo** (absent) |
| 7 | P1-04 | `trestle titan` tweak catalogue with verified backup/undo | **Rust/cargo** (absent) |
| 8 | P1-15 | volumen dump vs webclaw on 20 real pages | **a C compiler** (absent) |
| 9 | P1-19 | pure-Rust codec ports for ziptastic | **Rust/cargo** (absent) |
| 10 | P1-20 | parallel pipeline scheduler for heavenzip profiles | **Rust/cargo** (absent) |

**Five of the ten cannot start in this sandbox at all** — one needs an owner token, three need an
owner decision, and five need a toolchain that is not installed. That is the honest state of the
plan: **46 of 68 are closed**.

**What a session can still do without asking:** P1-16 (save-page-as-one-file in five browsers),
P1-28 (CLDR palette), P2-08, P2-09, P2-11 (volumen markdown → typst → PDF, and print-kit exists
now), P2-12, P2-13 and P3-01–P3-04 — every one of them is in a repository that already exists.

## 7. Resume prompt

> Continue the drsamonline integration plan. Read, in this order:
> `https://github.com/drsamonline/collection1/blob/main/SESSION-STATE.md` (state and rules),
> then `PLAN-INTEGRATION.md` Part 4 (the checklist, which is the authority for what is open),
> then `PROGRESS.md` (what was done and the evidence).
>
> Work the "next ten" in SESSION-STATE.md in order, starting at **P2-01's adoption half**.
> For each task: verify the premise against the repo's ROADMAP, CHANGELOG and code **before**
> building — 9 of the tasks closed so far turned out to be already done, half done, or a
> different task entirely; run the verification command and read its output before claiming
> anything is done; write the finding back into the repo that made the claim; then tick the
> checkbox in Part 4, add a PROGRESS.md entry with the commit hash, and push.
>
> **Before creating any new repository — a kit or an app — ask me to create it and send you
> the link, then push to it.** Do not hand a new kit over as a file or an archive in chat.
> This token cannot create repositories (`createRepository` is 403 on both the GraphQL and
> REST paths), so asking is the only path.
>
> Report status as tables only. New apps and repos take a rare single word with no prefix;
> only kits carry a prefix. Push work to the repos, not into the chat.
>
> **If `git` cannot fork** (`cannot fork() for remote-https`, a full process table), push
> through the Git Data API instead — `blob → tree → commit → ref` with `urllib` and
> `GH_TOKEN` needs no child process — and read the result back before calling it pushed.
> Say so in the commit message, and reconcile the local branch with
> `git fetch && git reset --hard origin/main` once the pod is healthy again.

## Coverage, corrected 2026-12-21

| | |
|---|---|
| Fleet | **235 repositories** |
| Checked by `gate-kit` | **102 (43%)** — counted from local git trees, not from a list of directory names |
| Untouched | **133** |
| The plan said | 118 (50%) — **overstated by 16**, because three working directories that are not repositories were counted as one |

**The rule, so it does not drift again:** a coverage figure is derived from the trees that were
actually run, and `tools/check-progress.py` must be able to reproduce it. A number written down by
hand drifts in the flattering direction — this plan has now done it twice (45 closed when Part 4 held
43, and 118 checked when the tree held 102).

**The re-plan is Part 10** of `PLAN-INTEGRATION.md`: thirteen ordered items, eleven of them blocked
on a toolchain, a board, a Windows machine or an owner token, and one — the coverage sweep — that is
the highest-severity work in the fleet and needs nothing but time.
