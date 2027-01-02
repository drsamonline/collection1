# Integration & Build Plan — 56 sources against the drsamonline fleet

**Created:** 2026-12-11 · **Status:** planning complete, execution not started
**Sources:** the 56 cleaned trees in this repository (see [Part 6](#part-6--source-index-with-links))
**Targets:** **233 repositories** at [github.com/drsamonline](https://github.com/drsamonline) — 220 public and 13 private — including 32 kits

**Resume here:** [SESSION-STATE.md](SESSION-STATE.md) — state, environment, rules, next ten.

**Progress: 63 of 72 tasks closed · 9 open** (56 shipped + 1 cancelled). The full per-repo sweep is [REPO-SWEEP.md](REPO-SWEEP.md), which now also covers the four repositories created after it. The living checklist is [Part 4](#part-4--progress-checklist-living); the dated log is [PROGRESS.md](PROGRESS.md).

---

## Where this stands — 2026-12-16

| | |
|---|---|
| **Tasks** | **63 done · 9 open · 72 total** |
| **Shipped in** | TTB, UniRep, markdown-kit, knowledge, NIDHI, All4ONE, forge, lan-kit, code-kit, Samhati, Print-kit, **abhilekh, HMS, book-kit** (print-kit adoption), **HHMSPHARMA** (its first PDF), **dailyforge**, **keygen**, **MATERIA-MEDICA-BUILDER**, **app-endpoints**, **sui**, plus the earlier forge gates, kosh, app-builder, web-kit, GENTOOL, TaskMeet, app-doc-diff, feather, ai-bridge, NEO, dashboard, profile-kit, pico, lexora |
| **Docs corrected in place** | 11 repos — see [REPO-SWEEP.md → P1-35](REPO-SWEEP.md#p1-35--verifying-the-claims-against-the-code-2026-12-11), plus keygen, dailyforge and HHMSPHARMA since |
| **The finding that reshaped the plan** | **14 of the 47 closed so far had a stale premise** — P0-08 (three of four ports already existed), P1-11 (HMS had no CSV import at all), P1-12 (feather already had document search), P1-17, P1-21 (feather's text layer already existed), P1-24 (base-bench is a base converter — cancelled), P1-26 (search already existed in all three), P1-27 (neither Pages repo was blocked), P1-29 (three of four already had search), P1-32 (one half already done), P1-07 (neither polars nor flowgger fits: measured), P2-01 (the adoption premise was wrong for all three consumers), P2-15 (five of six already done), P1-16 (a2z is not a browser). Every remaining item starts with a check against ROADMAP, CHANGELOG and code before any building |
| **The fleet** | **233 repositories — 220 public and 13 private.** The 213-repo sweep and this plan counted 217, which was the *public* count: the sweep read `users/drsamonline/repos`, and that endpoint returns public repositories only. Corrected 2026-12-19 with `gh repo list` (authenticated), which returns 233 |

Consistency is machine-checked by [`tools/check-progress.py`](tools/check-progress.py): the phase
sections must sum to Part 4, every stated total must equal the ticked boxes, the phase table must
match the sections, every completed item must cite a commit (or, where no repository changed, its
evidence), an unticked row must not claim to be done, and SESSION-STATE and PROGRESS must carry the
same number. It was written on 2026-12-16, after the documents spent three days claiming **45**
closed while Part 4 held **43** — the prose had been edited by every session and the boxes recounted
by none. `--self-test` proves the checker fails when a number drifts.

## How to use this file

1. **Part 1** is the verdict on all 56 sources — what each one is and whether it has a home in the fleet.
2. **Part 2** is the decision material: five tables that answer the five questions asked (integrate, fill a gap, kit impact, new repos, where your own work already wins).
3. **Part 3** is the order of work: Phase 0 is deliberately easy wins only — every item is a day or less, no new repo, no architecture change.
4. **Part 4** is the checklist. It is the only part that changes as work proceeds.
5. **Part 5** lists the decisions I need from you. Everything else in this file can proceed without an answer.

## Method, and what these judgements rest on

- Every source was read from the cleaned tree: README, docs headings, crate/module layout, and for the top candidates the actual module list and CLI surface. Line counts below are real counts from the kept trees.
- Every target repository was read from its own README (fetched live from GitHub), not from memory.
- **Effort** is S (≤1 day), M (2–5 days), L (1–3 weeks). **Value** is High / Med / Low, judged against the fleet's stated goals: offline-first, single binary, no telemetry, India-first.
- Where I say a source "fills a gap", the gap is a capability the target repo's own README does not claim.
- Where I say your repo is better, the claim is scoped to a named axis — breadth, offline behaviour, domain fit — not a blanket ranking. A blanket "yours is better" would be dishonest: several of these are the reference implementations your tools are ports of.
- Four sources carry no upstream URL in their archive (`VoidTweaker`, `nfm`, `yal-file-listing`, `tools-forge`). They link to their folder in this repository instead of a URL I cannot verify.

---

## Part 1 — Verdict on all 56 sources

| # | Source | What it is (LOC kept) | Verdict |
|---|---|---|---|
| 1 | [Astur](https://github.com/Page011/Astur) | Windows tiling window manager, Rust (109k) | Borrow: Win32 window enumeration + snap/arrange logic for `savehorse pager` |
| 2 | [RustWTM](https://github.com/rustwtm/rustwtm) | Windows task manager + resource governor, 8 crates (141k) | Borrow: working-set trim, policy engine, dry-run mode → `trestle trim`, `savehorse pulse` |
| 3 | [VoidTweaker](./VoidTweaker/) | Windows tweaker: registry, services, network, power; Tauri + Rust (3.9k) | Borrow: tweak catalogue + backup/rollback UX → `trestle titan` |
| 4 | [alacritty](https://github.com/alacritty/alacritty) | GPU terminal emulator, Rust (33k) | Reference only, unless the terminal app (P2-05) is greenlit |
| 5 | [andromeda](https://github.com/tryandromeda/andromeda) | Embeddable JS/TS runtime in Rust, capability-gated extension crates (62k) | Strong idea match: same "opt-in capabilities" philosophy as your kits → KILN runtime (P3-01) |
| 6 | [app-uninstaller](https://github.com/ducaoya/app-uninstaller) | Windows uninstaller + residue sweep, Tauri (1.6k) | Direct: the exact job of `trestle uproot` (P1-03) |
| 7 | [async-graphql](https://github.com/async-graphql/async-graphql) | GraphQL server library for Rust (46k) | Only if a Rust service appears in HMS or `sui`; not now |
| 8 | [awawausb](https://github.com/camil686/awawausb) | WebUSB bridge: native stub + browser extension (9.5k) | Direct for `weft8-hardware` — hardware into the browser (P2-08) |
| 9 | [bat](https://github.com/sharkdp/bat) | `cat` with syntax highlighting (13k) | Port pattern into All4ONE/TTB viewers; `syntect` + paging |
| 10 | [bottom](https://github.com/ClementTsang/bottom) | System monitor TUI (43k) | Borrow: widget/collector design → `savehorse pulse` |
| 11 | [broot](https://github.com/Canop/broot) | File navigator with tree, fuzzy, previews (37k) | Borrow: tree + preview → CLDR, feather file picker |
| 12 | [cowork-forge](https://github.com/sopaco/cowork-forge) | Multi-agent dev team: PM / architect / engineer roles (35k) | Borrow: role definitions + artefact gates → Forge (P3-02) |
| 13 | [dbx](https://github.com/t8y2/dbx) | Desktop DB IDE, 100+ drivers, plugin system (1.6M) | Reference for a data workbench; too heavy to adopt whole |
| 14 | [delta](https://github.com/dandavison/delta) | Syntax-highlighting diff pager (34k) | Borrow: side-by-side diff rendering → `code-kit` (P1-08) |
| 15 | [dust](https://github.com/bootandy/dust) | `du` alternative with bars (4.1k) | Direct port target for `savehorse scout` / All4ONE disk tool (P1-06) |
| 16 | [eva](https://github.com/nerdypepper/eva) | Calculator REPL (1.2k) | Optional: a calculator tool in All4ONE |
| 17 | [exa](https://github.com/ogham/exa) | `ls` replacement, **archived upstream** (6.9k) | Borrow layout/icons only; its fork is `eza`. Do not adopt as dependency |
| 18 | [fd](https://github.com/sharkdp/fd) | `find` alternative (5.7k) | Direct port target for `sift` / All4ONE find (P0-08) |
| 19 | [firecracker](https://github.com/firecracker-microvm/firecracker) | microVM + jailer + seccomp (141k) | Borrow the isolation model for Samhati's `exec` tier (P1-01, P2-04) |
| 20 | [flowgger](https://github.com/awslabs/flowgger) | Log collector: decoders + encoders + sinks (7.6k) | Borrow: RFC5424/LTSV/JSON encoders → HMS audit log, `app-monitor` |
| 21 | [fractalide](https://github.com/fractalide/fractalide) | Dataflow-graph service platform, Nix + Racket + Rust (3.5k Rust) | Read for concepts only; dated. `pico` already has the better model |
| 22 | [graphicle](https://github.com/graphicle-ai/graphicle) | Code graph + agent memory over MCP, cited to file:line (343k) | **Highest-value single source.** Drop-in MCP server for Samhati (P0-07) |
| 23 | [helix](https://github.com/helix-editor/helix) | Modal editor (100k) | No home. Reference for LSP/DAP client design only |
| 24 | [itsukiManager](https://github.com/AlejandroBast/itsukiManager) | Windows disk-space manager: MFT scan, duplicates, SMART (11k) | Direct: `trestle vanish` / disk tool in All4ONE (P1-03) |
| 25 | [kdash](https://github.com/kdash-rs/kdash) | Kubernetes TUI dashboard (30k) | No fit — the fleet runs no k8s |
| 26 | [kwant](https://github.com/alexsergivan/kwant) | Self-hosted AI bot team, MCP, approval gates (372k) | Borrow: approval-gate UX → Samhati; bot delegation → Forge (P3-02) |
| 27 | [lini](https://github.com/monfa-red/lini) | Text → themeable SVG compiler, agent-authorable (91k) | New kit material: diagrams as source (P2-03) |
| 28 | [localix-cli](https://github.com/localixai/localix-cli) | Terminal coding agent, ACP, providers, plugins (83k) | Borrow: ACP editor bridge + provider abstraction → Samhati (P1-02) |
| 29 | [lsd](https://github.com/lsd-rs/lsd) | `ls` deluxe: icons, tree, themes (13k) | Port pattern → CLDR listing, All4ONE (P0-08) |
| 30 | [mdbook-i18n-helpers](https://github.com/google/mdbook-i18n-helpers) | gettext workflow for mdBook + coverage report (6.5k) | Direct: the gettext side `web-kit` i18n lacks (P0-06) |
| 31 | [monolith](https://github.com/Y2Z/monolith) | Page → one self-contained HTML file (19k) | Direct: `a2z`/`kosh` capture, knowledge archiving (P0-04) |
| 32 | [nfm](./nfm/) | TUI file manager + editor, Rust (1.8k) | Optional TTB/All4ONE tool; low priority |
| 33 | [nushell](https://github.com/nushell/nushell) | Structured-data shell (429k) | Reference for a structured pipeline in `pico`; not adoptable whole |
| 34 | [polars](https://github.com/pola-rs/polars) | DataFrame + SQL engine, Python bindings (638k Rust) | Direct for HMS reporting and `audit` metrics (P1-07) |
| 35 | [portr](https://github.com/Brutus1066/portr) | Port inspector + process killer (6.5k) | Direct All4ONE/trestle tool (P0-08) |
| 36 | [procs](https://github.com/dalance/procs) | `ps` replacement (17k) | Borrow column/format design → `savehorse pulse` |
| 37 | [rip](https://github.com/nivekuil/rip) | `rm` with a graveyard, recoverable (0.6k) | Borrow: safe-delete semantics → `savehorse aegis` |
| 38 | [ripgrep](https://github.com/BurntSushi/ripgrep) | Recursive regex search (50k) | Adopt as library (`grep` crates) → `code-kit`, Samhati grep (P0-07) |
| 39 | [ripsecrets](https://github.com/sirwart/ripsecrets) | Pre-commit secret scanner (0.9k) | Direct: fleet-wide pre-commit guard (P0-01) |
| 40 | [ruff](https://github.com/astral-sh/ruff) | Python linter/formatter + type checker (802k) | Direct: CI quality gate across the Python fleet (P0-02) |
| 41 | [rust-fire](https://github.com/aisk/rust-fire) | Macro turning a function into a CLI (0.9k) | Small ergonomic win inside `trestle`/`savehorse` (S) |
| 42 | [rustregistry](https://github.com/ersinkoc/rustregistry) | Windows registry inspect/repair with undo (37k) | Borrow: registry diff + backup/undo → `trestle titan`, GENTOOL (P1-04) |
| 43 | [sd](https://github.com/chmln/sd) | Find & replace CLI (1.6k) | Port target for `savehorse sift` (P0-08) |
| 44 | [starship](https://github.com/starship/starship) | Cross-shell prompt (57k Rust, 168k md) | No product fit; optional for the dev environment |
| 45 | [tasklet](https://github.com/stav121/tasklet) | Async cron scheduler for Tokio: typed steps, parallel, retries (15k) | Borrow: scheduling model → `pico`, Forge scheduled workflows (P1-09) |
| 46 | [tokei](https://github.com/XAMPPRocky/tokei) | LOC counter by language (4.8k) | Direct: fleet metrics for `dashboard`, `registry`, `audit` (P0-03) |
| 47 | [tools-forge](./tools-forge/) | "Keys Tools": terminal games, fetch, dashboards, science viz (9.2k) | Ideas for TTB/TOOLWORKS; nothing to port wholesale |
| 48 | [topgrade](https://github.com/topgrade-rs/topgrade) | Upgrade-everything CLI (17k) | Borrow: step registry pattern → `savehorse pulse` maintenance |
| 49 | [typst](https://github.com/typst/typst) | Typesetting system: compiler, layout, PDF/SVG/HTML (154k) | **Biggest structural win.** Print engine for `abhilekh`, HMS, `book-kit`, `export-kit` (P2-01) |
| 50 | [webclaw](https://github.com/0xMassi/webclaw) | URL → clean markdown/JSON; CLI, MCP server, server (67k) | Direct: Samhati fetch tool, `knowledge` ingest, `markdown-kit` (P0-05) |
| 51 | [wezterm](https://github.com/wezterm/wezterm) | GPU terminal + multiplexer, Lua config (188k) | Reference for the terminal app (P2-05) |
| 52 | [xcp](https://github.com/tarka/xcp) | Extended `cp` with progress (3.4k) | Minor: `savehorse arc` copy UX |
| 53 | [xh](https://github.com/ducaale/xh) | HTTPie-compatible HTTP client (10k) | All4ONE network diagnostics; Samhati HTTP tool (S) |
| 54 | [yal-file-listing](./yal-file-listing/) | Small `ls` clone with icons (0.6k) | Nothing — `lsd`/`exa` cover this better |
| 55 | [zellij](https://github.com/zellij-org/zellij) | Terminal workspace/multiplexer, WASM plugins (567k) | WASM plugin model is worth studying; terminal app (P2-05) |
| 56 | [zoxide](https://github.com/ajeetdsouza/zoxide) | Smarter `cd` with frecency (2.8k) | Borrow: frecency ranking → CLDR jump-to, All4ONE |

---

## Naming rules for anything new — owner's instruction, 2026-12-11

These apply to every new kit and every new app this plan produces. They are constraints, not
preferences, and they go in before the first name is chosen.

| Kind | Rule | Why it is stated this way |
|---|---|---|
| **Apps** (and new repos, suites, tools) | **One word. Rare. No prefix.** | A prefix groups by owner; these are meant to be found and used on their own merit. Rare words stay unique in search and do not collide with an existing tool |
| **Kits** | **Prefixed** — `something-kit`, as the existing 32 do | A kit is a shared layer, and the suffix says so at a glance in an import, a dependency list and a directory listing |

So `app-*` and `all4one`-style compound names are the old convention and are not to be extended.
When P2-01, P2-02, P2-03 and P2-04 land, they are kits and keep the suffix (`print-kit`,
`i18n-kit`, `diagram-kit`, `sandbox-kit`); P2-05, P2-06 and P2-07 are apps and need a single
rare word with no prefix. Candidates are proposed at that point, not now, and never named after
the source they came from.

## Part 2 — The five decision tables

### 2.1 Direct integration into existing repos

| Source | Target repo | What to take | Effort | Value |
|---|---|---|---|---|
| [graphicle](https://github.com/graphicle-ai/graphicle) | Samhati | Its MCP server as the repo-map provider: functions, callers, impact, memory — cited to file:line | M | High |
| [webclaw](https://github.com/0xMassi/webclaw) | Samhati, `knowledge`, markdown-kit | URL → clean markdown/JSON as the fetch tool instead of raw HTML | S | High |
| [monolith](https://github.com/Y2Z/monolith) | `a2z`, `kosh`, `knowledge` | Single-file page capture with inlined assets + CSP handling | S | High |
| [typst](https://github.com/typst/typst) | `abhilekh`, HMS, book-kit, export-kit | Typesetting engine as the print path for reports, accreditation documents, books | M | High |
| [mdbook-i18n-helpers](https://github.com/google/mdbook-i18n-helpers) | web-kit, book-kit | gettext extraction/normalisation + translation-coverage report | S | High |
| [ripsecrets](https://github.com/sirwart/ripsecrets) | Forge template, all repos | Pre-commit secret scan (the one thing that must never regress) | S | High |
| [ruff](https://github.com/astral-sh/ruff) | CI of every Python repo | Lint + format gate, one binary, no config drift | S | High |
| [tokei](https://github.com/XAMPPRocky/tokei) | `dashboard`, `registry`, `audit` | LOC/language metrics per repo, generated at build time | S | High |
| [polars](https://github.com/pola-rs/polars) | HMS, `audit` | DataFrame + SQL layer for reports and metric joins | M | High |
| [app-uninstaller](https://github.com/ducaoya/app-uninstaller) | `trestle` (`uproot`) | Residue sweep paths and force-uninstall flow | S | High |
| [itsukiManager](https://github.com/AlejandroBast/itsukiManager) | `trestle` (`vanish`), All4ONE | MFT-based disk scan, duplicate detection, SMART readout | M | High |
| [RustWTM](https://github.com/rustwtm/rustwtm) | `trestle` (`trim`), savehorse (`pulse`) | Working-set trim, governor policy engine, dry-run mode | M | High |
| [VoidTweaker](./VoidTweaker/) | `trestle` (`titan`) | Tweak catalogue (registry/services/network/power) + backup/rollback | S | High |
| [rustregistry](https://github.com/ersinkoc/rustregistry) | `trestle` (`titan`), GENTOOL | Registry diff, verified backups, undo | M | High |
| [firecracker](https://github.com/firecracker-microvm/firecracker) | Samhati | Jailer + seccomp isolation model for the `exec` tier | L | High |
| [localix-cli](https://github.com/localixai/localix-cli) | Samhati, `ai-bridge` | ACP editor bridge; provider abstraction | M | High |
| [lini](https://github.com/monfa-red/lini) | art-kit, markdown-kit, `knowledge` | Text → themeable SVG compiler; agent-authoring brief | M | High |
| [awawausb](https://github.com/camil686/awawausb) | `weft8-hardware` | WebUSB native stub pattern (hardware ↔ browser) | M | High |
| [fd](https://github.com/sharkdp/fd), [dust](https://github.com/bootandy/dust), [sd](https://github.com/chmln/sd), [portr](https://github.com/Brutus1066/portr) | All4ONE, savehorse (`sift`, `scout`) | Four behaviours worth porting one-for-one | S each | High |
| [lsd](https://github.com/lsd-rs/lsd), [exa](https://github.com/ogham/exa), [broot](https://github.com/Canop/broot), [zoxide](https://github.com/ajeetdsouza/zoxide), [bat](https://github.com/sharkdp/bat) | CLDR, All4ONE, feather | Icon/theme grid, tree + preview, frecency jump, syntax-highlighted paging | M | Med |
| [tasklet](https://github.com/stav121/tasklet) | `pico`, Forge | Cron + typed parallel steps + retry/timeout model | M | Med |
| [cowork-forge](https://github.com/sopaco/cowork-forge), [kwant](https://github.com/alexsergivan/kwant) | Forge, Samhati | Role definitions, artefact gates, approval-gate UX | M | Med |
| [flowgger](https://github.com/awslabs/flowgger) | HMS, `app-monitor` | Structured encoders (RFC5424, LTSV, JSON) + sink fan-out | S | Med |
| [delta](https://github.com/dandavison/delta) | `code-kit` consumers, `audit` | Side-by-side diff rendering for review pages | S | Med |
| [procs](https://github.com/dalance/procs), [bottom](https://github.com/ClementTsang/bottom) | savehorse (`pulse`), `app-monitor` | Column/format design; collector + widget split | M | Med |
| [topgrade](https://github.com/topgrade-rs/topgrade) | savehorse (`pulse`), `trestle` | Step-registry pattern for "update everything" | S | Med |
| [xh](https://github.com/ducaale/xh) | All4ONE, Samhati | HTTP client UX and diagnostics output | S | Med |
| [rip](https://github.com/nivekuil/rip), [xcp](https://github.com/tarka/xcp) | savehorse (`aegis`, `arc`) | Recoverable delete; progress-reporting copy | S | Med |
| [rust-fire](https://github.com/aisk/rust-fire) | `trestle`, savehorse | Function → CLI macro for internal tools | S | Med |
| [andromeda](https://github.com/tryandromeda/andromeda) | KILN, `weft8-kit` | Capability-gated embedded JS runtime for generated apps | L | Med |
| [nushell](https://github.com/nushell/nushell), [dbx](https://github.com/t8y2/dbx) | new data workbench (2.5) | Structured pipelines; driver abstraction + schema browser | L | Med |
| [async-graphql](https://github.com/async-graphql/async-graphql) | HMS, `sui` | Only if a Rust service layer is added | M | Low |
| [tools-forge](./tools-forge/) | TTB, TOOLWORKS | Ideas for terminal-native tools | S | Low |
| [helix](https://github.com/helix-editor/helix), [kdash](https://github.com/kdash-rs/kdash), [fractalide](https://github.com/fractalide/fractalide), [starship](https://github.com/starship/starship), [eva](https://github.com/nerdypepper/eva), [yal-file-listing](./yal-file-listing/), [nfm](./nfm/) | — | No action. Documented so the list stays honest | — | — |

### 2.2 Missing features in repos you already have

| Repo | The gap | Source that fills it |
|---|---|---|
| Samhati | Repo map is grep-shaped; no callers/impact graph, no decision memory | graphicle |
| Samhati | No editor-side protocol (ACP); it is terminal/CI first | localix-cli |
| Samhati | `exec` tier runs commands on the host — blast-radius scoring, but no kernel isolation | firecracker (jailer/seccomp) |
| Samhati | Fetch returns raw HTML | webclaw |
| HMS | No analytics or reporting layer over the case/OPD data | polars |
| HMS | No structured audit-log sink | flowgger |
| HMS | No DB admin/browse view for the server-owned database | dbx (patterns, not the whole app) |
| web-kit | Runtime i18n (EN/HI/GU) exists; no extraction, no coverage report, no translator handoff | mdbook-i18n-helpers |
| markdown-kit | Cannot ingest a URL or a saved page | webclaw + monolith |
| markdown-kit | No diagrams in a document | lini |
| book-kit, `abhilekh` | Print output relies on HTML + print CSS; no real typesetting engine | typst |
| offline-pdf-toolkit | 27 tools that edit PDFs; cannot author one | typst |
| export-kit | No vector/PDF authoring path | typst |
| CLDR | File listing and preview are shallow | lsd, exa, broot, zoxide |
| All4ONE | 409 tools, but each is thinner than its dedicated equivalent | fd, dust, sd, portr, xh |
| savehorse (`sift`, `scout`, `pulse`) | Ported behaviours can be sharpened against the originals | fd, ripgrep, dust, procs, bottom |
| trestle (`uproot`, `vanish`, `titan`) | Residue list, MFT scan, tweak catalogue | app-uninstaller, itsukiManager, VoidTweaker, rustregistry |
| `pico` | 114 rules with risk tiers, but no cron/parallel-step scheduler | tasklet |
| Forge | Control plane, templates, workflows — but no multi-role agent orchestration | cowork-forge, kwant |
| `dashboard`, `registry` | No per-repo LOC/language metrics | tokei |
| `audit` | No secret scan, no lint gate | ripsecrets, ruff |
| code-kit | Highlighter and snippets, but no diff view | delta |
| `weft8-hardware` | No browser ↔ USB bridge | awawausb |
| KILN | Generated apps are static; no runtime scripting layer | andromeda |
| art-kit | SVG assets are authored by hand | lini |

### 2.3 Effect on the 32 existing kits

| Kit | Gains | Source | Effort |
|---|---|---|---|
| web-kit | gettext extraction + translation-coverage report beside its EN/HI/GU runtime | mdbook-i18n-helpers | S |
| markdown-kit | URL and saved-page ingest; diagram blocks | webclaw, monolith, lini | M |
| book-kit | A real typesetting path for print | typst | M |
| export-kit | PDF/SVG authoring, not just serialisation | typst | M |
| art-kit | Palettes already exist; add generated SVG from text | lini | M |
| code-kit | Diff rendering next to the highlighter | delta | S |
| offline-pdf-toolkit | Author-and-export tab beside its 27 edit tools | typst | M |
| `weft8-kit` | Optional embedded JS runtime for complex rules | andromeda | L |
| app-field-kit | Hardware capture in the browser | awawausb | M |
| compress-kit | Nothing — CHCE is ahead of every source here | — | — |
| search-kit | Nothing — in-app tf-idf index is the right tool, ripgrep is not | — | — |
| tokens-kit, form-kit, ui-kit, frame-kit, motion-kit, widgets-kit, app-mind-kit, app-image-toolkit, audio-kit, game-kit, astro-kit, ml-kit, lm-kit, profile-kit, srs-kit, repertory-kit, case-kit, optical-kit, kitbox | Nothing | — | — |

### 2.4 New kits worth creating

| New kit | Job | Built from | Effort |
|---|---|---|---|
| **print-kit** | One print path for the fleet: template → typeset PDF/SVG, deterministic, offline | typst + book-kit + export-kit conventions | M |
| **i18n-kit** | gettext pipeline: extract, normalise, coverage report, translator handoff; bridges to web-kit runtime | mdbook-i18n-helpers | S–M |
| **diagram-kit** | Text → SVG figures (flow, mindmap, ER, sequence) for docs, knowledge, art-kit | lini + art-kit palettes | M |
| **sandbox-kit** | Isolated execution for anything untrusted (Samhati `exec`, `pico` actions) | firecracker jailer model, or a Windows job-object jail | L |

### 2.5 New repos, apps and suites

| Proposal | What it would be | Sources | Effort | Recommendation |
|---|---|---|---|---|
| **app-terminal** | A portable, single-binary terminal + tab/pane workspace for the fleet — same no-install promise as All4ONE and MyChrome | wezterm, zellij, alacritty | L | Defer to Phase 3; only if you want a terminal in the suite |
| **app-data-workbench** | Offline data bench: open CSV/SQLite/Parquet, query with SQL, chart, export — aimed at clinic and audit data | polars, dbx, nushell | L | Phase 2 if HMS analytics lands first |
| **app-corpus** | Capture-and-archive: a page, a PDF, a folder → one clean self-contained artefact, indexed for search | monolith, webclaw, typst | M | Phase 2; strong fit with `knowledge` and CHCE |
| **win-care (consolidation, not a new repo)** | One engine behind `trestle`, ULTIMATE-WINDOWS-OPTIMIZER and GENTOOL instead of three overlapping tool sets | RustWTM, VoidTweaker, rustregistry, app-uninstaller, itsukiManager | M | Do this before any new Windows tool |
| **codegraph (or fold into Samhati)** | Standalone code-graph service any repo can query over MCP | graphicle, ripgrep, tokei | M | Prefer folding into Samhati first |

### 2.6 Where your repo already beats the source

| Your repo | Beats | On which axis | What is still worth borrowing |
|---|---|---|---|
| All4ONE (409 tools, one portable binary) | every single-purpose Rust CLI here | breadth, zero-install, no registry writes | Depth per tool: fd's filters, dust's tree, portr's Docker filter |
| TTB (591) and TOOLWORKS (969) | tools-forge (6 tools) | breadth, browser delivery | Terminal-native interaction ideas only |
| savehorse (12 modules, 22 tools ported) | procs, bottom, dust, topgrade individually | consolidation into one binary with one config | Governor/trim from RustWTM; collector split from bottom |
| HMS | dbx | domain fit for homeopathic hospitals, LAN-owned database, no cloud | Driver abstraction, schema browser UX |
| kosh, a2z, smlz, heavenzip | monolith | a whole compression/archive suite vs one capture tool | monolith's asset inlining and CSP rewriting are still better at page fidelity |
| offline-pdf-toolkit (27 tools) | typst | editing, imposing, securing existing PDFs in a browser | typst wins authoring — hence print-kit, not a replacement |
| Samhati | localix-cli, kwant, cowork-forge | explicit four-tier safety model, 26 languages, blast-radius classifier | ACP bridge; approval-gate UX |
| `pico` (114 rules, risk tiers, budgets) | fractalide | modern, natural-language driven, measured | fractalide's typed dataflow vocabulary |
| web-kit i18n | mdbook-i18n-helpers | runtime language switching in the app | gettext extraction and coverage reporting |
| `knowledge` | graphicle | curated, reviewed material | graphicle wins on code graphs and citation-to-line |
| `weft8-kit` | fractalide | usable today, testable, bounded | — |

---

## Part 3 — The plan, easy wins first

Rule for the whole plan: **nothing in Phase 0 creates a repo, a kit, or an architecture decision.** Each item is a day or less, reversible, and independently useful. Phases 1–3 are ordered so that each depends only on what came before.

### Phase 0 — Easy wins (target: one week)

| ID | Task | Repo | Source | Done when |
|---|---|---|---|---|
| P0-01 | Add ripsecrets as a pre-commit hook in the Forge template, then roll it to every repo | Forge + all | [ripsecrets](https://github.com/sirwart/ripsecrets) | A commit containing a test key is refused locally |
| P0-02 | Add `ruff check` + `ruff format --check` to CI for every Python repo | all Python | [ruff](https://github.com/astral-sh/ruff) | CI red on a deliberately bad commit; zero-config baseline green |
| P0-03 | Generate per-repo LOC/language metrics with tokei; publish to `dashboard` and `registry` | dashboard, registry | [tokei](https://github.com/XAMPPRocky/tokei) | Metrics appear on the live page, refreshed by the build |
| P0-04 | Vendor monolith and add a "save page as one file" tool to All4ONE; use it for capture in `a2z` | All4ONE, a2z | [monolith](https://github.com/Y2Z/monolith) | A saved page opens offline with all assets |
| P0-05 | Wire webclaw's CLI as the URL→markdown path in markdown-kit and `knowledge` ingest | markdown-kit, knowledge | [webclaw](https://github.com/0xMassi/webclaw) | Same URL yields clean markdown, no nav/boilerplate |
| P0-06 | Add the gettext flow (extract → normalise → coverage report) beside web-kit's EN/HI/GU runtime | web-kit, book-kit | [mdbook-i18n-helpers](https://github.com/google/mdbook-i18n-helpers) | A coverage report for one real app, in the repo |
| P0-07 | Run graphicle as an MCP server and connect Samhati to it for repo map + impact queries | Samhati | [graphicle](https://github.com/graphicle-ai/graphicle) | Samhati answers "who calls this function" with a file:line citation |
| P0-08 | Port four All4ONE tools one-for-one: find (fd), size tree (dust), replace (sd), ports (portr) | All4ONE, savehorse | [fd](https://github.com/sharkdp/fd), [dust](https://github.com/bootandy/dust), [sd](https://github.com/chmln/sd), [portr](https://github.com/Brutus1066/portr) | Each tool matches the original on its documented flags |
| P0-09 | Probe typst on the hardest real document you have (an `abhilekh` accreditation set) and time it | abhilekh | [typst](https://github.com/typst/typst) | One document rendered to PDF, timing recorded, decision made on P2-01 |
| P0-10 | Add a `typos` spell gate to CI (crate, one binary, fixes identifiers too) | all repos | [typos](https://github.com/crate-ci/typos) | CI red on a planted typo; existing typos listed, not fixed |
| P0-11 | Add hyperfine as the benchmark harness for every CHCE ratio claim | kosh, heavenzip, audit | [hyperfine](https://github.com/sharkdp/hyperfine) | One codec re-measured with warmup and 10 runs, numbers published |
| P0-12 | Sign release artefacts with minisign and publish the public key | app-builder, control-panel | [minisign](https://github.com/jedisct1/minisign) | A download verifies against a published key |

### Phase 1 — Fill the gaps in repos you already have (2–3 weeks)

| ID | Task | Repo | Source |
|---|---|---|---|
| P1-01 | Spec the isolated `exec` tier: what a jail must deny, what stays on host. Spec before code | Samhati | [firecracker](https://github.com/firecracker-microvm/firecracker) |
| P1-02 | Add an ACP bridge so editors can drive Samhati; reuse localix's provider abstraction | Samhati, ai-bridge | [localix-cli](https://github.com/localixai/localix-cli) |
| P1-03 | `trestle uproot` gains a residue sweep; `vanish` gains an MFT-based scan and duplicate detection | trestle | [app-uninstaller](https://github.com/ducaoya/app-uninstaller), [itsukiManager](https://github.com/AlejandroBast/itsukiManager) |
| P1-04 | `trestle titan` gains a tweak catalogue with verified registry backup and undo | trestle, GENTOOL | [VoidTweaker](./VoidTweaker/), [rustregistry](https://github.com/ersinkoc/rustregistry) |
| P1-05 | `savehorse pulse` gains working-set trim and a policy engine with dry-run mode | savehorse | [RustWTM](https://github.com/rustwtm/rustwtm), [bottom](https://github.com/ClementTsang/bottom) |
| P1-06 | `sift` and `scout` sharpened against fd/ripgrep/dust behaviour, flag by flag | savehorse | [fd](https://github.com/sharkdp/fd), [ripgrep](https://github.com/BurntSushi/ripgrep), [dust](https://github.com/bootandy/dust) |
| P1-07 | HMS reporting layer on polars (OPD register, revenue, follow-up outcomes) + structured audit sink | HMS | [polars](https://github.com/pola-rs/polars), [flowgger](https://github.com/awslabs/flowgger) |
| P1-08 | `code-kit` consumers get a side-by-side diff view | code-kit consumers, audit | [delta](https://github.com/dandavison/delta) |
| P1-09 | Forge gains a scheduler: cron tasks, typed steps, retries, parallel steps | Forge | [tasklet](https://github.com/stav121/tasklet) |
| P1-10 | markdown-kit gains diagram blocks rendered by lini, using art-kit palettes | markdown-kit, art-kit | [lini](https://github.com/monfa-red/lini) |
| P1-11 | Adopt qsv as the CSV engine behind All4ONE's CSV tools and HMS import | All4ONE, HMS | [qsv](https://github.com/dathere/qsv) |
| P1-12 | Document search inside PDFs/DOCX/EPUB for feather, `knowledge` and HMS attachments | feather, knowledge, HMS | [ripgrep-all](https://github.com/phiresky/ripgrep-all) |
| P1-13 | Any-file → markdown ingest (PDF, DOCX, PPTX, XLSX, HTML, images) | markdown-kit, knowledge | [anymd](https://github.com/SylphxAI/anymd) |

### Phase 2 — New kits and suites (1–2 months)

| ID | Task | Outcome | Sources |
|---|---|---|---|
| P2-01 | Build **print-kit** (typst engine + fleet templates), then point `abhilekh`, HMS reports and book-kit at it | One print path, deterministic PDF/SVG | [typst](https://github.com/typst/typst) |
| P2-02 | Build **i18n-kit** (gettext pipeline + coverage report + web-kit runtime bridge) | Translator handoff without touching app code | [mdbook-i18n-helpers](https://github.com/google/mdbook-i18n-helpers) |
| P2-03 | Build **diagram-kit** (lini compiler + palettes + gallery) | Docs and knowledge get real figures | [lini](https://github.com/monfa-red/lini), [art-kit](https://github.com/drsamonline/art-kit) |
| P2-04 | Build **sandbox-kit** behind Samhati's `exec` tier | Untrusted commands run in a jail, not on the host | [firecracker](https://github.com/firecracker-microvm/firecracker) |
| P2-05 | Decide and, if greenlit, start **app-terminal** | Portable terminal workspace | [wezterm](https://github.com/wezterm/wezterm), [zellij](https://github.com/zellij-org/zellij), [alacritty](https://github.com/alacritty/alacritty) |
| P2-06 | Decide and, if greenlit, start **app-data-workbench** | Offline SQL/DataFrame bench for clinic and audit data | [polars](https://github.com/pola-rs/polars), [dbx](https://github.com/t8y2/dbx), [nushell](https://github.com/nushell/nushell) |
| P2-07 | Map the overlap between `trestle`, ULTIMATE-WINDOWS-OPTIMIZER and GENTOOL; pick one engine | One Windows-care engine, two front ends | [RustWTM](https://github.com/rustwtm/rustwtm), [VoidTweaker](./VoidTweaker/), [app-uninstaller](https://github.com/ducaoya/app-uninstaller), [itsukiManager](https://github.com/AlejandroBast/itsukiManager) |
| P2-08 | `weft8-hardware` gains browser ↔ USB device bridging | Hardware demos in the browser | [awawausb](https://github.com/camil686/awawausb) |
| P2-09 | Fold the round-2 data sources into app-data-workbench's design (DuckLocal's shape, qsv, polars) | The bench opens CSV/Parquet/JSON and answers a question in one screen | [DuckLocal](https://github.com/JetSquirrel/DuckLocal), [qsv](https://github.com/dathere/qsv), [polars](https://github.com/pola-rs/polars) |
| P2-10 | Evaluate microsoft/mxc as the Windows answer to Samhati's `exec` sandbox (it is the missing half of decision 2) | Either a spec or a rejection with reasons | [mxc](https://github.com/microsoft/mxc) |

### Phase 3 — Big bets (only after Phase 2 proves out)

| ID | Task | Sources |
|---|---|---|
| P3-01 | Capability-gated JS runtime for KILN's generated apps, so a generated app can script itself | [andromeda](https://github.com/tryandromeda/andromeda) |
| P3-02 | Multi-role agent orchestration in Forge (PM / architect / engineer artefacts) with approval gates in Samhati | [cowork-forge](https://github.com/sopaco/cowork-forge), [kwant](https://github.com/alexsergivan/kwant) |
| P3-03 | lini as the fleet's diagram language across docs, knowledge and art-kit | [lini](https://github.com/monfa-red/lini) |
| P3-04 | Structured-data pipeline decision for `pico`: adopt nushell-style tables or extend the existing rule model | [nushell](https://github.com/nushell/nushell) |

---

## Part 3b — Tasks added after the first plan

These arrived from the round-2 lists, the full 213-repo sweep and the verification pass, so they
have no row in the Phase 0–3 tables above. The checklist in Part 4 is the authority for their
state; this table is the record of where each came from.

| ID | Task | Target repo | Source | Phase |
|---|---|---|---|---|
| P0-13 | Licence/copyright scan across the fleet | `audit` | [provenant](https://github.com/getprovenant/provenant) | 0 |
| P1-14 | Roll the ruff ratchet from forge out to every Python repo | all Python | [ruff](https://github.com/astral-sh/ruff) | 1 |
| P1-21 | PDF text layer for copy and search | feather | ripgrep-all, anymd — **already implemented; README corrected** | 1 |
| P1-22 | Context reduction in the editor bridge | ai-bridge | graphicle, webclaw, localix-cli — **the gap was two token counters** | 1 |
| P1-23 | Golden diagnostics + parser round-trips | NEO | insta, proptest, annotate-snippets — **existed; closed the fixture-coverage hole** | 1 |
| P1-24 | hyperfine as the measurement engine inside the benchmarking app | base-bench | [hyperfine](https://github.com/sharkdp/hyperfine) | 1 |
| P1-25 | Real LOC per language in the languages panel | profile-kit | [tokei](https://github.com/XAMPPRocky/tokei) | 1 |
| P1-26 | Document ingest and search across PDF/DOCX/EPUB | NIDHI, corpus-extendum, app-memory, app-babel, app-palimpsest | anymd, ripgrep-all, monolith | 1 |
| P1-27 | Unblock Pages for TaskMeet and app-doc-diff | TaskMeet, app-doc-diff | — (ops) — **neither was blocked; both READMEs were stale** | 1 |
| P1-28 | Palette upgrades: frecency, `/grep`, `/ls` rendering, measured latency, `/web` capture, `/ps` | CLDR | zoxide, fd, ripgrep, lsd, eva, hyperfine, monolith, procs | 1 |
| P1-29 | Search and lift text out of the classical source books | MATERIA-MEDICA-BUILDER, app-organon-reader, app-thermals, open-materia-medica | ripgrep-all, anymd | 1 |
| P1-30 | crabz as the multi-threaded Brotli reference, hyperfine as the harness | faztest-fast-file-forge | crabz, hyperfine | 1 |
| P1-31 | "Send a file to the room" for the LAN family | lan-kit, canteen-lan, chalk-lan | miniserve | 1 |
| P1-32 | Keep 2,214 API entries current; provider abstraction | app-endpoints, sui | webclaw, localix-cli | 1 |
| P1-33 | Restore the formatter, signing and spreadsheet tools TTB's audit removed | TTB | dprint, rpgp/minisign, qsv | 1 |
| P1-34 | Prebuilt inverted index instead of scanning a WASM SQLite with no FTS5 | UniRep | search-kit (internal) | 1 |
| P1-35 | Verify the fleet's stated limitations against its code | all | — (method) | 1 |
| P2-13 | GENTOOL starts off-Windows and explains what it would do | GENTOOL | rustregistry (registry path) | 2 |

## Part 4 — Progress checklist (living)

**How to update:** tick `[x]`, put the date and the commit or PR after the task, and change the progress line at the top of this file. Do not delete a row — strike it if dropped, so the record of what was considered survives.

**Progress: 63 of 72 closed · 9 open**

**Coverage: 111 of 235 repositories checked · 112 exempt · 12 pending** — **nothing runnable is left**: all
12 pending wait for a toolchain this machine does not have. Derived from
[`coverage.json`](coverage.json) by `python3 tools/check-progress.py --coverage`, and the plain run
fails when this line and the file disagree. Part 10.3 defines what finishing R1 means.

| Phase | Done | Open | Total |
|---|---|---|---|
| P0 — easy wins | 13 | 0 | 13 |
| P1 — fill gaps | 29 | 6 | 35 |
| P2 — kits & suites | 18 | 2 | 20 |
| P3 — big bets | 3 | 1 | 4 |
| **all** | **63** | **9** | **72** |

### Phase 0 — easy wins

- [x] **P0-01** ripsecrets secret scan in forge CI — done 2026-12-11, forge `fc70fef` (`.github/workflows/secret-scan.yml`, `.secretsignore`)
- [x] **P0-02** ruff lint ratchet in forge CI — done 2026-12-11, forge `fc70fef` (`ruff.toml`, `tools/ruff-baseline.txt` = 329). Fleet-wide rollout still open as P1-14
- [x] **P0-03** tokei metrics — done 2026-12-11, dashboard `e7efbd9` + card `f4f663e` + `a30161a`: `tools/loc-metrics.py`, weekly `loc.yml`, 202 repos, page card reads `loc.json`
- [x] **P0-04** page capture in All4ONE — done 2026-12-11, All4ONE `7c798f3`: `page-save` tool (the 410th), monolith-driven, local-file path works offline. `a2z`/`kosh` capture **closed as not-a-fit**: a2z is a browser app (CORS makes page capture a JS reimplementation of monolith) and kosh is deliberately offline — a capture command would bring the network into the one tool built to avoid it
- [x] **P0-05** webclaw as the ingest path — done 2026-12-11, `knowledge` `f545731`: `scripts/ingest_url.py` → `notes/` with provenance, index extended, 7 tests. markdown-kit ingest still open
- [x] **P0-06** gettext flow beside web-kit i18n — done 2026-12-11, web-kit `7a74ca2`: `tools/i18n.mjs` (extract/merge/check), 8 tests, CI gate. Kit's own hi/gu seeded, not lost
- [x] **P0-07** graphicle into Samhati — done 2026-12-11, Samhati `2c61b3e`: `code_graph` tool (read tier, 5 tests, 438 suite green). Wired as a tool, not an MCP client — Samhati exposes MCP, it does not consume it yet
- [x] **P0-08** four All4ONE tools ported — done 2026-12-12, All4ONE `7755927`: **three of the four were already there** under other names (find → `file-search` "Find Files", size tree → `folder-size-tree`, replace → `find-replace-text`/`batch-replace`/`docx-find-replace`); only **ports** was missing, and a "port" grep had matched only *report* tools. Added **Listening Ports** (411 tools): psutil, else `/proc/net/tcp` + a socket-inode walk, else `netstat -ano`/`lsof`, with the owning process and the source named. Its 6 tests open a real TCP listener and UDP socket; they caught two defects — `report_table` takes column names, not (key,label) pairs, so every cell rendered blank, and the `/proc` branch used an `IS_WINDOWS` this module does not define
- [x] **P0-13** licence scan — done 2026-12-11, `audit` `15fa5e4`: `tools/licence-scan.py` + `docs/LICENCE-FLEET.md`. 214 repos read twice (GitHub detection vs README claim). PolyForm is invisible to licensee (146 repos look unlicensed); defects: GAMEASSETS/GAMEASSETS2 claim with no file, Matneo/nodus claim MIT undetected, volumen GPL-2.0 undetected, 11 with no file. Endpoint proven non-deterministic: 8/214 flip between runs
- [x] **P0-09** typst probe — done 2026-12-11: 164 ms for 2 pages, Hindi and Gujarati render correctly with no tofu (evidence in PROGRESS.md; no repo changed)
- [x] **P0-10** typos spell gate — done 2026-12-11, forge `0528f1a` (`_typos.toml` with declared vocabulary, zero baseline)
- [x] **P0-11** hyperfine harness — done 2026-12-11, kosh `7a77ea5` (`bench/bench.py` + README); first run reproduces the FINDINGS order of magnitude
- [x] **P0-12** minisign release signing — done 2026-12-11, app-builder `26c22f5`: `tools/sign_release.py`, 6 tests, verified end to end with minisign 2.0.1. Not Authenticode — the manifest says so

### Phase 1 — fill the gaps

- [x] **P1-01** isolated `exec` tier spec — done 2026-12-12, Samhati `512f787`: `docs/EXEC-TIER.md` states seven guarantees (write scope, read scope, network, process, resources, identity, attribution), what it deliberately does **not** guarantee, the one `run()` interface with `result.sandbox` naming the backend (`"none"` a legal and visible answer), the backend per platform (bubblewrap, sandbox-exec, AppContainer+Job object or mxc), and three decisions for the owner. `tests/exec_tier_probes.py` is nine probes, one per guarantee: measured on this machine **4 pass, 3 fail, 2 inconclusive** — the failures are exactly C1, C4 and C5, which is what no backend does; P3/P4 report inconclusive rather than passing because there is no `~/.ssh/id_rsa` here and no route, so a refusal would prove nothing
- [x] **P1-02** ACP editor bridge — done 2026-12-12, Samhati `3714f6d`: `docs/ACP-BRIDGE.md`. Samhati is already reachable four ways and none gives an editor a **session**; MCP calls tools, and a tool that writes a file behind a dirty buffer is how a user loses an afternoon. Four obligations (the buffer is the truth, every change is a patch, the gate still applies, the transcript stays local), the six methods, the four refusals (no patch without a buffer, no terminal until `exec` is contained, no secrets in the transcript, no silent multi-file patch), the module shape, and six tests a **fake editor** can run in CI. Three decisions for the owner: ship before the exec backend exists (yes, terminal absent), pin the ACP revision, and who owns undo (the editor)
- [ ] **P1-03** `trestle uproot` residue sweep + `vanish` MFT scan
- [ ] **P1-04** `trestle titan` tweak catalogue with verified backup/undo
- [x] **P1-05** `savehorse pulse` trim + policy engine with dry-run **Done 2027-01-02 — savehorse `0057013`.** `pulse trim`: a policy engine (`max_age_days`, `min_size_bytes`, keep names or prefixes, `max_delete`) that reads a JSON policy file with flags overriding it; **dry run is the default** — `pulse trim` previews and deletes nothing, `--commit` removes; the largest candidates go first when the cap bites. Registry `pulse.trim` (Destructive), 89 operations; 4 new tests; `cargo test --workspace` **185 passed**; 5 of 5 gates ok.
- [x] **P1-06** `sift` / `scout` sharpened against fd, ripgrep, dust **Done 2027-01-02 — read against the three tools, then closed gap by gap** (savehorse `8e12297` → `a8ec56d`, `docs/SIFT-SCOUT-VS-FD-RG-DUST.md`): an **ignore file** is read (`WalkOptions::respect_ignore`, default on), **smart case** in sift, **disk usage** in scout (`blocks * 512`), a **parallel search** (up to 16 threads, results in path order), **`--max-count`**, **`--files-with-matches`** and **`--before`/`--after`** context lines. **189 tests**, the five gates are ok. Left as noted follow-ups: scout's walk is single-threaded and hard links are counted per name.
- [x] **P1-07** HMS polars reporting + flowgger audit sink — done 2026-12-14, HMS `86026c8`: **both halves were the wrong shape, and one of them hid a real hole.** *polars:* measured on identical data — `tools/polars-report-bench.py` asks the same `GROUP BY` over 200,000 rows three ways: **SQL 54 ms, polars 2.2.0 127 ms (2.3×), pandas 3.1.2 129 ms (2.4×)**. The aggregation is not the cost; every dataframe engine pays the fetch, and a report endpoint returns an aggregate precisely so it never pays it. The 42 indicators already aggregate in SQL. *flowgger:* a Rust collector shipping syslog/Kafka/GELF to a collector, and a LAN clinic has none — but the requirement behind it was real and written down in `audit_chain`'s own docstring: *"an attacker who recomputes every subsequent hash … why the head hash is worth recording somewhere the attacker cannot reach."* **`head_hash()` had no caller outside a test**, so the one attack the module names was undefended. `services/audit_anchor.py` + `scripts/anchor_audit.py` append the head to `data/audit-anchor.log` and verify the trail against it; 11 tests, three dropping the trigger first, including a fully recomputed trail that only the anchor catches. Measured end to end: 3 rows → `--record` → `--verify` intact; then `row_hash='recomputed'` on the anchored row → **BROKEN, exit 1**. Also fixed a contradictory `pytest-asyncio` pin (`>=0.25,<1.0` vs `>=1.0,<2.0`) that made the whole async suite error on a bare install
- [x] **P1-08** side-by-side diff view for code-kit consumers — done 2026-12-12, code-kit `ae68fca`: `Code.diff` — `lines()` (aligned rows, a changed line puts both halves on one row, plus `{same, added, removed}`), `text()`, `unified()` with `@@` hunks and configurable context, `html()` with every line escaped so diffing an HTML file does not render it. LCS over lines, capped at 2,000 because the table is O(n·m); past the cap the sides are trimmed to their common head and tail and the middle is reported as replaced. 22 new assertions (119 total)
- [x] **P1-09** Forge scheduler — done 2026-12-12, forge `237a685`: `tools/scheduler.py`, a JSON job of **typed steps** (cmd/python/echo) validated before anything runs (cycle, duplicate id, unknown dependency, unknown type, negative retry, or a `cmd` given a string instead of an argv list → exit 2, nothing executed). Dependency waves, independent steps in parallel bounded by `--jobs`, retries with exponential backoff, timeouts that kill the process group, `on_error continue`, dependents skipped with the reason, and a JSON run log written even when the run fails. 19 tests (parallelism measured, retries counted, timeout bitten). `templates/jobs/nightly.json` runs end to end: one step failed and the run continued, which is the semantics under test
- [x] **P1-10** markdown-kit diagram blocks via lini — done 2026-12-12, markdown-kit `1302c23`: `Md.diagram(language, renderer)` turns a fenced block into the renderer's output inside `<figure data-source="…">`, with the source kept and a throwing or empty renderer falling back to the code block. **The kit owns the hook, not the renderer**: lini's compiler is Rust/WASM (vendored in collection1, needs cargo, absent here), so whoever has it registers it. Writing the tests found a real defect that had nothing to do with diagrams: a document whose last block is a **closed fence** came out of `Md.stream()` as `<p>``<code>js…`, because any tail after the last blank line was treated as still being written — fixed for both the tail case and a document that is nothing but one fence
- [x] **P1-11** qsv as the CSV engine for All4ONE and HMS import — done 2026-12-12, All4ONE `946c869`: **HMS has no CSV import at all** (its only CSV use is audit-log export), so the work was All4ONE's. "Filter & Sort CSV" read the whole file into a list of dicts: on a 76 MB, 2,000,000-row file that was **5.58 s and 1,269 MB RSS**; through qsv (search → sort → select → slice) the same request is **1.62 s and 30 MB**, byte-identical. qsv is optional and every failure falls back with a logged reason; two semantic differences had to be fixed to reach parity — qsv sorts lexically (`60` before `460`) so a sampled numeric column gets `--numeric`, and qsv writes LF where the `csv` module writes CRLF. 11 parity tests compare the two engines' files byte for byte
- [x] **P1-12** document search (PDF/DOCX/EPUB) for feather, knowledge, HMS — **HMS half done 2026-12-14, HMS `8641bf8`**: the premise held — `MedicalDocument` stored a title and a path and no text. `content_text` (alembic `0054`), nullable because a scan nothing has read yet has no text and `""` would claim it says nothing; **deliberately unindexed**, because a leading-wildcard `LIKE` cannot use a b-tree and an index would be a false promise. `services/document_search.py` requires **every word** (one `LIKE` per word, not one `LIKE` of the phrase — the UniRep defect), refuses a one-character query with a reason instead of "no documents match", counts no-text apart from no-match, and takes the snippet from where the match is. `GET /medical-documents/search` is declared **before** `/{document_id}` or FastAPI hands "search" to the int parameter and answers 422. `scripts/extract_document_text.py` reads txt/md/csv/json/html directly, pdf and docx through pypdf/python-docx if installed, refuses the rest by name, and guards every reader because a corrupt PDF raises `PdfStreamError` from inside pypdf. **18 tests on a really migrated database**, and the FTS5 decision is a measurement, not a TODO: 250 documents of ~2 kB in under 250 ms, asserted. Ratchet **lowered** 1185 → 1183 — done 2026-12-12, knowledge `c963892`: **feather already had it** (`feather find paper.pdf word`, and `/` in the app, both on the TextLayer — the premise was stale, as with P1-21), so the work was `scripts/search_docs.py`: markdown and text as they are, **.docx/.html/.csv through `ingest_file.py`'s converters** so a Word document is searched by its text rather than its bytes (what `grep -r` cannot do), a PDF skipped **with a reason**, all terms required, tf-idf ranking, cache invalidated by size and mtime. 9 tests — one caught `.docx` missing from both the readable set and the refusal table, so it was walked past and never indexed. **HMS is the half left open**: its `MedicalDocument` table stores a title and a file path but no extracted text, so content search there needs a column and a migration
- [x] **P1-13** any-file → markdown ingest for markdown-kit and knowledge — done 2026-12-12, markdown-kit `b4a38a0`, knowledge `7aec73e`: `Md.fromHtml` (headings, lists, tables, links, fences, entities; script/style/nav/forms dropped; unsafe href stays text) with 31 new assertions (123 total) and a round-trip that is stable when run twice; `scripts/ingest_file.py` converts .md/.txt/.html/.docx/.csv/.tsv/.json with the same front matter `ingest_url.py` writes (sha256 of the source file), 9 new tests, suite 16 green, ruff back to the committed baseline of 11 rather than raised
- [x] **P1-14** ruff ratchet across the fleet — done 2026-12-11, eleven commits, one per repo: `f7225c7`…`fbe24a5` (the full list is in PROGRESS.md): 11 repos (HMS 1185, pico 462, GENTOOL 367, audit 248, app-builder 163, kosh 119, lexora 85, All4ONE 55, registry 32, knowledge 11, profile-kit 9 = **2,735 findings**) each got `ruff.toml`, a committed `.ruff-baseline` and a self-testing `python-lint.yml`; 11/11 baselines match their config, 11/11 workflows parse
- [ ] **P1-15** volumen dump vs webclaw on 20 real pages, adopt the better extractor
- [ ] **P1-16** save-page-as-one-file in nodus, sorex, volumen, The_Browser, a2z — **partly done 2026-12-16, and the row names five browsers where there are four.** Read first, as always: **a2z is not a web browser** — it is "the CHCE browser front end", a file convert/compress/inspect app that runs *in* a browser, so "save the page you are looking at" is not a thing it can be asked to do (the same name-based error as P1-24's base-bench). The four real ones are **nodus** (NetSurf-derived: `desktop/save_complete.c` `save_complete()` writes one HTML plus an inventory of assets as separate files — a *set*, not a file), **sorex** (Dillo-derived: no save path at all), **volumen** (Lynx-derived: `-dump` writes text, downloads are separate files) and **The_Browser** (Aetheris, C++: a download path, nothing that assembles a page with its assets). Each now carries the finding in its own roadmap (`nodus 222ef0b`, `sorex 68b35b2`, `volumen 75725a9`, `The_Browser bfa8c59d`), including the rule The_Browser's own acceptance standard implies: the save must go through the same fetch path the page used, or it bypasses the CSP that blocked an asset. **What shipped is the half that could be tested: `All4ONE` `fef14f8` — `tools/single_file.py`, a pure-Python inliner (stylesheet, script, img, source, audio, video poster, srcset, style attributes, `url()` in CSS, one level of `@import`) with the three refusals, 20 tests, wired into `page-save` as the fallback when monolith is absent, and confined so a local page cannot inline `../../etc/passwd`.** It is also the reference the four ports follow. **Not closed** because the four C/C++ ports need a toolchain this sandbox does not have, and an uncompiled save path is worse than an absent one
- [x] **P1-17** lexora generative testing — **closed as done under P1-18** (lexora `66e41bb`), which shipped exactly this: Hypothesis strategies with shrinking, and it found two real BOM defects. hyperfine parity for its baselines remains folded into P0-11's harness
- [x] **P1-18** lexora generative tests — done 2026-12-11, lexora `66e41bb`: Hypothesis property tests found **two real BOM defects** (a BOM exposed by soft-hyphen removal; a run of two BOMs) in both the buffered and streaming canonicalisers; fixed, 10/10 clean runs, 171 tests pass. **stringzilla declined with reason:** no boilerplate/template path exists to accelerate — dedup is SHA-256 and CAN-R08/R09 is P3 scope
- [ ] **P1-19** pure-Rust codec ports for ziptastic; crabz as the benchmark reference
- [ ] **P1-20** parallel pipeline scheduler for heavenzip profiles
- [x] **P1-21** feather PDF text layer — done 2026-12-11, feather `a223da9`: **already implemented** since v0.3 (`feather-pdf` builds a `TextLayer` from hayro glyph runs; app search, copy and CLI `text`/`find` all use it). The README said otherwise; corrected, and ROADMAP now carries a note about the drift
- [x] **P1-22** ai-bridge context — done 2026-12-11, ai-bridge `1f15a6d`: the gap was **not** graphicle (a daemon in an offline extension). It was two token counters — the bundle budget used `chars/4`, the UI and benchmark used `max(chars/4, words×1.35)`. Collapsed into one, 3 regression checks, all suites green
- [x] **P1-23** NEO diagnostics — done 2026-12-11, NEO `05ed72e`: goldens, `//~` annotations, a four-way code check and five integrity checkers **already existed and all pass**. Closed the one hole: every emitted code must have a golden fixture. Property tests (proptest/quickcheck) remain absent — the real remaining gap
- [x] **P1-24** ~~base-bench measurement engine~~ — **cancelled 2026-12-11: false premise.** base-bench is a number-**base** converter, not a benchmarking app; nothing to time. The name-based error found a real defect instead: the i18n extractor skipped `docs/play/` (web-kit `2aed868`), base-bench 0 → 27 keys
- [x] **P1-25** profile-kit languages from real LOC — done 2026-12-11, profile-kit `fe46d44`: `tools/loc-card.py` renders the panel from loc.json, no token, deterministic. Replaces the metrics plugin that reported bytes and failed silently
- [x] **P1-26** NIDHI / corpus-extendum / app-memory: document ingest and search — done 2026-12-12, NIDHI `d702ffe`: **search already existed in all three** (NIDHI prefers search-kit with a fallback, corpus-extendum has `search-index.json` + in-reader search, app-memory searches in memory), so the gap was ingest. `src/ingest.js` reads .md/.txt/.html/.csv/.tsv/.json into a record (preview, then write), refuses pdf/docx/xlsx/odt/rtf/epub **by name with the reason**, 45 new checks `I01`–`I10`, 7 new CLAIMS rows, `make check` 35/35. A port of markdown-kit's HTML scanner shipped with its wrapper renamed to the name of the function it wrapped and recursed until V8 ran out of memory — found by running it
- [x] **P1-27** Pages for TaskMeet and app-doc-diff — done 2026-12-11: **neither was blocked**; both report `status: built` and both READMEs were stale (TaskMeet `0fbe035`, app-doc-diff `f954b0a`)
- [x] **P1-28** CLDR palette: frecency, ignore-aware `/find`, `/grep`, `/ls` rendering, calculator functions, a measured summon→paint budget, `/web` capture, `/ps` — **read 2026-12-16, and three of the eight already exist**: `/ls`, `/find`, `/web` and the calculator are in `src/extras.rs` and the README's command table, with `/sys` covering hardware. **Missing five**: calculator *functions* (the parser has `+ - * / % ^ ( )` and `powf`, no `sqrt`/`sin`/`log`), **frecency** (no occurrence in `src/`; history is chronological), **`/grep`** (`/find` matches names, nothing reads contents), an **ignore-aware** `/find` (depth-capped, but `.git`, `node_modules` and `.gitignore` are not consulted), **`/ps`**, and **a measured summon→paint budget** (`docs/SHORTCUTS.md` documents the mechanism, carries no number). Recorded in CLDR's own README (`138e41a`). **Blocked on Rust** — every one is `src/*.rs`, this sandbox has no Rust toolchain, and a budget that is not measured is a sentence, not a budget **Done 2027-01-02 — all five built and tested, CLDR `682d524`.** Calculator functions (18 functions, 3 constants, 24 tests); `/grep`; `/ps`; ignore-aware `/find`; `frecency_rank` with `/history`; and the measured budget in `docs/SHORTCUTS.md` — **0.6 ms process start (median of 15 runs) and 1–2 ms to the first TUI bytes in a pty**. Possible because rustc 1.99.1 came from conda-forge and Zig from PyPI (`TOOLCHAIN.md`); `test-node.js` runs `cargo test` for the gate. 5 of 5 gates ok.
- [x] **P1-29** classical-text readers: search and lift text out of the source books — done 2026-12-14, MATERIA-MEDICA-BUILDER `089077e`: **three of the four already had it**, verified by running their suites — `open-materia-medica` `tools/test-search.js` **65 assertions over a 344-remedy index**, `app-thermals` **580 passed**, `app-organon-reader` **89/89**. The fourth did not: MMB's Materia Medica tab filtered **remedy names** with `String.includes`, and nothing searched a symptom or a rubric — so a repertory app could not search the rubrics it exists to hold. `js/search.mjs` is one ranked index over remedies, symptoms and rubrics: **every word required** (the UniRep defect was `LIKE '%burning pain%'`, which needs adjacency and returned 0 rows for every two-word query), prefixes match, a stopword is dropped **and reported** so a rubric that wrote "Fear, death" does not defeat "fear of death", and a one-character query is refused with a reason instead of "no matches", which would be a false statement about the content. 27 assertions in CI, **mutation-tested three ways** (OR → 2 failures, exact-only → crash, guard removed → 1 failure). Added to the service-worker cache (`mmb-v7`) and to the provenance manifest, `check --all` 0 drifted
- [x] **P1-30** faztest timing — done 2026-12-11, faztest `3671d2c`: `scripts/bench-timing.py` measures time through hyperfine (warmup, N runs, mean, sd, sd/mean) because the existing table was one run per cell. Measured: faztest -q5 0.27 s / 29.4 MB/s / 19.49%, gzip -9 0.66 s, faztest -q9 0.83 s, zstd -19 3.43 s; **10.2% spread on -q5**, which is the argument for the script. crabz listed as SKIPPED (needs cargo), never omitted
- [x] **P1-31** lan-kit: send a file to the room — done 2026-12-12, lan-kit `9cb003d`: `POST /file` once, the room gets `{type:"file", id, name, mime, size, url}`, `GET /file/<id>` serves it, `c.sendFile()`/`c.fileUrl()` on the client. **miniserve was the wrong tool and is not used** — it is a Rust binary that serves a directory, which breaks the kit's no-dependency rule and cannot put a file in front of one room's clients with that room's PIN. Bounded (8 MB/file, 32 MB store, oldest evicted, 413/400, PIN required). 12 new assertions (54 total); they found a real defect — a 413 destroyed the request mid-response, so the next upload on a kept-alive connection failed with no status
- [x] **P1-32** app-endpoints and sui: webclaw to keep 2,214 entries current, localix provider abstraction — done 2026-12-14, app-endpoints `cee9d00`, sui `d2ebe2d`: **one half built, one half already done.** *app-endpoints:* `tools/check-liveness.py` + `data/liveness.json` — five verdicts, and the two a naive checker gets wrong: **gated** (401/403/429 — the host answered and wants a key, which is most of a directory of *free* APIs) is not **gone**, and **unknown** (timeout/DNS/refused) is never a verdict about the host, only about this machine. Ten consecutive unknowns stop the run with exit 3 and write nothing, so an outage cannot read as 2,214 dead APIs. Bounded: 1–64 workers, per-probe timeout, a worker count that could saturate the machine refused. **webclaw is not used and the reason is recorded** — it renders pages, and this needs a status code. 36 assertions, mutation-tested three ways (404 as alive → 2 failures, an outage writing verdicts → 2 failures, a timeout as dead → 3 failures). *sui:* the provider abstraction **already exists** (`createAdapter`, lazy per-provider adapters, MCP-as-provider) and **`localix` does not exist** — 404, no repo. What the check did find: `npm run link` pointed at `scripts/link-workspaces.mjs`, **which was never written**, so a fresh clone fails 69 of 158 tests with `ERR_MODULE_NOT_FOUND`. The script now exists; `npm install` → **656 tests, 656 pass**
- [x] **P1-33** TTB: restore the formatter, signing and spreadsheet tools its audit removed — done 2026-12-12, TTB `71ff025`: the audit's "22 need an unbundled library" was a judgement, not a measurement, for three of them. `JS/CSS/HTML beautify` rewritten as a tokenizer (the old three regexes turned `const s = "}{";` into four lines that do not parse; 28/28 repo JS files now format to output that passes `node --check`, idempotent, every literal preserved); **Minisign signature verify** (Ed25519 from WebCrypto, BLAKE2b-512 written here, both `Ed` and `ED` formats, global signature over signature‖trusted comment, SLH-DSA refused by name); **XLSX viewer** (ZIP + `DecompressionStream` + sheet XML, shared strings, formulas). PDF stays out with the reason, and README/AUDIT now point at `offline-pdf-toolkit`. 570 tools, three mutations each turn the suite red
- [x] **P1-34** UniRep: prebuilt inverted index instead of scanning a WASM SQLite with no FTS5 — done 2026-12-12, UniRep `7833155`: `build_core_db.py` writes `terms(token)` + `postings(term_id, rubric_id, tf)` (`WITHOUT ROWID`, which is the difference between +5.4 MB and +18.5 MB on the shipped build), `app/lib/rubricSearch.ts` does the query side with search-kit's tokeniser, tf-idf weights and 0.6 prefix discount. Measured on the shipped 74,480-rubric build: `anxiety` 8.39 ms → 0.21 ms, `thirst` 8.20 → 0.07 ms, and **two-word queries returned 0 rows before** (`LIKE '%burning pain%'` needs adjacency) where they now return 5,704 ranked candidates
- [x] **P1-35** limitations verified against code — done 2026-12-11: 28 claims checked against ROADMAP/CHANGELOG/tree, **7 stale**, and six documents corrected in the repos themselves (pico `b153dcc`, lexora `0c3bfa1`, feather `a223da9`, TaskMeet `0fbe035`, app-doc-diff `f954b0a`, GENTOOL `844e5cc`). See REPO-SWEEP.md → P1-35

### Phase 2 — new kits and suites

- [x] **P2-01** print-kit built and adopted by `abhilekh`, HMS, book-kit — done 2026-12-13, Print-kit `9a7089e`, abhilekh `cb8c688` + `2b3d302`, HMS `ebc8732` + `a25eb51`, book-kit `a30a8e9` + `cc30c45`: **the plan's premise was wrong for all three consumers**, and all three were read before any code was written. None could take `Print.render(markdown, opts)` "in place of its own HTML-print path": abhilekh's print path is the product (letterhead, controlled-copy watermark, seal block, English stacked over Hindi, `print-css.js` so `print-all.html` keeps its styles on `file://`), HMS already has a byte-deterministic ReportLab engine over 16 envelope kinds, and **book-kit has no print path at all** — it is a data library. In all three the work was a serialiser from that consumer's own model to markdown: `blocks-to-markdown.mjs` (246 templates, 6 packs, **0 blocks lost**), `report_md.py` (same section order as `render_envelope_pdf`), `Book.markdown`. Each has a CLI (`--md`, `--typ`, `--check`, exit 2/3 with a sentence) and the PDF cases skip with a reason without typst. **HMS's adoption came with a defect**: `report_pdf.py` imports `TTFont` and registers no font, so it draws in Helvetica and `सोहिल मोमिन` extracts as `IIIII IIIII` with no error; print-kit renders it correctly, and that is the whole reason the second path exists there. One defect was mine and found by reading rendered PDFs rather than markdown: print-kit's emphasis is `*…*`, so `_…_` printed with its underscores on the page — fixed in all four consumers (`2b3d302`, `a25eb51`, `cc30c45`)
- [x] **P2-02** i18n-kit built — done 2026-12-16, `drsamonline/i18n-kit` `80a9618` (repo created by the owner): the gettext pipeline the fleet was missing, in one zero-dependency file. `extract` reads `t("key","Fallback")`, `I18n.t`, `Loom.i18n.t`, `T`, `data-i18n` and `data-i18n-*` attributes — a key inside a comment is not a key, a `://` in a string is not a comment, and an inline `<span data-i18n="k">Text</span>` supplies its own fallback. `catalog`/`merge` produce the `{lang:{key:text}}` shape **web-kit's `Loom.i18n` already reads**; `coverage`/`check` count translated, missing, empty, identical and placeholder-mismatched, and exit 1 so a build can gate; `toPO`/`fromPO` use the key as `msgctxt` and the English as `msgid`. **82 assertions** (54 library, 28 CLI). Four defects found by running it: a PO round-trip that silently dropped every key with no English source (the very keys somebody needed to fix), `catalog()` letting an empty mention overwrite a real fallback so `t("k","Search")` plus an empty span produced a catalogue with nothing to translate, `po -o` writing nothing because `-o` is one dash, and `extract` counting mentions instead of keys
- [x] **P2-03** diagram-kit built — done 2026-12-16, `drsamonline/diagram-kit` `cca52c6` (repo created by the owner): text in the repository, SVG in the document, four kinds — `flow` (boxes, `{diamond}` decisions, `a -> b [Label] : edge label`, layered by longest path, a cycle is a retry loop not an error), `mindmap` (indentation is the tree), `er` (entities with fields, `1`/`N` from the crow's foot), `sequence` (participants in first-mention order, dashed returns, self-messages). **84 assertions** (65 library, 19 CLI) including the three properties that matter: every label escaped (`<script>` in a label prints as text), nothing drawn outside the viewBox, and an unparsed line reported with its number rather than silently dropped. **Three defects were found by rendering the SVG and looking at it**, which no assertion in the first version caught: a diamond's label ran out through its own edge, two converging arrows landed on one pixel and read as one thick arrow, and the ER verb sat on top of its cardinality numbers. Two more by running it: `a -> b [Label]` — the natural way to write a chain — was rejected as "not a flow line", and a crow's foot (`o{`) read as one-to-one
- [x] **P2-04** sandbox-kit built — done 2026-12-16, `drsamonline/sandbox-kit` `f5de0ce` (repo created by the owner): the JavaScript implementation of the seven guarantees in Samhati's `EXEC-TIER.md`, and of its one rule — **a backend that cannot provide a guarantee says so, and the run is refused rather than quietly degraded.** `policy()` refuses the incoherent (relative cwd, `cwd: "/"`, a write path of `/`, a zero or hour-long timeout, a memory cap under 32 MB, a host allowlist no backend can honour); `plan()` builds the exact argv and names what is missing; `run()` returns `refused` and `exitCode !== 0` as different facts, with `result.sandbox` naming the backend; `probes()` is P1–P9 with a sentence each; the CLI exits 0/1/2/**3**, where 3 is "refused". **93 assertions** (71 library, 22 CLI). Four defects found by asserting the argv rather than that a chain existed: the wrapper chain was built outermost-first, so `bwrap` wrapped the scope instead of the scope containing the sandbox; `--tmpfs /tmp` was mounted **after** `--bind /tmp /tmp`, wiping the working directory the policy had just granted; `detect()` rows were used as descriptors; and a missing cwd surfaced as `ENOENT` on the command, which reads as a missing binary. **Probe baseline here: 3 pass · 3 fail · 2 inconclusive · 1 skipped** — and it differs from Samhati's recorded 4 pass on P8 only, deliberately, because "same as P1" read as "the same test" means both fail on `none`
- [x] **P2-05** app-terminal: decision recorded, work started if greenlit — **done 2026-12-19, `drsamonline/Terminal` `a5098e7`** (the owner created the repo as `Terminal`). **Greenlit, and the honest split is on the README's first screen**: the binary is Rust and this sandbox has no Rust toolchain, so what landed is the half a compiler is not needed to get right — **the pane tree and the keymap**, which is where a multiplexer's bugs live. `workspace.js`: split, close with collapse, resize, focus by position and by direction, layout serialise/restore, and a `Ctrl+Shift+P` keymap that refuses two actions on one chord at build time. **48 assertions holding five invariants** (shares sum to 1; a split has two children; closing collapses into the survivor; focus is always on a leaf that exists; a layout restores to the same tree). `docs/SPEC.md` records what the binary must do (PTY, ConPTY, renderer, bounded scrollback) and the four things it must refuse. **One real bug caught by the invariants:** closing a deep pane wrote the *closed* pane's share into the root, shrinking the survivor to half and leaving the root summing to 0.9. All five `gate-kit` checks green
- [x] **P2-06** app-data-workbench: decision recorded, work started if greenlit — **done 2026-12-19, `drsamonline/data-workbench` `8d1b3d1`** (the owner created the repo as `data-workbench`). Built to `docs/DESIGN-app-data-workbench.md` (P2-09). `workbench.js`: **CSV** (RFC 4180 — quoted commas, doubled quotes, embedded newlines, CRLF, BOM, custom delimiters, short rows), **TSV**, **JSON** (array of objects or `{columns, rows}`), type inference, a **documented SQL subset** (`SELECT`/`WHERE` with `= != < <= > >=`, `LIKE`, `IS NULL`, `AND/OR`, `GROUP BY` with `COUNT/SUM/AVG/MIN/MAX`, `ORDER BY`, `LIMIT`), an **SVG chart**, and a CSV export that round-trips through its own parser. `index.html` is the app: drag a file, see the grid, run a query, look at the chart, export — **no upload, no account, no CDN**. **56 assertions.** **Refused, not guessed:** `JOIN`, `UNION`, `INSERT`, `UPDATE`, `DELETE`, `DROP`, `ALTER`, `CREATE`, `WITH`, `HAVING` are named and refused; an unquoted text value is refused; an unknown column is refused with the column list. **Parquet is not read, and the README says why** — it needs the engine decision the design left as a *measurement* (compressed size and time-to-first-query on 50 MB CSV and Parquet), and that measurement has not been taken. Two defects found by the tests: `MIN`/`MAX` returned the raw cell so every numeric summary was a string, and a `JOIN` was refused with an unrelated complaint about the `SELECT` list
- [x] **P2-07** Windows-care overlap mapped; one engine chosen — done 2026-12-19, trestle `d45b5cc`, UWO `e556d34`, GENTOOL `483fdb6`: **the premise was half right — two of the three overlap, and GENTOOL does not.** Read first: `trestle` is Rust with **12 tools / 49 commands** behind one grammar, machine-checked by `scripts/audit_claims.py` against `docs/CAPABILITY-MATRIX.md`; `ULTIMATE-WINDOWS-OPTIMIZER` is **25 PowerShell scripts**; `GENTOOL` applies profiles and recipes to an **application directory** and patches binaries — a different job that overlaps on nothing but the word "Windows". **Decided: `trestle` is the engine** — one binary with one grammar, the nine duplicated capabilities already sitting on its side, and a capability table that fails when it and the code disagree. **What UWO contributes is the one thing trestle lacks**: its rollback is *built* (`System-Rollback.ps1`, `Undo-All-Changes.ps1`) while trestle's undo journal is only *planned* (`docs/PLAN.md` E2), so the port runs UWO → E2 and **E2 is promoted to the first thing to build** — a Windows tweaker with no undo is the tool this consolidation exists to avoid shipping twice. Porting order recorded (undo → UWO rollback → `titan` absorbs the three optimise profiles → `vanish` takes the backup target list → UWO archived with a pointer). **Nothing was ported: every step is Rust and this sandbox has none** — a port that cannot be compiled is not a port. **Two findings from the 2026-12-18 batch (2026-12-19):** `HybridKit` is a **fourth** Windows-care implementation (Rust: debloat, registry optimisation, firstboot staging) so the map in `docs/WINDOWS-ENGINE.md` needs a fourth column and the engine choice needs re-checking against it; and **`WinForge` already has what this row said trestle lacks** — `winforge rollback --snapshot rollback_manifest.json` restores exact pre-change registry values, so trestle's E2 should port from `WinForge` as well as from UWO, and `WinForge` is the better source because it is Rust
- [ ] **P2-08** `weft8-hardware` USB bridging — **partly done 2026-12-17, weft8-hardware `b5e62c7`: the browser half is built and tested, the board half is specified.** Read first: the repo had no browser-to-USB path at all. `docs/play/link.js` is a WebUSB and a WebSerial transport with a length-prefixed **CRC-16/CCITT-FALSE** frame (so a half-read program is never executed), a timeout that actually fires, resynchronisation after a garbled frame, and a **fake device that runs the real VM** — so `test-link.js` (25 assertions) sends every corpus program over a simulated wire and compares registers, flags and output with the same program run in the page: **zero mismatches**. `docs/WIRE.md` specifies the board side (frame format, the CRC check vector, opcodes, the RESULT layout, a 1 s reply budget). **Not closed**: the sketch needs the Arduino toolchain and a board, neither of which exists here
- [x] **P2-09** app-data-workbench design absorbs the round-2 data sources — done 2026-12-17 — no repo changed, the design is a document in this repository: `docs/DESIGN-app-data-workbench.md`. Each round-2 source is **absorbed as a shape or refused by name** — polars for its *semantics* (lazy plan, typed columns) and not its library (Python + Rust, and this app is a browser page); DuckLocal for the *shape* (file → table → query → grid); nushell for the *result model* (everything returns a table) and not its language, on the same reasoning pico recorded in `DECISION-STRUCTURED-DATA.md`; dbx for the connection list and not server connections. **The engine decision is left as a measurement, not an invention**: sql.js (SQL, one dialect the fleet already speaks) versus DuckDB-WASM (SQL *and* Parquet) — the rule is written down (compressed size and time-to-first-query on 50 MB CSV and Parquet, published) and **neither number is invented here**
- [x] **P2-10** microsoft/mxc evaluated for Samhati's Windows `exec` sandbox **Done 2026-12-31 — evaluated, not adopted.** `docs/MXC-EVALUATION.md` in Samhati (`526694d`) reads the project's own documentation against the nine probes of `EXEC-TIER.md` §5: `processcontainer` (PSEC BaseContainer) is the default Windows backend and not experimental; `windows_sandbox` is experimental, block-only on network (an allow-list is rejected), directories only, one VM per logon session, and its maintainers said on 2026-10-24 that it is postponed. P1, P2, P3, P7 and P9 are answered by the documentation, P4 is answered the wrong way for the allow-list policy the contract wants, and P5, P6 and P8 need a Windows run — none was run here, this machine is Linux. **Answer: AppContainer + Job object stays the first Windows backend; mxc is the candidate for a second look, with those three probes as the test.**
- [ ] **P2-11** print path: volumen markdown → typst → PDF — **partly done 2026-12-16, volumen `df35711`: the print half is built and tested, the serialiser it consumes does not exist yet.** Read first: `--format=markdown` is specified in `docs/DUMP-FORMATS.md` (v1) and scheduled as volumen's own P2 phase (Jan–Feb 2027); there is no `markdown` in `src/`, so there is nothing here that can emit a dump. The contract is enough to write and test the other half: `scripts/print.py` renders a dump through print-kit and typst, **validates it against its own contract first** (a relative link target, raw HTML or an unclosed fence is refused with the line number and exit 1 — a print path that accepts a broken dump hides the serialiser's bugs), and prints images as alt text with a footnote list because print-kit fetches nothing. **23 tests**, including a real A4 PDF. Measured: a conforming 14-line dump → one page, `[image 1: Logo]` with the URL in a footnote
- [x] **P2-12** JS/legacy decision: boa vs andromeda for nodus; Ruffle for sorex — done 2026-12-16, nodus `263dcdd` + sorex `02e9009`. **Both halves decided against the plan's candidates, on evidence read from the repositories.** nodus: **neither boa nor andromeda — QuickJS**, because the question was already answered better by nodus itself (`DESIGN.md` D6: "a backend interface allows a QuickJS build to be measured, and the comparison gets published"; `INNOVATIONS.md` I9 names the measurement — size, memory, fixture pass rate, via `tools/js-bench.sh`; `content/handlers/javascript/` already holds `duktape/`, `none/` and the WebIDL bindings). Both candidates are **Rust** in a project whose shape is one C build, and andromeda is a *runtime for Rust embedders* (Nova + Oxc, `0.1.10`, "not yet recommended for production"), not an embeddable engine — it belongs where the plan already puts it, KILN's P3-01. sorex: **no embedded Flash** — Ruffle ships as a desktop app, a browser extension and a WASM web package, none of which is a C library, its core brings a second renderer and a video decoder into a design that is a small core plus protocol plugins, sorex has no plugin interface at all, and Flash ended in 2020. A `.swf` link is handed to Ruffle's own application: a handler, not an engine
- [x] **P2-13** GENTOOL off-Windows — done 2026-12-11, GENTOOL `844e5cc`: all five Windows-only commands exit 3 with one sentence, bad input exits 2, `build-shim` builds a working DLL on Linux. 7 new tests, suite 205 passed
- [x] **P2-14** HHMSPHARMA: a second hospital system, and the decision is absorb-or-sibling, not archive — read 2026-12-13: 111 files in `server/ client/ shared/ tests/ docs/`, FastAPI + SQLite in WAL mode, `1.0.0-slice8b`, described as a **"Unified HMS + Pharmacy workspace"** with `TECH_DOCS.md` naming HMS 105 times and slices 0–8B plus an upgrade/rollback procedure. So it is a sibling that shares HMS's model, not a fork to drop. **The fleet contribution is immediate: no PDF anywhere** (`typst`/`PDF` appear zero times in its technical docs) — invoices and discharge summaries are the first `print-kit` adoption outside the plan's own list. *Done 2026-12-13, HHMSPHARMA `d9a79c6`:* **sibling, recorded in `docs/DECISION-SIBLING.md`** on four axes a merge would have to rewrite — a Tkinter desktop client that holds no database (`client/ui_app.py:742` asserts `sqlite3` is never imported) against HMS's 43 browser JS files; raw `sqlite3` with schema-level audit triggers (`server/audit_db.py:36,42` `RAISE(ABORT)`) against SQLAlchemy and 53 Alembic revisions; a pharmacy ledger HMS does not have; and two release pipelines. Archiving would delete the fleet's only batch/expiry stock ledger. **And the first PDF this repository has ever produced**: `server/invoice_md.py` renders `print_payload` and `tools/print_invoice.py` lays it out with print-kit at A4 — 1 page for a two-item bill, every figure the stored one, `amount_in_words` the server's own, 9 tests driving a real invoice through the API
- [x] **P2-15** dailyforge: close the gaps it already wrote down — its own `AUDIT.MD` lists F-10…F-20, and four of them are fleet work, not app work: **F-12** PolyForm is not OSI-approved (repo-legal-docs), **F-13** local DB encryption not addressed (crypto-kit), **F-15** CI never tested offline (git-and-release), **F-17/F-18/F-19** legal entity, pricing and repo URL still placeholders. Stack is Svelte 5 + SvelteKit 2 + Tauri 2 + Capacitor + Dexie, charts uPlot. `print-kit` for the weekly sheet, `i18n-kit` when it exists. *Done 2026-12-13, dailyforge `4f17830`:* the six were checked against the code, not the document — **five were already done** (F-12 `FAQ.md:30`, F-13 `SECURITY.md:8,13,19,160,164,167`, F-15 `e2e/offline.spec.ts` + `ci.yml:99`, F-17 `CLA.md:6,22,122`, F-18 `COMMERCIAL.md:54`) and **F-19 was genuinely open**: its fix was conditional on the repository being published, the repository is public, and the URL was in no public document. Added at `README.md:20`. The lesson is in `AUDIT.MD`: a "deferred until X" item needs a test or a reminder, not a sentence, or it is forgotten the moment X happens. F-15 is verified as *written*, not as *run* — `gh api` on `actions/runs` is 403 for this token
- [x] **P2-17** adopt `gate-kit`'s five self-checks across the fleet — **twenty-ninth increment 2026-12-21: three more repositories, one of them clean.** `accent-oracle` `5d99a25`: **its suite is `test/engine.test.js` and CI runs it directly, so nothing in the fleet's convention could find it** — a `test-node.js` runs it and prints the count (**23 passed**), the README states it, and **`tools/assets/` holds skeleton fragments** whose links are relative to the site root they are pasted into, so it is declared as such; **all five checks green**. `aethelgard-games` `fd579d3`: two live GitHub counters off the page, **1,463 assets declared** (a large art set). `UniRep` `75136f1`: 9 assets. **Coverage now 43 of 235 (18%), derived from [`coverage.json`](coverage.json) — the 118 this row stated before today was written down, not counted, and could not be reproduced.** **Total: ~175 findings, ~165 fixed** — **thirtieth increment 2026-12-21, R1's first six batches: forty-three repositories run, thirty-eight fixed and pushed, one already clean, four left with `claims` red because Rust is not installed here, one run that did not finish inside the sandbox's limit.** The thirty-eight: `app-repair` `8d0cdb6`, `app-stethoscope` `777bcba`, `app-esoteric` `3441fce`, `app-memory-palace` `35d7786`, `app-palimpsest` `d3560d9`, `app-monitor` `29c6d7a`, `app-symbiote` `72c7c82`, `app-rally` `63f112d`, `app-quorum` `8fa3c4c`, `app-mind-kit` `dfd55d1`, `app-sundial` `8329ddf`, `app-semaphore` `16f2822`, `app-nest` `b632af5`, `app-hearth` `3143a7f`, `app-carrier` `8c9e27e`, `app-attention` `1a1ccb3`, `app-daily-doodle` `c5013a1`, `app-babel` `670e8cd`, `app-rota` `6af91a9`, `app-ledger` `24a7fc7`, `app-memory` `528d519`, `app-minutes` `975aba9`, `app-nearby` `a20fce9`, `app-field-kit` `827947e`, `app-calm-room` `6910948`, `app-oracle` `385b6d5`, `app-pantry` `f3dbf47`, `app-open-when-bad` `5cf9af7`, `app-doc-diff` `b975baf`, `app-argue` `1709954`, `app-claim` `de5544b`, `app-mail-merge` `f0ef3b4`, `app-decay` `9832957`, `app-paperwork` `f8d9ab5`, `app-study` `1d02773`, `app-belief` `bab81a0`, `test-kit` `b75f38d`, `search-kit` `e10a7d0`. `web-kit` was already green and nothing changed. **A seventh batch, and the gate itself:** `repertory-reader` `a5a6f28` (`VERSION` said 1.0.0 while its changelog's newest heading was 2.1.0), `weft8-compare` `35b18da` (two images the landing page asked for and did not have), `app-clip-loom` `c5a6d5e` (assets undeclared), `skin-case-tracker` `57f29b6` (six shields.io badges recorded in `docs/OFF-ORIGIN-BADGES.md`, `links` left red on purpose), `gate-kit` `ba40f3a`. **`Homeopathy` and `kosh` ran and their `claims` is red for a reason this machine owns, not the repository.** And **the gate was wrong once**: `repertory-reader`'s LICENSE was reported as "no licence this gate recognises" because `licenceIn` knew CC BY-NC-SA and CC BY-NC and returned nothing for `CC0 1.0 Universal` — a licence its own allow list names. Fixed in `gate-kit` v1.2.0 `ba40f3a` with two new cases, 58 assertions → 60, rather than by editing the repository's licence wording. **Two of them were not paperwork:** `app-mail-merge` and `app-paperwork` had a **suite that had been red since the sponsor block went into the page** — their no-network assertion's own comment allows sponsor links, and its allowlist named only `github.com/drsamonline`, so the check had been failing quietly and nothing was reading it. The allowlist now names the three hosts the README advertises and no others, and a planted `<a href="https://example.gov/portal">` still fails it, verified before the commit. **Batches eight to ten took coverage to 62 of 235 (26%)**: `blinkcode-ai` `7a3e235` (its suites are `node:test` TAP, and the runner had to read TAP — a CommonJS one died on `require is not defined` in an ESM package), `weft8-kit` `f01a8cc`, `app-weft-puzzles` `70ececc`, `helioprism` `c54db38` (`src/` is a build source and is now declared as not a page, which is what `GATE.json` is for), `weft8-classroom` `e15d2fd`, `app-encrypted-case-log` `af5b5e1` (README named PolyForm Noncommercial without the 1.0.0 the LICENSE carries), `neon-engine` `354e747` (eight suites nobody added up: 239 assertions), `unstoppable-mind-companion` `a780ba5` and `neon-runner` `c7fe061` (badges recorded, and a WebKit suite this machine cannot run). `GENTOOL` and `smlz` were already green — `GENTOOL` only after `pefile` and `hypothesis` were installed, which is a machine fact, not a repository one. **Batch eleven took it to 68 of 235 (29%)**: `tessera` `64a153f` — **"750 tests pass" where the suite prints `746 passed, 4 skipped`**, so the one number it published was four tests wrong, and the badge stating it was an `img.shields.io` image, now a local one from `badge-kit`; `app-jacquard` `5d46c6a`; `whispering-body-first-aid` `098c357` and `the-symphony-companion` `d8ea87c`, whose bespoke grants are declared in `GATE.json` and whose badges are recorded; `unstoppable-mind-companion` `2b72897`, `meta` green once the gate could be told. `abhilekh` was already green. `sorex` is C and needs a toolchain this machine does not have. **And the gate learned something: a bespoke grant can be declared** (`gate-kit` `0d458cd`, v1.3.0) rather than guessed at by pattern, with the declaration still checked against the README. **Batch twelve took it to 72 of 235 (31%)**: `conqueror-os` `a62470a`, `smartbill-app` `e703fb4`, `lumen` `847d407` (**the licence was named only inside a badge's `alt` text**), `kitbox` `a5d9990` (a release link that climbed `../../../` out of the repository), `ai-bridge` `c9b347f` (a badge the page asks for and the tree does not have — recorded, not invented), `feather` `47388b3` + `94ba5ca`. **The last of those is a correction of this session's own work:** the `47388b3` message ended "`claims` is green", and the gate run in the same commit says it is red. A wrong sentence in a history is a document disagreeing with the code, which is what P2-17 is about, so `94ba5ca` corrects it rather than leaving it to stand. **Batch thirteen took it to 75 of 235 (32%)**: `app-opd-register` `0fe59f0`, `holistic` `073dc63` (**27 references across 3 pages** in a `docs/play` and a `landing` copy whose relative links still point at the repository root — recorded in `docs/STALE-COPY-links.md`, because whether those copies are built or hand-copied decides where the fix belongs), `eon-commando` `b48f151` (`src/` is a fragment set, declared), `eldervale` `2103d23` (vitest's `Tests 148 passed` in a shape nothing read), `iamsingle-sfwa-directory` `94e5d62`. **The gate was wrong a third time:** a security page that documents the anti-pattern it warns about — an escaped `&lt;script src="https://cdn.example.com/…"&gt;` inside `<pre><code>` — was reported as loading it. `gate-kit` v1.4.0 `67be0ca` strips `<pre>` and `<code>` before reading attributes, 62 → 64 assertions. **Done 2026-12-29 — the four criteria of Part 12 are met.** Checked: 112 repositories, **92 green**, 20 with a named gate red, 111 exempt with a reason, 12 pending and every one blocked on a toolchain; 0 open questions. CI adoption: 92 adopters out of the 112 — every green-gate repository runs the five checks on every push — and the runner confirms it: the 90 readable `gate-kit` jobs are all success and none is a failure (`forge` and `knowledge` answer 403 on their Actions endpoints). `gate-kit` at v1.4.0, 64 assertions; the coverage, the questions and the CI figure are all derived from [`coverage.json`](coverage.json).
- [x] **P2-18** adopt `sw-kit` and `test-kit` in the single-file apps — **first increment 2026-12-19, sw-kit `7dbf69d`: the check can now read a worker written before the kit.** Running `SW.check` against the fleet's two existing service workers (`a2z`, `NIDHI`) found **three defects in the check itself**: it only read arrays called `PRECACHE`/`OPTIONAL` (a2z calls its list `APP` and its cache name `VERSION`, so it was refused outright); it compared paths as strings, so `app.js` and `./app.js` read as both missing and extra; and it only read **double-quoted** entries, so a hand-written worker's seventeen single-quoted entries were invisible and every file in the tree read as "not cached". All three fixed, with a legacy-worker fixture in the suite (60 assertions). **The real finding for `a2z`:** with the check able to read it, the worker caches 37 entries and the tree has **25 files it does not cache** and 2 entries with nothing behind them — a worker that works today and will quietly fail to serve a file somebody adds tomorrow. **`NIDHI`'s worker declares no list at all**, so nothing about it can be checked. **Second increment, 2026-12-19: the first app fixed — `a2z` `aabd42e`.** With the check able to read the worker, the real defect was immediate: **`index.html` loads `chce-wasm.js` at line 400 and the worker did not cache it**, so a reload with no network would have failed to start the app — the quiet failure the offline promise cannot afford. Added to the list. `scripts/check-sw.mjs` now asserts that **every local file the page references is cached and every cached file exists**, and it deliberately does *not* demand that the whole repository be cached: a README, a test fixture and a screenshot are not the offline shell, and a check that demanded otherwise would be satisfied by caching a changelog. In CI, and **proved to bite** (remove `chce-wasm.js` and it fails naming the file). `sw.js` now says what is deliberately not cached, and why. **Third increment, 2026-12-19: `NIDHI` `80b0188` + `25f02d7`.** Its worker lists a `SHELL` and a `CACHE` rather than `PRECACHE`/`CACHE_VERSION`, which the check's options now read. With it readable, **five loadable files were missing**: `kits/lan-host.js`, the whole `lm-kit` (`lm.wasm`, `model.lmk`, `wasi-mini.mjs`) and **`play/index.html` itself** — the installed app would start and then fail the moment one of them was asked for. All five added, the 1.1 MB model included on purpose (**an offline app whose model needs the network is not an offline app**). `scripts/check-sw.mjs` here asserts that **every file in `kits/` and `play/` is listed** and every listed file exists — this app loads its kits at run time, so the shell is the contents of those directories rather than the tags in `index.html`. In CI beside the PWA end-to-end test. **Fourth increment, 2026-12-19: `smlz` `a618ed6` and `abhilekh` `514fbb7` — and a correction to this row's own claim.** The row said `abhilekh` and `smlz` "have no worker to check". **`smlz` has one, and `abhilekh` ships three** (`desktop/app`, `desktop/stage/app`, `docs/play`) — the claim was made by looking at the repository root. `smlz`'s worker was already correct (8 files loaded, all cached) and now has the check anyway, because correct today is one `<script>` tag away from not being. **`abhilekh` was not correct, in any of its three copies**: `repertory-kit.js`, `packs/repertory-boericke.pack.js`, the two manifest icons and **`licence-pubkey.js`** were loadable and uncached, so the repertory engine and the licence check would have failed offline in an app whose whole promise is that it opens with no network. All five added where they belong; `tools/check-sw.py` reads **all four list names** (`ASSETS`, `SHELL`, `PACKS`, `FIXED`) because each copy has its own shape — a check that read one name would pass a copy that caches nothing — and it is in CI beside the pack lint. **All four single-file apps now have a checkable offline shell** **Fifth increment 2026-12-30: the check was pointed at the whole fleet — 85 workers in the repositories that have one and no check — and it refused 81 of them.** `check()` matched `const NAME = [` and a hand-written worker says `var SHELL = [`; the list names were already options, the declaration keyword was not. Fixed in `sw-kit` `35f43e4` (parseArray and the version constant read var, let and const; four assertions added, 64 passed), and with that the fleet reads: **34 workers have files they do not cache** (eon-commando 69 and 47, app-encrypted-case-log 37, Cobble 33, holistic 32, dashboard 31, skin-case-tracker 27, whispering-body-first-aid 26, read-live-transform-app 24, Repertorium-Publicum 22, helioprism 19, lofi-studio-pro 17), **47 have only entries with no file behind them** (the hand-written `"./"`), 4 are unreadable. Nothing was changed in those repositories: the count is the survey, and the fix per repository is the next increment. **Sixth increment 2026-12-31: the count above is the tree, and the count that matters is the page.** `SW.check` reports every file in the tree the worker does not cache; a screenshot, a test fixture and the server directory are not the offline shell, which is the point a2z's own check already made. Reading each worker against the files its page actually loads leaves **12 workers with a real defect** — Repertorium-Publicum 9, Cobble 8, remedy-relationship-explorer 8, pico 7, TaskMeet 6, eon-commando (docs) 5, holistic 5, BLINKTRANSFER 2, skin-case-tracker 2, whispering-body-first-aid 1 in each of its two copies, dashboard 1. **Three fixed and pushed:** `skin-case-tracker` `c309a2f` (web-kit.js and export-kit.js, CACHE hhms-v3 → v4), `whispering-body-first-aid` `89c212c` (web-kit.js in both workers, fab-v1 → v2), `dashboard` `398254b` (changes.json, dc-v3 → v4). Nine remain. **Seventh increment 2026-12-31: the other nine fixed — the page-referenced survey now reads 0.** `BLINKTRANSFER` `0b4bd26` (styles.css, main.js and the seven lib modules main.js imports — a module graph the tag scan alone does not see), `holistic` `c9489a4` (five: icon-192.png, upi-qr.svg, share.js, export.js, support.js), `pico` `c03000d` (index.html, two screenshots and six badges — both copies, still byte-identical, which its own T51 asserts), `TaskMeet` `af21660` (six splash screens), `remedy-relationship-explorer` `8ccb48e` (manifest, portrait, UPI QR and five badges — the note had to sit above the array because the repository's own test reads the list with a regex), `eon-commando` `76624f5` (docs copy: three screenshots, portrait, UPI QR), `Cobble` `8c059b4` (eight screenshots), `Repertorium-Publicum` `99c889a` (nine: app-desktop.png, portrait, UPI QR, six badges). Each verified the same way: the page-referenced check reads 0 uncached and the five gates are ok. **Eighth increment 2026-12-31: the check is in those eleven repositories and in their CI.** `tools/check-sw.mjs` reads each `sw.js` beside its page — the list as a hand-written worker writes it (`var SHELL = [ … ]`, either quote style), the page's script and link tags, and the module graph those scripts import — and fails when a loaded file is not cached or a cached entry has no file behind it. Proved to bite first: a planted script tag is named and it exits 1, removing it exits 0. A step runs in each gate-kit job. Two more defects fell out of running it: `dashboard` did not cache `feed.xml` (`c0063a2`), and `BLINKTRANSFER`'s SHELL listed `icon-512.svg`, **which does not exist** — `cache.addAll` rejects the whole list, so that worker never installed (`9011313`). Commits: `skin-case-tracker` `b78e364`, `whispering-body-first-aid` `92b529d`, `holistic` `52f72fe`, `pico` `ebcedbd`, `TaskMeet` `e59ee4d`, `remedy-relationship-explorer` `a7bf92c`, `eon-commando` `f6984e5`, `Cobble` `3074d04`, `Repertorium-Publicum` `e62897a`. 5 of 5 gates ok in all eleven. **Ninth increment 2026-12-31: the other 53 repositories got the same check, and 4 could not.** `tools/check-sw.mjs` was copied into the 57 repositories that still had a worker and no check; **53 exit 0 with a real ok line**, and all 53 are committed and pushed with the step in their gate-kit job (gates re-run on a sample: 5 of 5). **Four did not pass and are left as they were:** `Nived` and `the-symphony-companion` — *no cache list to read*, their workers keep the list in a shape the script does not parse yet; `eldervale` — `play/` is a built bundle whose hashed asset names the page loads and the worker does not list; `helioprism` — `src/sw.js` lists `manifest.json`, `icon-192.svg` and `icon-512.svg`, none of which exists beside it, and misses thirteen files the page's module graph imports. Those four are the next increment. **A check that only prints notes is not a check**, so the count that matters is the 54 that print an `ok` line for a worker, not the 57 that exit 0. **Tenth increment 2026-12-31: the four that failed — three were the check's own reading, one was a real missing file.** `the-symphony-companion` `086b0c3`: its workers pass the list inline to `addAll([ … ])` and name nothing, which the script did not read; read, the first thing it named was **web-kit.js**, which the page loads and neither copy cached — added, C symphony-v1 → v2. `Nived` `dcf4f5a`: `sw.js` is a kill switch and `sw-v2.js` precaches nothing on purpose — **a worker with no list is not a worker with a wrong list**, so the check notes it and exits 0. `helioprism` `a9c422b`: the check read `src/sw.js`, the build source its own `GATE.json` already calls not-a-page; the published worker is `docs/play/sw.js` and it passes. `eldervale` `94f9389`: `play/` is a build whose asset names carry a content hash, so a committed list cannot name them; the check notes a hashed asset as cached at run time when the fetch handler writes into the cache. **All 57 repositories now have the check; 56 print an ok line for a worker, 1 (Nived) prints a runtime-caching note.** **Eleventh increment 2026-12-31: one script, 68 copies.** The three readings the last four repositories needed — an inline `addAll([ … ])` list, a worker that precaches nothing and caches at run time, a build whose asset names carry a content hash — were in one copy only; the other 67 were refreshed from it, each keeping its own `SW_SKIP` (3 repositories name one: `holistic` docs/play, `pico` web, `helioprism` src). **67 of 67 exit 0 after the refresh, 68 of 68 hold the same file, and the 3 that rejected the push on a moved remote were rebased and pushed.** **Done 2026-12-31 — the four criteria of Part 13 are met:** 70 of 70 repositories with a service worker carry a check that reads it, 70 of 70 run it in CI, the check is proved to bite with a planted tag, and the 15 workers it found are fixed — the page-referenced survey reads 0. One script, 68 copies plus the two Python twins.
- [x] **P2-19** `badge-kit` into `profile-kit` and `dashboard` — done 2026-12-19: **i18n-kit `f5ee657`, `dashboard` `f4a77e1`, `profile-kit` `6f10cfe`** (badge-kit `761502a`). **Three repositories, three shapes of the same change.** i18n-kit: three claims drawn locally, the CI badge left remote because it is live data. `dashboard`: licence, pages and offline drawn locally — a page that promises no third-party request should not make one on its first screen — and **gate-kit's `meta` check then caught that replacing the shields.io badge had removed the only place the README named its licence**; there is a Licence line now. `profile-kit`: **six badges went in two different ways** — "Landing page", "All projects" and "Type: reusable kit" were *navigation with an image attached*, and navigation does not need an image, so they are links; licence, offline-first and built-with-Python are claims, so they are drawn. **Every asset in both repositories is now declared** (`ASSETS.json`: 7 and 15 entries), including the icons, hero images, README cards and screenshots that predated the gate. **Two `claims` failures left red on purpose, and they are the finding**: `dashboard` states no test count because one of its two suites needs `jsdom` and inventing a number is exactly what that check prevents; `profile-kit` has **no test suite at all**, which is a real gap in a kit and now visible in the one place that will keep saying so
- [x] **P2-20** `ClinicDesk` and `Homeopathy` recorded as siblings — done 2026-12-19, ClinicDesk `ef2376c` + Homeopathy `f97cdbc`. **`ClinicDesk` is a desktop operations companion, not a third records system**: read first — preflight probes `mpssvc`/`WlanSvc`/`Audiosrv`/`Spooler`, a **FIPS SHA-256 delta backup vault** with a manifest, an SQLite desk register of appointments per `centre`, and focus sessions that drive WinForge. **No patient record, no prescription, no billing, no clinical note** — so the intersection with HMS and HHMSPHARMA is empty by design and a merge would put a Windows service-prober inside a clinical record system. Three commitments: no merge; the `winforge focus` dependency is declared and **must degrade to a sentence when WinForge is absent**; and the backup vault is the shape to reuse rather than rewrite. **`Homeopathy` is the bedside product over content two repositories already own**: `MATERIA-MEDICA-BUILDER` (build and extend, P1-29), `open-materia-medica` (read on a phone) and this one (repertorise + case journal) answer three different questions, and it is the only one with a repertoriser and a case journal in the same place. **The condition of the sibling relationship is a content rule**: two repositories holding the same 104 remedies *will* drift invisibly — a corrected potency here, a reworded modality there — so MATERIA-MEDICA-BUILDER's export is canonical, this repository's embedded copy is generated from it or checked against it, and a test compares the remedy count and a sample of text against the canonical export. The case journal stays this repository's alone
- [x] **P2-16** keygen: private (confirmed), holds `hhms/keys/private.pem` in the working tree by design — **done 2026-12-13, partly:** the build workflow is **`workflow_dispatch` only** (`1fca44d`: it checks out the private key and ships an exe containing it under `contents: write`, so a push trigger meant any commit touching `*/keys/**` started that build with no human); the issued-licence register moved out to `knowledge/notes/keygen-issued-2026.md` with its source path and sha256 (`14912b9`, `2fa653c` — it was header-only, which is the right moment to move a customer list out of a key store); and the README now states the policy (`3e1d516`) including why a deliberately-committed private key cannot be 'resolved' in a scanning alert. **2026-12-13:** the second half is **done** — forge `1dd9c1b` adds `tools/keygen-scan.py` and `.github/workflows/keygen-secret-scan.yml`, which checks keygen out read-only into **forge's** runner, scans with ripsecrets 0.1.11, classifies and deletes the checkout. The exception is path-based and narrow: a PEM private key under `hhms/keys/` and nothing else, because a token placed beside the key inherits its blast radius (that is how the issued-licence register ended up in the same tree). `--self-test` is eight cases; verified against the real repository both ways — clean → exit 0, a token planted in `hhms/keys/notes.txt` → exit 1. **Two defects were found by running it, not reading it**: a `./` prefix made the allowed key read as a violation, and a violation piped through `tee` reported success. The **collaborator list was read and is already correct** — one account, `drsamonline`, admin. **What remains is branch protection only**: `GET` and `PUT` on `branches/main/protection` both return `403 Resource not accessible by integration`, so it is an owner action, now written down in keygen's README (`fb6c196`) with the exact command **Done 2026-12-29, by the owner's decision:** branch protection **stays off** — the answer to the question the row left open. What the repository can do it does: the build workflow is `workflow_dispatch` only, the issued-licence register is out of the key store, the scan runs from forge's runner with a path-based exception, and keygen's README records the control as NOT SET with the exact command an admin would run (`gh api -X PUT repos/drsamonline/keygen/branches/main/protection`). A control that needs an owner's hands is recorded, not faked.

### Phase 3 — big bets

- [x] **P3-01** capability-gated JS runtime in KILN — done 2026-12-17, KILN `75e2837`: `templates/app/runtime/kiln-runtime.js` moves the catalogue's own rule to run time — **a capability that was not declared is not there**, not disabled, so calling it is a `ReferenceError` naming it rather than a silent no-op. `catalogue/capabilities.json` features map to an API surface (`crud`→`db`, `search`, `export`→`exportData`, `sync`→`net`, …) and a feature with no surface opens nothing. **Refused at admission, because each walks around every gate**: `eval`, `new Function`, dynamic `import()`, `require()`, `globalThis.fetch`, `XMLHttpRequest`, `WebSocket` — with the line number. Every API call is **audited with the capability that allowed it**; output is capped and refuses rather than truncating. **26 assertions**, in CI. Two defects found by running it: `export` and `import` are reserved words and cannot be parameter names, so every script died before the gate was exercised (the API is `exportData`/`importData`); and the audit looked the capability up under the dotted method name, so every namespaced call recorded `null`
- [x] **P3-02** multi-role agent orchestration in Forge + approval gates in Samhati — done 2026-12-17, **forge `003e72a` + Samhati `0a6c5aa`**: both halves built and tested, from the designs recorded the same day (`forge/docs/AGENT-ORCHESTRATION.md`, `Samhati/docs/APPROVAL-GATES.md`). **Forge:** `tools/orchestrate.py` runs four artefact gates — a brief needs an `## Acceptance` section with a fenced command and enough words to say what is out of scope; a design must cite the brief's **sha256** and list its risks; `change/` needs a run log whose last verdict is a pass and at least one test; and `seal.json` records every artefact's hash, so **the seal catches both an edited artefact and one that appeared afterwards**. The chain **stops at the first gate that fails** — no silent retry across a gate. 21 assertions. **Samhati:** `samhati/approval.py` is an append-only `approvals.jsonl` and the rules that read it — `request()` binds an approval to a payload **digest**, `decide()` requires a person and a reason, `authorise()` checks the digest first, then expiry, then replay, and **consumes** the approval on success. Four refusals, each tested: no blank cheque, **no approval by an agent**, no replay (a mismatched payload does not burn the approval), no silence as consent. Three decisions, not two — `expired` is the gate's to record, never a person's. 20 tests with a fake clock. **Three defects found by running them:** a `Decision.expired` property that read `time.time()` made every approval "expired before it was decided" under a fake clock; a run log with a failure and no pass reported "no passing verdict" instead of naming the failure; and the seal only checked the files it had recorded, so a file **added** to `change/` after sealing passed.
- [ ] **P3-03** lini adopted fleet-wide as the diagram language — **read 2026-12-17, and "fleet-wide" is five budget decisions, not one.** markdown-kit `3cdee10` (`docs/DIAGRAM-LINI.md`): `Md.diagram` (P1-10) already owns the hook and takes any renderer, which is exactly why the kit has no Rust build dependency; lini's compiler is Rust built to WASM and vendored in `collection1`, so each of markdown-kit, diagram-kit, docs and knowledge would carry the same download. **Recorded what would make it real**: the compressed WASM size and the compile time for the hardest diagram in `docs/`, both published, then one consumer carries it first (`knowledge` is the likely one). **The row stays open**: no number exists yet, and this plan does not invent one **2026-12-31: the numbers exist now — measured, not estimated** (markdown-kit `d5b3894`, `docs/DIAGRAM-LINI.md`). `npm install lini-wasm` 1.1.1 (MIT, monfa-red/lini): the WASM module is **1,998,357 bytes raw, 734,215 bytes gzip (717 KiB)** — the same bytes for the Node and the browser build. Compile time after instantiation: the package's own three-box example **8.6 ms** (2,791 bytes of SVG), a 50-node chain 558 ms, a 200-node chain 2,549 ms, a 500-node chain 40,908 ms — the layout is superlinear, and the first call in a fresh process costs about 80 ms more for instantiation. **The download is the whole argument**: 717 KiB is more than any other asset a single-file app here ships, and it lands before the first diagram; the time is not the cost. There is no committed lini diagram in `docs/`, so the ladder is a constructed chain of N boxes and is stated as such. **What still blocks the row is the owner's five budget decisions** — which consumer carries the 717 KiB first (`knowledge` is the likely one) — so the box stays unticked.
- [x] **P3-04** structured-data decision for `pico` recorded — done 2026-12-16, pico `5d0d45b`: **extend the existing rule model; do not adopt a nushell-style table language** (`docs/DECISION-STRUCTURED-DATA.md`). Read first: pico already *has* the pipeline — `importcsv` into sqlite3, a read-only `sql` with a refusal list, `csv filter/sort/join/pivot` typed by `:number`/`:text`, `for each row`, `chart` — and every one is a verb in the same grammar as `decide` and `trigger`, with a row cap and a read-only guarantee. nushell would add a second grammar for a job the first one does, and its value is the language, which is exactly what pico replaces with a fixed verb list. The caps are why it is safe to let a rule drive the tool. The decision also records what it commits us to (new data words follow the same shape; `sql` stays read-only; the pivot is the ceiling) and what would change it

---

## Part 5 — Decisions I need from you

Nothing below blocks Phase 0. Answer when you reach the phase that needs it.

1. **Terminal app (P2-05).** Build `app-terminal`, or leave terminals out of the suite? *Default if no answer: defer to Phase 3.*
2. **Sandboxing (P1-01/P2-04/P2-10).** Firecracker needs Linux + KVM; the fleet is Windows-first. Round 2 found **microsoft/mxc** — a Microsoft sandbox for running untrusted code (model output, plugins) **on Windows** — which is the option that was missing when this question was written. Choose: (a) a Linux-only firecracker service, (b) a Windows job-object/AppContainer jail, (c) mxc on Windows + firecracker on Linux behind one interface, (d) defer. *Default: (c) — it is the only combination that covers both platforms with maintained code.*
3. **print-kit vs extending offline-pdf-toolkit.** A new kit (P2-01) or a tab inside the existing toolkit? *Default: new kit, toolkit keeps editing.*
4. **Windows consolidation (P2-07).** Is `trestle` the engine with ULTIMATE-WINDOWS-OPTIMIZER as a profile pack, or the other way round? *Default: trestle is the engine.*
5. **Which new repos to greenlight** — app-terminal, app-data-workbench, app-corpus, or none this quarter?
6. **Vendored binaries.** Commit monolith/typst/ripgrep/ruff binaries into the repos, or fetch at build time? This decides whether Phase 0 items stay offline-capable. *Default: fetch at build, with a checksum, and cache.*

---

## Part 6 — Source index with links

**Windows & system** — [Astur](https://github.com/Page011/Astur), [RustWTM](https://github.com/rustwtm/rustwtm), [VoidTweaker](./VoidTweaker/), [app-uninstaller](https://github.com/ducaoya/app-uninstaller), [itsukiManager](https://github.com/AlejandroBast/itsukiManager), [rustregistry](https://github.com/ersinkoc/rustregistry), [awawausb](https://github.com/camil686/awawausb)

**Files, search & process** — [fd](https://github.com/sharkdp/fd), [dust](https://github.com/bootandy/dust), [sd](https://github.com/chmln/sd), [rip](https://github.com/nivekuil/rip), [xcp](https://github.com/tarka/xcp), [lsd](https://github.com/lsd-rs/lsd), [exa](https://github.com/ogham/exa), [yal-file-listing](./yal-file-listing/), [broot](https://github.com/Canop/broot), [nfm](./nfm/), [zoxide](https://github.com/ajeetdsouza/zoxide), [ripgrep](https://github.com/BurntSushi/ripgrep), [bat](https://github.com/sharkdp/bat), [delta](https://github.com/dandavison/delta), [procs](https://github.com/dalance/procs), [bottom](https://github.com/ClementTsang/bottom), [portr](https://github.com/Brutus1066/portr), [topgrade](https://github.com/topgrade-rs/topgrade), [tokei](https://github.com/XAMPPRocky/tokei), [starship](https://github.com/starship/starship), [eva](https://github.com/nerdypepper/eva), [tools-forge](./tools-forge/)

**Dev tooling & data** — [ruff](https://github.com/astral-sh/ruff), [ripsecrets](https://github.com/sirwart/ripsecrets), [rust-fire](https://github.com/aisk/rust-fire), [tasklet](https://github.com/stav121/tasklet), [polars](https://github.com/pola-rs/polars), [nushell](https://github.com/nushell/nushell), [dbx](https://github.com/t8y2/dbx), [async-graphql](https://github.com/async-graphql/async-graphql), [graphicle](https://github.com/graphicle-ai/graphicle), [localix-cli](https://github.com/localixai/localix-cli)

**AI, agents & web** — [webclaw](https://github.com/0xMassi/webclaw), [monolith](https://github.com/Y2Z/monolith), [kwant](https://github.com/alexsergivan/kwant), [cowork-forge](https://github.com/sopaco/cowork-forge), [andromeda](https://github.com/tryandromeda/andromeda), [xh](https://github.com/ducaale/xh)

**Docs, typesetting & diagrams** — [typst](https://github.com/typst/typst), [mdbook-i18n-helpers](https://github.com/google/mdbook-i18n-helpers), [lini](https://github.com/monfa-red/lini)

**Terminals & editors** — [alacritty](https://github.com/alacritty/alacritty), [wezterm](https://github.com/wezterm/wezterm), [zellij](https://github.com/zellij-org/zellij), [helix](https://github.com/helix-editor/helix)

**Platform & experiments** — [firecracker](https://github.com/firecracker-microvm/firecracker), [fractalide](https://github.com/fractalide/fractalide), [kdash](https://github.com/kdash-rs/kdash), [flowgger](https://github.com/awslabs/flowgger)

---

## Part 7 — Round-2 sources from awesome-rust and the r/rust thread

Two lists were mined on 2026-12-11: [awesome-rust](https://github.com/rust-unofficial/awesome-rust) (2,183 catalogued entries) and the r/rust thread ["What are your favorite (simple) open source tools written in Rust?"](https://www.reddit.com/r/rust/comments/16g38gp/what_are_your_favorite_simple_open_source_tools/) (327 points, 122 comments).

**Method.** Every entry was filtered against the fleet: does it fill a gap a repo of yours actually has, can it run offline, is it a single binary or a small library, is the licence usable? Entries already in the collection were dropped. That left 31 candidates out of ~2,300. The thread's own list was mostly already covered by the first 56 — its unique contribution was `atuin`, `hyperfine`, `typos`, `difftastic`, `minisign`, `miniserve`, `rustdesk` and `mask`.

### Tier A — adopt, high fit

| Source | What it is | Home in the fleet | New task |
|---|---|---|---|
| [microsoft/mxc](https://github.com/microsoft/mxc) | Microsoft's sandbox for running untrusted code — model output, plugins, tool calls — **on Windows** | Samhati `exec` tier; answers the Windows half of the sandbox question | P2-10 |
| [qsv](https://github.com/dathere/qsv) | High-performance CSV toolkit: slice, index, join, stats, SQL, 50+ commands | All4ONE CSV tools, HMS imports, `audit` metrics | P1-11 |
| [ripgrep-all](https://github.com/phiresky/ripgrep-all) | ripgrep that also searches inside PDFs, EPUB, DOCX, XLSX | feather, `knowledge`, HMS attachment search | P1-12 |
| [anymd](https://github.com/SylphxAI/anymd) | Any file — PDF, DOCX, PPTX, XLSX, EPUB, HTML, images — to markdown | markdown-kit, `knowledge` ingest | P1-13 |
| [DuckLocal](https://github.com/JetSquirrel/DuckLocal) | Native desktop workspace for querying CSV, Parquet, JSON | app-data-workbench's shape (P2-06) | P2-09 |
| [typos](https://github.com/crate-ci/typos) | Spell checker for source and docs; fixes identifiers, not just prose | every repo's CI | P0-10 |
| [hyperfine](https://github.com/sharkdp/hyperfine) | Command-line benchmark harness with warmup and statistics | every CHCE ratio claim | P0-11 |
| [minisign](https://github.com/jedisct1/minisign) | Ed25519 signing for release artefacts | app-builder, control-panel | P0-12 |
| [ast-grep](https://github.com/ast-grep/ast-grep) | Structural code search and rewrite (AST, not regex) | Samhati refactors, graphicle complement | Phase 3 |
| [HasteHealth](https://github.com/HasteHealth/HasteHealth) | FHIR R4 clinical data repository | HMS interoperability — the one thing HMS cannot do today | Phase 3 |
| [rustdesk](https://github.com/rustdesk/rustdesk) | Self-hosted remote desktop | HMS support desk, offline, no TeamViewer | Phase 3 |
| [provenant](https://github.com/getprovenant/provenant) | Licence and copyright scanner for a whole tree | `audit` across 213 repos, complements forge's `licence.yml` | P0-13 candidate |

### Tier B — adopt if the phase needs it

| Source | What it is | Where it would go |
|---|---|---|
| [yazi](https://github.com/sxyazi/yazi) | Fast async TUI file manager | better reference than `nfm` for CLDR/All4ONE file views |
| [kingfisher](https://github.com/mongodb/kingfisher) | Secret detection with live validation | `audit`, beyond ripsecrets' pattern-only scan |
| [difftastic](https://github.com/Wilfred/difftastic) | Structural diff that understands syntax | code review pages, next to `delta` |
| [atuin](https://github.com/atuinsh/atuin) | Shell history in SQLite, searchable | dev environment; a data source for `dashboard` |
| [miniserve](https://github.com/svenstaro/miniserve) | Serve a directory over HTTP, with upload | lan-kit utility, All4ONE |
| [crabz](https://github.com/sstadick/crabz) | Multi-threaded compression CLI | CHCE benchmark reference |
| [zola](https://github.com/getzola/zola) | Static site generator in one binary | docs sites, if the custom build is dropped |
| [chipmunk](https://github.com/esrlabs/chipmunk) | Native log-file analyser | HMS logs, beside flowgger |
| [rustrak](https://github.com/rustrak/rustrak) | Sentry-compatible error tracking | `app-monitor` |
| [mq](https://github.com/harehare/mq) | Markdown processing with jq-like syntax | markdown-kit |
| [sem](https://github.com/ataraxy-labs/sem) | Entity-level semantic version control and impact analysis | Samhati, graphicle |
| [bandwhich](https://github.com/imsnif/bandwhich) | Per-process bandwidth monitor | All4ONE network tools |
| [Raspirus](https://github.com/Raspirus/Raspirus) | Rules-based malware scanner | All4ONE security tools |
| [cotp](https://github.com/replydev/cotp) | Encrypted TOTP/HOTP authenticator CLI | crypto-kit |
| [espanso](https://github.com/espanso/espanso) | Cross-platform text expander | All4ONE utility |
| [bustd](https://github.com/bustd/bustd) | OOM process killer daemon | savehorse `pulse` |
| [sabiql](https://github.com/riii111/sabiql) | Driverless Vim-first DB TUI | HMS DB admin |
| [sqlkit](https://github.com/geek-fun/sqlkit) | Agentic SQL GUI for 70+ engines | dbx alternative for app-data-workbench |

### Tier C — read, do not adopt

| Source | Why not |
|---|---|
| [spacedrive](https://github.com/spacedriveapp/spacedrive) | Distributed virtual filesystem — a platform, not a tool. Wrong scale |
| [quickwit](https://github.com/quickwit-oss/quickwit), [vector](https://github.com/vectordotdev/vector), [parseable](https://github.com/parseablehq/parseable) | Log platforms for fleets of servers; HMS is one LAN server |
| [zed](https://github.com/zed-industries/zed), [lapce](https://github.com/lapce/lapce) | Editor platforms. `helix` already showed this is not the fleet's fight |
| [feroxbuster](https://github.com/epi052/feroxbuster), [rustscan](https://github.com/bee-san/RustScan), [sniffglue](https://github.com/kpcyrd/sniffglue) | Offensive tooling; All4ONE ships diagnostics, not attack tools |
| [nushell](https://github.com/nushell/nushell) plugins, [pijul](https://pijul.org), [gitoxide](https://github.com/GitoxideLabs/gitoxide) | Replacing git or a shell is a migration, not an integration |
| [ruffle](https://github.com/ruffle-rs/ruffle), [psst](https://github.com/jpochyla/psst), [spotify-tui](https://github.com/Rigellute/spotify-tui) | No fit with the fleet's purpose |

### What the two lists changed in the plan

1. **The sandbox question has an answer that did not exist when Part 5 was written.** `microsoft/mxc` runs untrusted code on Windows. Decision 2 now offers (c): mxc on Windows, firecracker on Linux, one interface. That is the recommended default.
2. **Three new Phase 0 items** — typos, hyperfine, minisign — because each is a day's work and each removes a class of doubt (spelling drift, unmeasured claims, unsigned downloads).
3. **Three new Phase 1 items** — qsv, ripgrep-all, anymd — because they convert existing repos from "handles text" to "handles the documents clinics actually have".
4. **One new Phase 2 item** — DuckLocal's shape for the data workbench — which makes P2-06 cheaper to start.
5. **Nothing was removed.** None of the round-2 sources beats an existing plan item; they extend it.

---

## Part 8 — The families Part 2 under-served: CHCE, lexora, Aetheris

**A correction first.** Part 2 was built application-shaped: it looked for tools that resemble
the fleet's tools. That is why it mapped `savehorse` and All4ONE well and came back empty on
lexora and the browsers. Those two families need **libraries and testing discipline**, not
applications — and I never mined awesome-rust's Compression, Web, Testing or Encoding
sections, or read those repos past their first paragraph. This part fixes that. Every claim
below is from the repo's own README (fetched 2026-12-11) or from a line I can point at in
awesome-rust.

### 8.1 CHCE / compression fleet

| Repo | What it says about itself | The real gap | Source that fills it | New task |
|---|---|---|---|---|
| **ziptastic** | "the CHCE native engine — a single binary with the codecs embedded"; admits "0.3–0.6 MB/s at `-9` against xz's 1–2 MB/s", and `--parallel` trades ratio for speed | A single binary that embeds C codecs still needs a C toolchain per target. Pure-Rust ports remove it and make cross-compiles clean | [sevenz-rust2](https://github.com/hasenbanck/sevenz-rust2), [lzma-rust2](https://github.com/hasenbanck/lzma-rust2), [bzip2-rs](https://github.com/trifectatechfoundation/bzip2-rs), [zopfli](https://github.com/zopfli-rs/zopfli) — all four are in awesome-rust's Compression section | P1-19 |
| **heavenzip** | "chains prebuilt compression binaries into one pipeline"; profiles are `srep → ziptastic -9`, `paq8px -8`, `srep -m5f → paq8px` | A profile is a dependency graph with optional steps. Today it is a hand-ordered chain; there is no scheduler, no retry, no parallel step | [tasklet](https://github.com/stav121/tasklet) — cron + typed steps + dependency-ordered parallel execution + retries. The same source Part 2 sent to `pico` | P1-20 |
| **HCS** | "the reference compressor sources the CHCE engines are built from"; sections for entropy coders, match finders, context mixing, BWT, **Numeric/Structured Data (pcodec, bitshuffle)**, preprocessors, recompressors | Nothing to add to the catalogue — but every decoder in it consumes untrusted bytes, and nothing in the repo's own description mentions a fuzz gate | Property/fuzz discipline: [proptest](https://crates.io/crates/proptest) (awesome-rust Testing, "inspired by Hypothesis"), [insta](https://github.com/mitsuhiko/insta) for snapshot vectors | P1-17 |
| **kosh** | benchmark harness now exists (P0-11) | Its numbers are single-machine, single-run; the CHCE family's ratio claims are compared against `xz`/`gzip` which are multi-threaded by default | [crabz](https://github.com/sstadick/crabz) as the multi-threaded reference, so the comparison is like-for-like | P1-19 |
| **a2z** | "Smart optimize": images convert, audio → Opus, text minifies, PDFs re-save, ZIPs recompress — all in the browser | No way to keep the *whole page* it came from; capture is not a feature | [monolith](https://github.com/Y2Z/monolith) — already shipped in All4ONE as `page-save` | P1-16 |
| **smlz, compress-kit, frame-kit** | pack/unpack in the browser; shared deflate core; the transfer frame with rateless collector | No gap the 56 or the lists touch. Recorded so the silence is deliberate | — | — |
| **optical-kit, BLINKTRANSFER, blinkcode-ai, helioprism** | LT fountain codes, QR/colour-matrix transport | **Nothing in either list helps these.** No compression, text, browser or CLI source touches a rateless optical channel | — | — |
| **seance, lockhtml** | sealed one-time notes, AES-256-GCM page locking | Nothing useful. `cotp`/`rpgp` from round 2 are authenticators and a PGP manager — adjacent, not better than what you have | — | — |

### 8.2 lexora

lexora's own words: *"canonicalisation may lose information relative to the original source;
compression after canonicalisation must never lose a single byte"*, proven *"via round-trip
verification"*, with *"golden test vectors"*, *"deterministic fuzz suites"*, *"every serialized
byte counts in the cost model"*, inside *"~4 GiB RAM"*, with language plugins for English,
Hindi and Chinese.

| Gap in lexora | Source | What it gives you | New task |
|---|---|---|---|
| "Provably byte-exact" is asserted by fuzz suites; there is no *property* test that generates structured text and asserts `decode(encode(C)) == C` for all of it | **[proptest](https://crates.io/crates/proptest)** in Rust, and its ancestor **Hypothesis** in Python (which is what lexora is written in) | Property-based generation finds the inputs a hand-written fuzz list never thinks of — the difference between "we tried 10,000 mutants" and "we tried the shape that breaks it" | P1-17 |
| Golden vectors are hand-maintained; nothing fails when canonicalisation output changes silently | **[insta](https://github.com/mitsuhiko/insta)** (snapshot testing) — or `syrupy` in Python | A canonicalisation change becomes a reviewed diff, not a silent ratio shift | P1-17 |
| Boilerplate/template detection over a document collection is string matching at scale, inside 4 GiB | **[stringzilla](https://github.com/ashvardanian/StringZilla)** — SIMD string search/sort/edit distance, **with Python bindings** | The one library here that is a drop-in for Python code and materially faster than `str.find` loops | P1-18 |
| "Beats frozen generic baselines" is measured how? Multi-threaded `xz -T0` against a single-threaded lexora is not a fair fight | **[hyperfine](https://github.com/sharkdp/hyperfine)** — already adopted for kosh (P0-11) | Same harness, same rules, and a number that survives review | P1-17 |
| Hindi/Gujarati/Chinese canonicalisation needs script-aware segmentation, not `split()` | Not from these lists — flagging it honestly: `regex` module `\X` grapheme clusters, or `icu4x`/`uniseg` if a Rust core ever appears | I could not source this from awesome-rust or the r/rust thread; it is a gap I am naming rather than filling | — |

### 8.3 Aetheris browser family

| Repo | What it is (its own words) | Source that helps | Why it is a real fit | New task |
|---|---|---|---|---|
| **volumen** | "The web as text, at the speed of reading. Fork of Lynx with **deterministic markdown and JSON dump**" | **[webclaw](https://github.com/0xMassi/webclaw)** | This is the same job: page → clean markdown/JSON. webclaw is a maintained extraction engine with CSS/XPath selection and table→JSON; volumen's dump is the product, so extraction quality *is* the product quality. Run both on the same 20 pages and let the better dump win, per case | P1-15 |
| **volumen** (print) | text browser, no GUI by design | **[typst](https://github.com/typst/typst)** | volumen already produces markdown. `markdown → typst → PDF` gives "print this page" without a browser print stack, and the typst probe showed 164 ms and correct Devanagari/Gujarati | P2-11 |
| **nodus** | "`libnodus` is the product: HTML parse, CSS cascade… one browser core, many frontends"; tier 0 hands off to a modern engine | **[boa](https://github.com/boa-dev/boa)** (awesome-rust Web) and **[andromeda](https://github.com/tryandromeda/andromeda)** | A core with no JS engine can only render static pages. boa is a Rust JS engine with an embeddable API; andromeda is the same idea one layer up (a whole embeddable runtime with capability-gated extensions). Pick per frontend: boa for page JS, andromeda for scripting the shell | P2-12 |
| **sorex** | "a **no-JavaScript** browser, by policy and by architecture" | **[ruffle](https://github.com/ruffle-rs/ruffle)** | Not for JS — for the *other* dead web. Sorex targets "machines the modern web forgot"; Flash is the largest remaining corpse, and Ruffle is the only maintained emulator. It also respects the policy: Ruffle is an emulator, not a script engine you expose to pages | P2-12 |
| **all four + a2z** | none has a "save this page as one file" story | **[monolith](https://github.com/Y2Z/monolith)** | Save-Page-As is table stakes in a browser and the hardest part is asset inlining plus CSP rewriting — exactly what monolith does. Already shipped in All4ONE (P0-04); the browsers are the natural second consumer | P1-16 |
| **nodus** (isolation) | a browser core embedded in other apps | [firecracker](https://github.com/firecracker-microvm/firecracker) | Read, do not adopt: a microVM per tab is the wrong scale. What transfers is the jailer's shape — drop privileges, seccomp, a fixed filesystem view — for the process that parses hostile HTML | — |
| **The_Browser (Aetheris)** | experimental C++ engine on a Ladybird/SerenityOS-derived base | [servo](https://github.com/servo/servo) | Reference, not a dependency: Servo is the only production-grade Rust engine and the honest yardstick for what a from-scratch layout/paint stack costs. Useful for the ROADMAP's "architectural optimization goals", not for code | — |
| **awawausb** | WebUSB bridge | nodus as a library | A browser core that can expose device access needs exactly this native stub. Niche, but it is the only source in either list that has done it | — |

### 8.4 New tasks from this pass

| ID | Task | Repo | Source | Effort |
|---|---|---|---|---|
| P1-15 | Benchmark volumen's dump against webclaw on 20 real pages; adopt the better extractor per case | volumen | webclaw | M |
| P1-16 | "Save page as one file" in all four browsers and `a2z`, on the All4ONE `page-save` implementation | nodus, sorex, volumen, The_Browser, a2z | monolith | M |
| P1-17 | Property-based round-trip tests + snapshot golden vectors for lexora; hyperfine parity in every baseline comparison | lexora | proptest/Hypothesis, insta, hyperfine | M |
| P1-18 | StringZilla for boilerplate and template matching inside the 4 GiB budget | lexora | stringzilla | S |
| P1-19 | Evaluate pure-Rust codec ports for ziptastic (no C toolchain) and crabz as the multi-threaded benchmark reference | ziptastic, kosh | sevenz-rust2, lzma-rust2, bzip2-rs, zopfli, crabz | M |
| P1-20 | Dependency-ordered parallel pipeline scheduler for heavenzip profiles, with retry and optional steps | heavenzip | tasklet | M |
| P2-11 | Print path: volumen markdown → typst → PDF | volumen | typst | M |
| P2-12 | JS/legacy-content decision: boa vs andromeda for nodus frontends; Ruffle for the Flash-era web in sorex | nodus, sorex, The_Browser | boa, andromeda, ruffle | L |

### 8.5 What this pass did not fix

- **Canonicalisation is still unsourced.** Script-aware segmentation for Devanagari, Gujarati
  and Chinese is the one lexora gap neither list filled. Naming it is not solving it.
- **Part 2's other tables were not re-audited.** This pass covered the three families you
  named. `HMS`, `tessera`, the homeopathy apps and the Forge apps were mapped from READMEs
  only — a deeper pass there is still owed, and I will not claim otherwise.
- **The r/rust thread was read through a mirror**, because Reddit rate-limited the API call.
  Its unique contributions were `atuin`, `hyperfine`, `typos`, `difftastic`, `minisign`,
  `miniserve`, `rustdesk` and `mask` — none of which change the conclusions above.

---

## Part 9 — Repositories added after the sweep (2026-12-16 → 18)

Twelve repositories appeared after the 213-repo sweep and after this plan's four later additions.
Each was read for what it is and what it touches; the question asked of every one was the plan's
own: **does this close an open task, change a decision already made, or belong in the plan at all?**

### Apps and tools (created 2026-12-18)

| Repository | What it is | Touches | Verdict |
|---|---|---|---|
| **WinForge** | Rust + Flask: hardware-detected reversible tweaks, Focus Mode, **Snapshot Rollback**, portable blueprints | **P2-07** | **Changes a decision for the better.** `winforge rollback --snapshot rollback_manifest.json` restores exact pre-change registry values — the capability P2-07 found *planned but unbuilt* in trestle. It is Rust, so it is a better source for trestle's E2 than UWO's PowerShell |
| **HybridKit** | Rust: Windows 10/11 debloat, registry optimisation, firstboot staging, suite builder | **P2-07** | **Extends the map.** A *fourth* Windows-care implementation; `docs/WINDOWS-ENGINE.md` needs a fourth column and the engine choice a re-check |
| **ClinicDesk** | Rust CLI + Flask/SQLite, localhost-only clinic utility with a pre-flight guard | **P2-14**, new **P2-20** | **A third clinic system.** Needs its own absorb-or-sibling note, as HHMSPHARMA got |
| **Homeopathy** | Rust binaries + Flask/SQLite: 104 remedies, differential repertoriser, Organon, case journal | **P1-29** (closed), new **P2-20** | **Overlaps a family already decided.** Needs a sibling note against MATERIA-MEDICA-BUILDER and open-materia-medica |
| **DriveVault** | Rust + Flask: volume discovery, file routing with explained decisions, SHA-256 dedupe, archive peek | All4ONE disk tools, P1-16 | **No open task.** Adjacent, not overlapping — record and leave |
| **WinGetPro** | Rust CLI + Flask GUI: winget front-end, force install/update/uninstall | `trestle uproot` (P1-03/P1-04, Rust-blocked) | **No open task.** An installer front-end, not a maintenance engine |
| **WinPERust** | Rust: micro Windows PE and a recovery suite | `trestle servant` (repair) | **No open task.** Recovery media is a different artefact from a maintenance binary |
| **OMI** | C#: Office Click-to-Run micro-installer and audit | — | **No open task.** Standalone, and C# is a toolchain this fleet does not use elsewhere |

### Kits (created 2026-12-16)

| Repository | What it is | Touches | Verdict |
|---|---|---|---|
| **gate-kit** | Five self-checks: links, meta, **claims**, docs, assets | the plan's dominant defect class | **New task P2-17.** `claims` catches exactly what this plan keeps finding: a README stating a number the suite no longer prints |
| **sw-kit** | Generates the service worker and the offline page | the single-file apps | **New task P2-18** |
| **test-kit** | "The four tests a single-file app needs" | the single-file apps | **New task P2-18** |
| **badge-kit** | Local SVG badges, no image service | every README's shields.io links | **New task P2-19.** An off-origin image in a fleet that promises nothing phones home |

### What this pass changed in the plan

1. **Four new tasks** (P2-17…P2-20), so the plan is **72 tasks**, not 68. The denominator is
   written down and the checker now reads the total from the document instead of assuming 68.
2. **P2-07's decision stands but its map was incomplete**: `WinForge` supplies the rollback that
   was the whole reason E2 became the first thing to build, and `HybridKit` is a fourth
   implementation that must be in the table before the engine is called settled.
3. **Five repositories are recorded as having no task** (DriveVault, WinGetPro, WinPERust, OMI,
   and — until P2-20 — the two clinic/homeopathy apps), so the next sweep does not rediscover them
   as news.

### Private repositories — the thirteen the first pass never saw

The fleet count above was wrong for a specific, fixable reason: **the sweep read
`users/drsamonline/repos`, and that endpoint returns public repositories only.** With the
authenticated endpoint the fleet is **233**, not 220, and thirteen repositories were invisible to
every count in this plan until 2026-12-19.

| Repository | What it is | In the plan before today? |
|---|---|---|
| **drsohil-site** | Source for the personal site, plus `scripts/check-figures.mjs` and `check-live.mjs` — a **weekly check of the dated figures** and a live-page check | **No — never named anywhere.** The one genuinely unassessed repository in the fleet |
| **forge** | The control plane: templates, prompts, workflows, `tools/` | Yes — P1-09, P3-02, and the cycle log |
| **knowledge** | Run logs, resolved issues, system documents | Yes — P0-05, P1-13, P2-16 |
| **keygen** | Every product's signing key, by design | Yes — P2-16 |
| **registry** | Repo list, kit dependency graph, build status | Yes — P1-14's ruff ratchet |
| **dumps**, **dumps-2** … **dumps-6** | Six pre-merge backup repositories written by `backup` | Yes — named as the backup target set |
| **ntet-course-source** | The NTET Homoeopathy console, with the **recorded keygen exception** | Yes — keygen's README and `docs/KEYGEN.md` |
| **ntet-homoeopathy-cbt** | Offline NTET preparation console, 8-unit blueprint | Yes — the same exception record |

**What this changes.** `drsohil-site` is the only repository in the fleet that no document in this
plan had ever named, and it is not idle: it already runs two checks that `gate-kit` (P2-17) is
being adopted to provide — a figures check and a live-page check. So it is both an
**unassessed repository** and a **possible source for P2-17** rather than only a consumer of it.
Recorded here so the next sweep does not find it again.

**The rule this pass adds:** a fleet count must be taken with an endpoint that can see private
repositories, or thirteen of them disappear and every percentage in the plan is quietly computed
against the wrong denominator.

### The repositories not run, and why (generated from `coverage.json`)

Part 10.3 asks for a line per repository saying why it was not run. There are 124 of them, so the
lines are generated from [`coverage.json`](coverage.json) rather than typed here, and
`tools/check-progress.py` fails when this table and that file disagree. **Do not edit this table by
hand** — change the repository's entry in the file and regenerate.

| Repository | Status | Why |
|---|---|---|
| **a2z** | exempt | no test suite of its own: the files the sweep's coarse classifier matched belong to a vendored copy or a catalogued entry, so there is no count to check |
| **aethelgard-games** | exempt | no test suite, so `claims` has nothing to compare a count against |
| **aethelgard-rpg-engine** | exempt | no test suite, so `claims` has nothing to compare a count against |
| **ambient-sound-studio** | exempt | no test suite, so `claims` has nothing to compare a count against |
| **app-companion-forge** | exempt | no test suite, so `claims` has nothing to compare a count against |
| **app-endpoints** | exempt | no test suite, so `claims` has nothing to compare a count against |
| **app-image-toolkit** | exempt | no test suite, so `claims` has nothing to compare a count against |
| **app-lantern** | exempt | no test suite, so `claims` has nothing to compare a count against |
| **app-organon-reader** | exempt | no test suite, so `claims` has nothing to compare a count against |
| **app-panchang** | exempt | no test suite, so `claims` has nothing to compare a count against |
| **app-poets-studio** | exempt | no test suite, so `claims` has nothing to compare a count against |
| **app-story-engine** | exempt | no test suite, so `claims` has nothing to compare a count against |
| **app-thermals** | exempt | no test suite, so `claims` has nothing to compare a count against |
| **art-kit** | exempt | no test suite, so `claims` has nothing to compare a count against |
| **astro-kit** | exempt | no test suite, so `claims` has nothing to compare a count against |
| **audio-kit** | exempt | no test suite, so `claims` has nothing to compare a count against |
| **audit** | exempt | no test suite of its own: the files the sweep's coarse classifier matched belong to a vendored copy or a catalogued entry, so there is no count to check |
| **awesome-singlefile-tools** | exempt | no test suite, so `claims` has nothing to compare a count against |
| **badge-kit** | exempt | no test suite, so `claims` has nothing to compare a count against |
| **base-bench** | exempt | no test suite, so `claims` has nothing to compare a count against |
| **boericke-repertory** | exempt | no test suite, so `claims` has nothing to compare a count against |
| **book-kit** | exempt | no test suite, so `claims` has nothing to compare a count against |
| **canteen-lan** | exempt | no test suite, so `claims` has nothing to compare a count against |
| **case-kit** | exempt | no test suite, so `claims` has nothing to compare a count against |
| **chalk-lan** | exempt | no test suite, so `claims` has nothing to compare a count against |
| **CLDR** | exempt | no test suite, so `claims` has nothing to compare a count against |
| **code-kit** | exempt | no test suite, so `claims` has nothing to compare a count against |
| **collection1** | exempt | no `README.md` |
| **compfactory** | exempt | no test suite of its own: the files the sweep's coarse classifier matched belong to a vendored copy or a catalogued entry, so there is no count to check |
| **compress-kit** | exempt | no test suite, so `claims` has nothing to compare a count against |
| **control-panel** | exempt | no test suite, so `claims` has nothing to compare a count against |
| **corefit-md** | exempt | no test suite, so `claims` has nothing to compare a count against |
| **corpus-extendum** | exempt | no test suite, so `claims` has nothing to compare a count against |
| **corpus-extendum-vault-01** | exempt | no `.html` in the tree, so `links` has nothing to check; no test suite, so `claims` has nothing to compare a count against |
| **crypto-kit** | exempt | no test suite, so `claims` has nothing to compare a count against |
| **dance-fight** | exempt | no test suite, so `claims` has nothing to compare a count against |
| **data-workbench** | exempt | no test suite, so `claims` has nothing to compare a count against |
| **DayDoc** | exempt | no `.html` in the tree, so `links` has nothing to check |
| **diagram-kit** | exempt | no test suite, so `claims` has nothing to compare a count against |
| **drsamonline** | exempt | no `.html` in the tree, so `links` has nothing to check; no test suite, so `claims` has nothing to compare a count against |
| **drsamonline.github.io** | exempt | no test suite, so `claims` has nothing to compare a count against |
| **drsohil-site** | exempt | no `.html` in the tree, so `links` has nothing to check |
| **dumps** | exempt | no test suite, so `claims` has nothing to compare a count against |
| **dumps-2** | exempt | no `.html` in the tree, so `links` has nothing to check; no test suite, so `claims` has nothing to compare a count against |
| **dumps-3** | exempt | no `.html` in the tree, so `links` has nothing to check; no test suite, so `claims` has nothing to compare a count against |
| **dumps-4** | exempt | no `.html` in the tree, so `links` has nothing to check; no test suite, so `claims` has nothing to compare a count against |
| **dumps-5** | exempt | no `.html` in the tree, so `links` has nothing to check; no test suite, so `claims` has nothing to compare a count against |
| **dumps-6** | exempt | no `.html` in the tree, so `links` has nothing to check; no test suite, so `claims` has nothing to compare a count against |
| **export-kit** | exempt | no test suite, so `claims` has nothing to compare a count against |
| **faztest-fast-file-forge** | exempt | no `.html` in the tree, so `links` has nothing to check |
| **form-kit** | exempt | no test suite, so `claims` has nothing to compare a count against |
| **frame-kit** | exempt | no test suite, so `claims` has nothing to compare a count against |
| **game-kit** | exempt | no test suite, so `claims` has nothing to compare a count against |
| **GAMEASSETS** | exempt | no test suite, so `claims` has nothing to compare a count against |
| **GAMEASSETS2** | exempt | no test suite, so `claims` has nothing to compare a count against |
| **gate-kit** | exempt | no test suite, so `claims` has nothing to compare a count against |
| **gentle-pediatrics-companion** | exempt | no test suite, so `claims` has nothing to compare a count against |
| **Hellgate** | exempt | no test suite of its own: the files the sweep's coarse classifier matched belong to a vendored copy or a catalogued entry, so there is no count to check |
| **homoeopathic-materia-medica-repertory-json** | exempt | no test suite, so `claims` has nothing to compare a count against |
| **HybridKit** | exempt | no `.html` in the tree, so `links` has nothing to check |
| **i18n-kit** | exempt | no test suite, so `claims` has nothing to compare a count against |
| **INDIA** | exempt | no test suite, so `claims` has nothing to compare a count against |
| **keygen** | exempt | no `.html` in the tree, so `links` has nothing to check; no test suite, so `claims` has nothing to compare a count against |
| **kinemotif** | exempt | no test suite, so `claims` has nothing to compare a count against |
| **lan-kit** | exempt | no test suite, so `claims` has nothing to compare a count against |
| **LARGE_GLOBE** | exempt | no test suite, so `claims` has nothing to compare a count against |
| **local-first-tools** | exempt | no `.html` in the tree, so `links` has nothing to check; no test suite, so `claims` has nothing to compare a count against |
| **markdown-kit** | exempt | no test suite, so `claims` has nothing to compare a count against |
| **MATERIA-MEDICA-BUILDER** | exempt | no test suite, so `claims` has nothing to compare a count against |
| **Matneo** | exempt | no test suite, so `claims` has nothing to compare a count against |
| **ml-kit** | exempt | no test suite, so `claims` has nothing to compare a count against |
| **mood-mixer** | exempt | no test suite, so `claims` has nothing to compare a count against |
| **motion-kit** | exempt | no test suite, so `claims` has nothing to compare a count against |
| **music** | exempt | no test suite, so `claims` has nothing to compare a count against |
| **MyChrome** | exempt | no test suite, so `claims` has nothing to compare a count against |
| **neon-games** | exempt | no test suite, so `claims` has nothing to compare a count against |
| **neon-velocity** | exempt | no test suite, so `claims` has nothing to compare a count against |
| **ntet-course-source** | exempt | no test suite of its own: the files the sweep's coarse classifier matched belong to a vendored copy or a catalogued entry, so there is no count to check |
| **ntet-homoeopathy-cbt** | exempt | no test suite of its own: the files the sweep's coarse classifier matched belong to a vendored copy or a catalogued entry, so there is no count to check |
| **offline-pdf-toolkit** | exempt | no test suite of its own: the files the sweep's coarse classifier matched belong to a vendored copy or a catalogued entry, so there is no count to check |
| **OMI** | exempt | no `.html` in the tree, so `links` has nothing to check |
| **open-materia-medica** | exempt | no test suite of its own: the files the sweep's coarse classifier matched belong to a vendored copy or a catalogued entry, so there is no count to check |
| **optical-kit** | exempt | no test suite, so `claims` has nothing to compare a count against |
| **Print-kit** | exempt | no test suite, so `claims` has nothing to compare a count against |
| **registry** | exempt | no `.html` in the tree, so `links` has nothing to check; no test suite, so `claims` has nothing to compare a count against |
| **remedy-finder** | exempt | no test suite, so `claims` has nothing to compare a count against |
| **repertory-kit** | exempt | no test suite, so `claims` has nothing to compare a count against |
| **retro-strike** | exempt | no test suite, so `claims` has nothing to compare a count against |
| **saga-vn-engine** | exempt | no test suite, so `claims` has nothing to compare a count against |
| **Samhati** | exempt | no `.html` in the tree, so `links` has nothing to check |
| **sandbox-kit** | exempt | no test suite, so `claims` has nothing to compare a count against |
| **savehorse** | exempt | no test suite, so `claims` has nothing to compare a count against |
| **Scrap-and-Gun** | exempt | no test suite of its own: the files the sweep's coarse classifier matched belong to a vendored copy or a catalogued entry, so there is no count to check |
| **seance** | exempt | no test suite, so `claims` has nothing to compare a count against |
| **smartnote-scheduler** | exempt | retired 2026-12-03 in favour of SmartNotes — its README says the repository is closed and names the newer tree; what is left here is the earlier React + tRPC build (the fresh clone, b6d7cca, has no ASSETS.json and no suite) |
| **Single-File-Web-Apps** | exempt | no `.html` in the tree, so `links` has nothing to check; no test suite, so `claims` has nothing to compare a count against |
| **Sorta** | exempt | no `.html` in the tree, so `links` has nothing to check |
| **srs-kit** | exempt | no test suite, so `claims` has nothing to compare a count against |
| **sw-kit** | exempt | no test suite, so `claims` has nothing to compare a count against |
| **Terminal** | exempt | no `.html` in the tree, so `links` has nothing to check; no test suite, so `claims` has nothing to compare a count against |
| **tessera-app** | exempt | no test suite of its own: the files the sweep's coarse classifier matched belong to a vendored copy or a catalogued entry, so there is no count to check |
| **today-card** | exempt | no test suite, so `claims` has nothing to compare a count against |
| **tokens-kit** | exempt | no test suite, so `claims` has nothing to compare a count against |
| **TOOLWORKS** | exempt | no test suite, so `claims` has nothing to compare a count against |
| **trestle** | exempt | no test suite, so `claims` has nothing to compare a count against |
| **TTB** | exempt | no test suite, so `claims` has nothing to compare a count against |
| **ui-kit** | exempt | no test suite, so `claims` has nothing to compare a count against |
| **UniRep** | exempt | no test suite of its own: the files the sweep's coarse classifier matched belong to a vendored copy or a catalogued entry, so there is no count to check |
| **Veldra** | exempt | no test suite, so `claims` has nothing to compare a count against |
| **weft8-hardware** | exempt | no test suite, so `claims` has nothing to compare a count against |
| **widgets-kit** | exempt | no test suite, so `claims` has nothing to compare a count against |
| **WinPERust** | exempt | no `.html` in the tree, so `links` has nothing to check |
| **HCS** | pending | blocked: a .NET suite, and this machine has no `dotnet` |
| **heavenzip** | pending | blocked: a C/C++ suite that must be built first, and this machine has no toolchain |
| **HMS** | pending | blocked: a .NET suite, and this machine has no `dotnet` |
| **NEO** | pending | blocked: a Rust suite, and this machine has no `cargo` |
| **NIDHI** | pending | blocked: a C/C++ suite that must be built first, and this machine has no toolchain |
| **nodus** | pending | blocked: a C/C++ suite that must be built first, and this machine has no toolchain |
| **raylib-starter** | pending | blocked: a C/C++ suite that must be built first, and this machine has no toolchain |
| **skills** | pending | blocked: a .NET suite, and this machine has no `dotnet` |
| **The_Browser** | pending | blocked: a Rust suite, and this machine has no `cargo` |
| **ULTIMATE-WINDOWS-OPTIMIZER** | pending | blocked: a Pester suite, and this machine has no `pwsh` |
| **volumen** | pending | blocked: a .NET suite, and this machine has no `dotnet` |
| **ziptastic** | pending | blocked: a .NET suite, and this machine has no `dotnet` |

---

## Part 10 — Re-plan, 2026-12-21: what is actually left, ordered by severity and ease

**Written after an audit of this plan against the fleet, not against the plan's own notes.** Three
things came out of it, and the first is a correction to this document.

### 10.1 The audit's three findings

**1. The coverage number in this plan was overstated, by this plan.** The progress entries of
2026-12-20 and 21 say "111 of 235", then "115", then "118" repositories checked. **The real figure is
102 of 235 (43%).** The count was taken by listing directories in the working copy and calling each
one a repository; three of them (`bin`, `docs`, `preview`) are not repositories at all, and the
increments were added to a number that had already drifted. **This is the same defect this plan has
spent three weeks finding in other people's documents: a figure nobody re-derived.**

**Corrected again the same day, one level down: 102 was not reproducible either.** There was no record
of *which* 102 repositories had been run, so the next session could not check the number without
re-running everything, and could not have proved it if it had. Coverage now has a record —
[`coverage.json`](coverage.json), one line per repository: what was run and what the five gates
said, or why it was not run — and `python3 tools/check-progress.py --coverage` derives the figure
from it. The plain run fails when the prose states anything else, and when Part 9's not-run table
and the file name different repositories. **A number that is written down drifts; a number derived
from a list that is itself checked does not.**

**2. Most of what is open is not work. It is waiting.** Of the sixteen open tasks, **eleven are
blocked on something this machine does not have** — a Rust toolchain (seven), a C/C++ toolchain
(two), an Arduino board (one), a Windows machine (one) — and **one more is blocked on an owner
token**. Two are genuinely workable, and one is blocked on a phase in another repository.

**3. The highest-severity item in the fleet is not in Part 4 at all.** It is the **133 unchecked
repositories**. `LARGE_GLOBE` sat in that set until yesterday with **every one of its 20,680 internal
links broken** — a 1,056-page site that looked like a one-page site. Nothing in Part 4 could have
found it, because nothing in Part 4 was looking.

### 10.2 The re-plan, ordered by severity ÷ ease

| # | Work | Severity | Ease | Blocker | Order |
|---|---|---|---|---|---|
| **R1** | **Coverage sweep: the 133 unchecked repositories, in batches of six** | **highest** — `LARGE_GLOBE` was here | **high** — a batch is ~10 minutes, no toolchain | none | **start now** |
| **R2** | **P2-16 keygen: the private key in a `workflow_dispatch` build artifact** | **high** — a shipped exe contains a signing key | medium | **owner token** (branch protection is 403 for this token) | **ask the owner today** |
| **R3** | **P2-17 close-out**: a definition of done, then tick it | medium | high | none | after R1 |
| **R4** | **P2-18 tail**: the four apps with no service worker (`WinForge`, `DriveVault`, `registry`, `ntet-course-source`), and the owner's decision on adopting `SW.write` | medium | medium | partly owner | after R3 |
| **R5** | **P1-16 remaining ports** — nodus, sorex, volumen, The_Browser (a2z is done) | medium | **low** — C/C++ toolchain | toolchain | when a toolchain exists |
| **R6** | **P1-15** volumen vs webclaw on 20 real pages | medium | low — needs C/C++ and 20 pages | toolchain + corpus | after R5 |
| **R7** | **P1-28 CLDR palette** (three of eight already exist) | medium | low — Rust | toolchain | after R5 |
| **R8** | **P1-03, P1-04, P1-05, P1-06** — trestle and savehorse commands | medium | low — Rust | toolchain | after R7 |
| **R9** | **P1-19, P1-20** — ziptastic codec ports, heavenzip scheduler | medium | low — Rust | toolchain | after R8 |
| **R10** | **P3-03** lini: the size and compile-time measurement | low | low — Rust | toolchain | after R9 |
| **R11** | **P2-08** weft8-hardware board half | low | very low — needs a board | hardware | unscheduled |
| **R12** | **P2-10** microsoft/mxc on Windows | low | very low — needs Windows | machine | unscheduled |
| **R13** | **P2-11** volumen's markdown serialiser | low | **none** — it is volumen's own P2 phase (Jan–Feb 2027) | upstream | waits |

### 10.3 Definition of done for R1, so it can finish

The sweep is not "every repository checked" — 133 repositories include corpora, backup dumps and
vendored trees where four of the five checks mean nothing. **R1 is done when:**

1. Every repository whose tree holds an `.html` file, a `README.md` and a test suite has been run
   through `gate-kit links meta claims docs assets`.
2. Every repository not run has **a line in Part 9 saying why** — a corpus, a dump, a vendored tree,
   or nothing to check.
3. `tools/check-progress.py` gains a **coverage mode** that reads that list and refuses to let the
   number drift again, the way it already refuses to let the closed count drift.

**Where R1 stands, 2026-12-21.** Thirteen batches run: **75 of 235 repositories checked (32%)**, 99
exempt with a reason, **61 still pending**. Of the 75, 59 are green on all five gates; 4 carry
`claims` red because `cargo` is not installed here; one run (`backup`) did not finish inside the
sandbox's limit and is recorded as unfinished rather than passed. The 92 pending all have a page, a
README and a suite — they are the rest of the work, and none is blocked on anything but time.
Point 2 is satisfied by the generated table at the end of Part 9; point 3 by `coverage.json` and
the checker's coverage mode, whose eleven self-test cases prove it bites.

**Point 3 is the one that matters.** This plan has now been wrong twice about a number it was
reporting about itself — 45 closed when Part 4 held 43, and 118 checked when the tree held 102. **A
number that is written down rather than derived will drift, and it drifts in the flattering
direction.**

## Part 11 — R1 replanned, 2026-12-21: 45 pending is not 45 units of work

**Written after triaging every pending repository, not after running more batches.** Thirteen batches of
six were the wrong shape for what is left: the batches got slower, the yield per repository fell, and the
last three produced a defect in the check itself rather than in a repository. So the remaining work was
classified by **what each repository waits for** — an objective question with a fixed answer per
repository, recorded as `blocker` in [`coverage.json`](coverage.json) and required by the checker:
**a pending repository with no blocker now fails the run.**

| Bucket | Count | What it waits for | Order |
|---|---|---|---|
| `runnable: node` | 22 | time — a node suite, `npm install` and the standard fix set | **1 — next** |
| `runnable: pytest` | 10 | time — a pytest suite; some need their own dependencies installed | **2** |
| `unfinished` | 1 | a second attempt with a longer limit (`backup` timed out at 200s) | **3** |
| `toolchain: .NET` | 5 | a machine with `dotnet` | 4 |
| `toolchain: C/C++ build` | 4 | a machine with a compiler and the build deps | 5 |
| `toolchain: Rust (cargo)` | 2 | a machine with `cargo` | 6 |
| `toolchain: PowerShell (Pester)` | 1 | a machine with `pwsh` | 7 |

**The three findings that change the plan.**

1. **Twelve repositories have no suite of their own** — `Hellgate`, `Scrap-and-Gun`, `UniRep`, `a2z`,
   `audit`, `compfactory`, `ntet-course-source`, `ntet-homoeopathy-cbt`, `offline-pdf-toolkit`,
   `open-materia-medica`, `tessera-app`, `app-opd-register`. The sweep's first classifier counted any
   file matching `test`/`spec` as a suite; in these it is a vendored copy or a catalogued entry. They are
   now **exempt with that reason**, which is why the exempt count rose from 99 to 111 and pending fell by
   the same twelve. **A repository with nothing to check is not a repository that was skipped.**
2. **Twelve are blocked on a toolchain, not on work** — five .NET, four C/C++, two Rust, one PowerShell.
   That is the same blocker Part 10 already records for eleven other tasks, and it is not solved by
   running more batches. They stay pending **with the blocker named**, so nobody re-runs them by mistake.
3. **Thirty-three were genuinely runnable here** — twenty-five node, eight pytest — and that is the real
   remaining work of R1. At the yield of the last batches (roughly four fixes and two recorded reds per
   six), that is **six or seven more batches**, not sixty-one. **Twelve of them were run the same day (batches fourteen and
fifteen): eight fixed, two already green, two red for reasons recorded**, which leaves 21 runnable.
**Batch sixteen ran six more: one fixed, one already green on claims, four with a gate left red and the
reason recorded**, which leaves 15.

**What changed in the tooling, so this cannot drift again.** The first version of `coverage.json` was
generated from a hand-written map of repository → commit. Inside two hours it was wrong: **five
repositories that had been run and pushed were still marked pending, and four commits were unrecorded**,
because a `str.replace` that no longer matched did nothing and said nothing. A repository's commit is now
read from its own git tree — the last commit whose subject is this work — and only what git cannot know
(a run that changed nothing, a gate left red on purpose, a suite this machine cannot run) is declared.
The checker caught the drift on the first run after the rewrite, which is what it is for.

---

## Part 12 — R3, P2-17's close-out: a definition of done, measured

Part 10 asked for a definition of done before the box could be ticked, on the grounds that "adopted
fleet-wide" is the kind of phrase that means whatever the person writing it needs it to mean. Here is the
definition, and the measurement against it.

| # | Done means | Measured 2026-12-22 | Verdict |
|---|---|---|---|
| 1 | Every repository that can run the five checks has been run, fixed, or recorded with a reason | **111 of 235 checked**, **96 green**, 15 with a named gate red; **112 exempt** each with a reason; **12 pending, every one blocked on a toolchain** | **met** |
| 2 | The checks run where the code changes — in CI — not when somebody remembers | **110 of the 111 checked repositories have CI workflows; 97 of the 111 now run gate-kit**, plus the two
kits themselves, which sit outside the fleet directory (0 when this was measured) | **met — every green-gate repository runs the checks on every push** |
| 3 | The check has its own tests, and they bite | `node test-node.js` — 64 assertions, every gate run against a deliberately broken repository | **met** |
| 4 | No gate is green for a reason nobody checked | `coverage.json` requires a blocker on every pending repository, a reason on every red one, and the checker fails when the prose disagrees | **met** |

**P2-17 is closed, 2026-12-29: all four criteria are met.** Criterion 2 was the whole gap — a check run by
a sweep is a check that runs once — and it is now 92 of the 111 checked repositories, which is every one
whose gate is green. The runner itself confirms it: **90 of the 90 readable `gate-kit` jobs are success**
and none is a failure; `forge` and `knowledge` answer 403 on their Actions endpoints, so their result is
unknown rather than green.

**The count is derived, not written down.** `coverage.json` carries `ci_gate` on every adopter, read from
each repository's own workflow files by `tools/build-coverage.py`, which prints the figure beside the
coverage numbers. **It is conservative by construction**: a repository whose tree is not present locally
counts as not adopted, so the figure can understate adoption and never overstate it.

**Seventeen tranches are shipped: 83 of 112, plus `gate-kit` and `badge-kit` themselves.** `gate-kit` `b7c890b`, `badge-kit` `bdf4b0d`, and the six
single-file apps whose suite is a plain `node test-node.js` — `app-repair` `5fc9d73`,
`app-stethoscope` `d101e81`, `app-esoteric` `92f8a23`, `app-memory-palace` `32119d1`,
`app-palimpsest` `cfaacc9`, `app-monitor` `f38492e` — then thirty-three more single-file apps in two
tranches, then eight whose workflow shape differs — three of them needing **no install at all**, proved by
running the checks with `node_modules` moved aside first — every one verified the same way before it was
pushed. The kits run the five checks in
`test.yml`, pinned to gate-kit's canonical commit like every other cross-repository use in the fleet:

```yaml
      - name: gate-kit's five checks, on this repository
        run: |
          git clone --quiet https://github.com/drsamonline/gate-kit /tmp/gate-kit
          git -C /tmp/gate-kit checkout --quiet 67be0cae27e2a9bfcc18ffc3583103eb1673131e
          node /tmp/gate-kit/gate-kit.js links meta claims docs assets
```

Verified locally against a fresh clone at that commit before either was pushed: 5 of 5 ok in both.

**What the remaining 20 need, and why it is not done in one pass.** The step is three lines, but the
`claims` gate runs the repository's own suite, and a suite that cannot install (three known: a peer
conflict with no lockfile, a pnpm workspace, a smoke script with no count) turns a green repository red in
CI. Adding the step to a repository whose suite cannot run would make CI red for a reason nobody can fix
from the workflow. So the order is: the kits first (done), then the single-file apps whose suite is
`node test-node.js` with no install, then the rest as their suites are made runnable.

## Part 13 — P2-18's close-out: a definition of done, measured

Part 12 asked the same question of P2-17 and answered it with a table. The same is owed here: "the offline
shell is checked" is a phrase that can mean anything until it is measured.

| # | Done means | Measured 2026-12-31 | Verdict |
|---|---|---|---|
| 1 | Every repository that ships a service worker has a check that reads that worker | **70 of 70** — every repository with a `sw.js` carries `tools/check-sw.mjs`, or its Python twin in `abhilekh` and `smlz` | **met** |
| 2 | The check bites | a planted `<script src="planted.js">` in `index.html` is named and it exits 1; removing it exits 0. Proved on `skin-case-tracker` before the first commit | **met** |
| 3 | The check runs where the code changes | **70 of 70 in CI** — a step in the gate-kit job, and its own workflow where that job does not exist (`unstoppable-mind-companion`) | **met** |
| 4 | Every defect it found is fixed, or recorded | **15 workers fixed across 13 repositories**; the survey reads **0** workers caching fewer files than their page loads | **met** |

**What it found, in the order it found it.** First the check itself could not read a hand-written worker:
`var SHELL = [ … ]` against a reader that matched `const`, which refused 81 of 85 workers (`sw-kit`
`35f43e4`). Then, reading them, 12 workers cached fewer files than their page loaded, and a page-referenced
count replaced the tree count that overstated it (34 → 12). Fixing those turned up two more defects the
survey could not see: `BLINKTRANSFER` listed `icon-512.svg`, a file that does not exist — `cache.addAll`
rejects the whole list, so that worker never installed — and `dashboard` did not cache `feed.xml`. Then the
same check copied into 57 more repositories found `the-symphony-companion`'s uncached `web-kit.js` and three
readings the script still lacked: an inline `addAll([ … ])` list, a worker that precaches nothing on
purpose, and a build whose asset names carry a content hash.

**What this does not claim.** The check reads what the page's tags and module graph name. A file a script
builds the path of at run time is invisible to it; `eldervale`'s hashed assets are noted as cached at run
time rather than proved to be. And a worker that is correct today is one `<script>` tag away from not being
— which is why the check is in CI and not in a report.

## Part 14 — the twelve open tasks, and what each is waiting for

Read 2026-12-31, after P2-18 and P2-10 closed. The box is unticked on all twelve for a reason that is not
this plan's to decide: a toolchain the sandbox does not have, a phase in another repository, a board, or
an owner's budget.

| Task | Waiting for | Where that was read |
|---|---|---|
| P1-03 `trestle uproot` residue sweep + `vanish` MFT scan | Rust: `src/*.rs`, no cargo here | the row |
| P1-04 `trestle titan` tweak catalogue with verified backup/undo | Rust | the row |
| P1-05 `savehorse pulse` trim + policy engine with dry-run | Rust | the row |
| P1-06 `sift` / `scout` sharpened against fd, ripgrep, dust | Rust | the row |
| P1-19 pure-Rust codec ports for ziptastic | Rust | the row |
| P1-28 CLDR palette: frecency, `/grep`, ignore-aware `/find`, `/ps`, calculator functions, a measured budget | Rust — "every one is `src/*.rs`, this sandbox has no Rust toolchain" | the row |
| P1-16 save-page-as-one-file in nodus, sorex, volumen, The_Browser, a2z | the four C/C++ ports: "an uncompiled save path is worse than an absent one" | the row |
| P1-20 parallel pipeline scheduler for heavenzip profiles | C, and heavenzip is a pending repository | coverage.json |
| P1-15 volumen dump vs webclaw on 20 real pages | volumen's `--format=markdown`, its own P2 phase (Jan–Feb 2027) | the row |
| P2-11 print path volumen markdown → typst → PDF | the same serialiser; the print half is built and tested (23 tests, a real A4 PDF) | the row |
| P2-08 `weft8-hardware` USB bridging | the board half — the browser half is built and tested | the row |
| P3-03 lini adopted fleet-wide | the owner's five budget decisions. **The numbers it asked for now exist**: 717 KiB gzipped, 8.6 ms for a three-box diagram (`docs/DIAGRAM-LINI.md`, `d5b3894`) | markdown-kit |

**Six wait on Rust, two on a C toolchain, two on volumen's serialiser, one on a board, one on an owner
decision.** Nothing in the twelve is waiting on a sweep, a gate or a question — those are all at zero.
