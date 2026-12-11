# Progress log

Dated record of every plan step finished. One entry per completed task: what changed, the
evidence that it works, and the commit. The checklist lives in
[PLAN-INTEGRATION.md → Part 4](PLAN-INTEGRATION.md#part-4--progress-checklist-living); this
file is the history behind it.

**4 of 40 complete.** Last updated 2026-12-11.

| Task | Phase | Status | Commit |
|---|---|---|---|
| P0-01 secret scan (ripsecrets) | 0 | done | forge `fc70fef` |
| P0-02 ruff lint ratchet | 0 | done | forge `fc70fef` |
| P0-09 typst probe | 0 | done | evidence below |
| P0-10 typos spell gate | 0 | done | forge `0528f1a` |

---

## 2026-12-11 — P0-01 · Secret scan in forge CI

**What changed.** `forge/.github/workflows/secret-scan.yml` (new), `forge/.secretsignore` (new).
ripsecrets 0.1.11, pinned, static binary, runs on every push and PR.

**Why forge first, not the fleet.** Forge is the control plane and the template every other
repo is adopted from. A gate that exists in the template propagates; a gate added to 200
repos by hand drifts.

**Verified before push**

| Check | Result |
|---|---|
| Self-test: generated AWS-shaped key in a temp dir | reported, exit 1 |
| Repo scan after allowlist | clean, exit 0, 415 tracked files |
| Allowlist needed for | 3 AUDIT documents that quote `x-access-token:${GH_TOKEN}` as a **bad example** |

The three false positives are the documents that *record* the fix. Without `.secretsignore`
the first run fails on them — the classic outcome that gets a scanner switched off. The
ignore list is path-based with a written reason per entry.

**Not verified:** the GitHub Actions run itself. The token this work used cannot read
Actions runs on this repo (HTTP 403 on the runs API), so the workflow's first real run is
unconfirmed. Both steps were executed locally and produced the results above.

---

## 2026-12-11 — P0-02 · Python lint ratchet in forge CI

**What changed.** `forge/ruff.toml`, `forge/tools/ruff-baseline.txt`,
`forge/.github/workflows/python-lint.yml` (all new). ruff 0.17.7, pinned.

**Why it was a real gap.** `lint.yml` covers shell and workflow YAML. eslint covers
JavaScript. On 2026-12-11 nothing covered the 50 Python files in `tools/` and `scripts/`.

**Rule set, and why not more.** `E4,E7,E9,F,I,UP,B` — import/runtime errors, pyflakes,
import order, dead syntax on 3.12, bugbear. Formatting (`ruff format`) is deliberately
excluded: a 50-file reformat inside a lint commit cannot be reviewed.

**Verified before push**

| Check | Result |
|---|---|
| Baseline measured | **329 findings** (was 531 under a wider set, 1,061 if E501 is included) |
| Self-test: planted file with 2 unused imports + 1 unused local | ruff exits non-zero, F401 reported |
| Ratchet at HEAD | 329 vs baseline 329 → holds |
| Gate would fail if count grew | yes — the comparison is `total > baseline` |

**Why a ratchet.** 329 findings existed before the gate. A gate that starts red is a gate
somebody disables within a week. The ratchet fails only on growth, and the workflow prints
a notice telling you to *lower* the baseline when you fix something.

**Open follow-up:** the same ratchet has not yet been rolled out to the other Python repos
— that is P1-14, and it needs the per-repo baselines measured first.

---

## 2026-12-11 — P0-09 · typst probe

**Question.** `abhilekh`, HMS reports and book-kit print through HTML + print CSS. Is typst
a real replacement, and does it handle Indian-language text?

**Method.** typst 0.15.1 (musl static binary, downloaded from the official release). A
probe document was written to mimic an accreditation report: cover page, running header,
"Page N of M" footer, a standards table with a caption, Devanagari and Gujarati sentences,
an ordered findings list, and a two-column signature block.

**Result**

| Measure | Value |
|---|---|
| Compile time, 2-page document | **164 ms** |
| Output size | 57 KB PDF |
| Hindi (Devanagari) | renders correctly — no tofu, text is searchable |
| Gujarati | renders correctly — no tofu, text is searchable |
| Tables, captions, header, footer, page numbering | all correct |
| Fonts required | Noto Serif + Noto Sans Devanagari + Noto Sans Gujarati (already present on this machine: 6 Devanagari, 6 Gujarati faces) |

**Verdict.** Proceed with **print-kit** (P2-01). The Indian-language requirement — the thing
that rules out most typesetting pipelines — is satisfied out of the box, and 164 ms means
the print path can run inside a build or a request without a queue.

**What this does not settle.** Layout parity with the existing HTML templates (page breaks,
letterheads, the exact NABH form geometry) still has to be built and compared document by
document. That is the real cost of P2-01, not the engine.

---

## 2026-12-11 — P0-10 · typos spell gate in forge CI

**What changed.** `forge/_typos.toml` (new), `forge/.github/workflows/typos.yml` (new),
`forge/tools/report.py` (one word fixed). typos 1.53.0, pinned, zero baseline.

**The first run found 64 findings. 63 were false positives.**

| Finding | Count | Verdict |
|---|---|---|
| `IST` | 19 | Indian Standard Time. Real vocabulary |
| `unparseable` | 9 | valid variant of "unparsable" |
| `ratatui` | 7 | the TUI crate |
| `ba` | 11 | a git short hash (`ba77895`) |
| `puls` | 2 | **Pulsatilla** — the homeopathic remedy abbreviation `puls.` |
| `mis` | 2 | the hyphenated `mis-` prefix |
| `repositorys` | 1 | **the only real typo** — now `repositories` in `tools/report.py` |
| others | 13 | truncated table cells, generated JSON, append-only logs |

**Why the vocabulary is declared instead of argued with weekly.** A gate with 64 standing
complaints is a gate everybody learns to ignore. Each allowlist entry carries the reason it
is a real word *here* — including `puls.`, which no general dictionary will ever accept and
which this estate writes constantly.

**Verified before push**

| Check | Result |
|---|---|
| Self-test: three planted misspellings in RUNNER_TEMP | reported, exit non-zero |
| Tree scan with the declared vocabulary | clean, exit 0 |
| Generated state excluded | `STATE.json`, `RUNS.jsonl`, `registry/*.json`, `PROGRESS.log` |

**Not verified:** the Actions run (same 403 on the runs API as P0-01).

---

## Next up (Phase 0 remainder)

| Task | Why it is next |
|---|---|
| P0-03 tokei metrics | Needs `dashboard`/`registry` build wiring, not a new tool |
| P0-04 monolith in All4ONE | Vendored binary + one tool entry, no architecture |
| P0-05 webclaw as the URL→markdown path | markdown-kit and `knowledge` both already have the seam |
| P0-06 gettext beside web-kit i18n | Extends i18n from runtime to translator handoff |
| P0-07 graphicle into Samhati | Highest value in the whole plan, but needs a Samhati session |
| P0-08 four All4ONE tool ports | Each is a day; they can run in parallel |
| P0-11 hyperfine | Re-measures the CHCE claims that already exist |
| P0-12 minisign | app-builder already has a signing key path |
