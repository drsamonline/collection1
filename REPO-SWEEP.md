# Full repo sweep — all 213 repositories against the sources

**Generated 2026-12-11.** Every repository in the fleet was scanned by reading its own README for what it claims and what it admits it does not do. The gap column quotes the repo's own words; the source column is filled only where a source genuinely helps.

**213 repos scanned · 71 with a source that helps · 142 with no fit.** (Four repositories have been created since this sweep — see *Added after the sweep* at the end.) A dash is a decision, not an omission: it means neither the 56 sources nor the two round-2 lists contain anything that would make that repo better.

## How to read this

> **Read the gap column with suspicion — 4 of 4 spot-checked claims were stale.**
> Every "gap" below is quoted from a repo's README. Four times I then read the code:
>
> | Repo | README said | Truth |
> |---|---|---|
> | TaskMeet | "Pages has to be switched on once, by hand" | Pages has been built all along |
> | app-doc-diff | "not live yet" | Pages built; the app works under its subpath |
> | GENTOOL | "CLI cannot start on any non-Windows platform" | it starts; two commands crashed and two raised out of `main()` |
> | feather | "PDF cannot yet [copy], because hayro hands back a page image" | `ROADMAP.md` says "v0.3 — selectable PDFs — done"; the code has the text layer and the app and CLI both use it |
>
> The README is the least reliable file in a repository: the ROADMAP, the CHANGELOG and
> the code are each more current. Treat this column as "what the repo claims", not as "what
> is missing" — P1-35 is the task that verifies them.


- **Gap / blocker** — the repo's own admission, quoted or trimmed from its README.

- **Source** — a project from the collection or the round-2 lists. A link means I read its README and can point at the feature that matches.

- **Task** — the plan step that closes it. `✓` means shipped.


## The table

| Repo | What it is | Gap / blocker it admits | Source that helps | Task |
|---|---|---|---|---|
| **APEX** | A browser-based open-world superpower simulation built on Three.js (WebGPU + TSL), Rust/WASM and | Save that cannot corrupt** / Versioned localStorage, every field coerced, an unreadable blob starts a new game instead of a white screen. Ported from eldervale. | — | — |
| **All4ONE** | 403 working tools in one portable Windows binary — file and folder work, encoding and hashing, i | — | [monolith](https://github.com/Y2Z/monolith), [fd](https://github.com/sharkdp/fd), [dust](https://github.com/bootandy/dust), [sd](https://github.com/chmln/sd), [portr](https://github.com/Brutus1066/portr) | P0-04 ✓ / P0-08 |
| **BLINKTRANSFER** | Offline file transfer over animated QR codes — no internet, no Bluetooth, no cables. | — | — | — |
| **CLDR** | A single tiny Rust binary that sits in the system tray, pops up on a keystroke and runs whatever | `/find` is depth-capped walkdir; history is a flat list; `/calc` is `+ - * / % ^`; "fast" is a design goal with no measured number | [zoxide](https://github.com/ajeetdsouza/zoxide) frecency for the cascade · [fd](https://github.com/sharkdp/fd) ignore-aware find · [ripgrep](https://github.com/BurntSushi/ripgrep) `grep` crate for a `/grep` · [lsd](https://github.com/lsd-rs/lsd) `/ls` rendering · [eva](https://github.com/nerdypepper/eva) calculator functions · [hyperfine](https://github.com/sharkdp/hyperfine) summon→paint budget · [monolith](https://github.com/Y2Z/monolith) `/web` capture · [procs](https://github.com/dalance/procs) a `/ps` | P1-28 |
| **Cobble** | To cobble is to make a thing from whatever is at hand; a cobble is the stone underfoot on a stre | — | — | — |
| **DayDoc** | — | — | [typst](https://github.com/typst/typst) | P2-01 |
| **GAMEASSETS** | GAME ASSESTS COLLECTION | — | — | — |
| **GAMEASSETS2** | GAME ASSESTS COLLECTION 2 | — | — | — |
| **GENTOOL** | Diagnose, shim, patch and repackage legacy Win32 software — without a debugger, a VM, or a suppo | "CLI cannot start on any non-Windows platform" | [rustregistry](https://github.com/ersinkoc/rustregistry) for the registry path | P2-13 ✓ — starts on Linux, exits 3 cleanly, `build-shim` builds a working DLL on Linux |
| **HCS** | CHCE — Holistic Compression Sources: the reference compressor sources the CHCE engines are built | so a bump that changes the licence cannot pass silently. | [proptest](https://crates.io/crates/proptest) + [insta](https://github.com/mitsuhiko/insta) for decoder fuzz/snapshot gates | P1-17 |
| **HMS** | HHMS — a LAN-based hospital management system purpose-built for homeopathic hospitals and clinic | — | [polars](https://github.com/pola-rs/polars), [flowgger](https://github.com/awslabs/flowgger), [qsv](https://github.com/dathere/qsv), [dbx](https://github.com/t8y2/dbx) | P1-07/P1-11 |
| **Hellgate** | Description A Doom-style 2.5D arena FPS in the browser — procedural sector maps, three weapons,  | — | — | — |
| **INDIA** | Twenty-four Indian monuments rebuilt as live 3D miniatures in the browser — every dome and latti | — | — | — |
| **KILN** | Spec in. Finished app out. A deterministic compiler for offline single-file apps — no model, no  | and refuses to write something that cannot build. | [andromeda](https://github.com/tryandromeda/andromeda), [typst](https://github.com/typst/typst), [lini](https://github.com/monfa-red/lini) | P3-01 |
| **LARGE_GLOBE** | A sourced reference library of hidden-world claims — the larger globe, the flat disc, the hollow | 1038 pages, 25.2 MB of HTML**, generated from a single source of truth for the navigation, footer and palette, so a new dossier cannot drift from the rest. | — | — |
| **MATERIA-MEDICA-BUILDER** | Build your own materia medica and repertory — offline, private and yours to export. | — | [ripgrep-all](https://github.com/phiresky/ripgrep-all), [anymd](https://github.com/SylphxAI/anymd) — search and lift text out of the classical source PDFs it ingests | P1-29 |
| **Matneo** | An AI-powered digital products and automation platform — practical planners, templates, AI resou | — | — | — |
| **MyChrome** | Portable browser launcher for Windows. Downloads a browser, unpacks it beside the executable and | — | [monolith](https://github.com/Y2Z/monolith) | P1-16 |
| **NEO** | NOVA — a statically typed, compiled systems programming language whose compiler lowers to C, Jav | "No GC, file I/O, threading, async helpers" — real, and a deliberate stage of the language; **not** the diagnostics gap I assumed. Diagnostics already have goldens, `//~` annotations, a four-way code check and five integrity checkers, all green | The one hole was fixture coverage: a code could exist with no golden case. Closed in `error-code-check.py`. proptest/quickcheck: still absent, still a real gap | P1-23 ✓ — NEO `05ed72e` |
| **NIDHI** | A private record vault. Records, folders, tags and links between them — offline, in one HTML fil | — | [anymd](https://github.com/SylphxAI/anymd), [ripgrep-all](https://github.com/phiresky/ripgrep-all) | P1-26 |
| **Nived** | — | — | — (roadmap is its own) | — |
| **Repertorium-Publicum** | Repertorium Publicum (2008), an open Kent-derived repertory, as a searchable ledger — 74,480 rub | — | [ripgrep-all](https://github.com/phiresky/ripgrep-all) | — |
| **Samhati** | A coding agent whose model is optional and never trusted with execution. 26 languages, a determi | — | [graphicle](https://github.com/graphicle-ai/graphicle) ✓, [firecracker](https://github.com/firecracker-microvm/firecracker), [localix-cli](https://github.com/localixai/localix-cli) | P0-07 ✓ / P1-01/P1-02 |
| **Scrap-and-Gun** | SCRAP & GUN — a retro pixel-art arena-defence shooter with tactical construction, escalating wav | — | — | — |
| **Single-File-Web-Apps** | Just a list of Single-File Web Apps (apps that are made of a single .html file with all dependen | — | — | — |
| **SmartNotes** | Notes that schedule themselves — write in plain English and the note is classified, prioritised, | — | — | — |
| **Sorta** | Ultra-light, offline-first semantic document sorter. One binary, no service, no telemetry, no cl | path; a missing model drops a tier and continues. | [dust](https://github.com/bootandy/dust) for the size view | — |
| **TOOLWORKS** | 969 tools from TTB and All4ONE in one searchable index. Both stay their own projects. | — | — | — |
| **TTB** | TinyToolBox — 591 tiny utilities bundled into one lightweight, offline-first browser extension f | Its own audit **removed 29 tools**: 22 for an unbundled library (all PDF tools, OCR, Excel, Prettier, OpenPGP) | [dprint](https://github.com/dprint/dprint) restores the formatter · [rpgp](https://github.com/rpgp/rpgp) or [minisign](https://github.com/jedisct1/minisign) the signing tool · [qsv](https://github.com/dathere/qsv) the spreadsheet path · PDF tools: link to `offline-pdf-toolkit` rather than re-bundle | P1-33 |
| **TaskMeet** | Notes in. Decisions out. A private workspace where a meeting note becomes a numbered decision, a | "Pages has to be switched on once, by hand" — the site is not live until that is done | — blocker is GitHub Pages, not a tool | P1-27 |
| **The_Browser** | Aetheris — an experimental C++ browser engine on a Ladybird/SerenityOS-derived codebase, built t | — | [servo](https://github.com/servo/servo) as the yardstick, [boa](https://github.com/boa-dev/boa) | P2-12 |
| **ULTIMATE-WINDOWS-OPTIMIZER** | A PowerShell and batch toolkit for documented, reversible Windows 10/11 debloat and performance  | done even though you cannot put it back. | [VoidTweaker](./VoidTweaker/), [rustregistry](https://github.com/ersinkoc/rustregistry), [itsukiManager](https://github.com/AlejandroBast/itsukiManager) | P2-07 |
| **UniRep** | Universal index over the classical homoeopathic repertories — one search surface across several  | "no FTS5 table (so the file opens in the WASM SQLite the offline build uses)" — every query is a scan | No external source fits: [search-kit](https://github.com/drsamonline/search-kit) already builds the inverted index this needs, at build time | P1-34 |
| **Veldra** | A town that builds itself. One hero who has to hold it. | — | — | — |
| **a2z** | The CHCE browser front end. Convert, compress, minify, unpack and inspect files on your own devi | — | [monolith](https://github.com/Y2Z/monolith) for whole-page capture | P1-16 |
| **abhilekh** | Offline, print-ready accreditation documents for Indian hospitals — NABH 6th Edition, SHCO, AYUS | 2. **Library** — templates with their real structure, working table columns and exemplar text marked so it cannot be shipped by accident. | [typst](https://github.com/typst/typst) ✓ probed (P0-09) | P2-01 |
| **accent-oracle** | It listens to four seconds of speech and guesses which accent it heard — on device, with a band  | — | — | — |
| **aethelgard-games** | Two free Aethelgard browser games — a visual novel (The Books) and a role-playing game (Chronicl | — | — | — |
| **aethelgard-rpg-engine** | A dependency-free vanilla-JavaScript engine for deep single-player browser RPGs. Engine only — t | — | — | — |
| **ai-bridge** | A VS Code extension that brings web-chat AI models into the editor, so you can work without leav | Repo bundle is budgeted with `chars/4` while the UI and the benchmark use `max(chars/4, words×1.35)` — two counters, one product | No external source needed: the fix was to collapse the two counters into `shared/src/text/tokens.ts`. graphicle would add a daemon to an offline extension; **not** a fit | P1-22 ✓ — ai-bridge `1f15a6d` |
| **ambient-sound-studio** | A private, offline ambient sound mixer in a single HTML file — 25 synthesised layers, 36 presets | — | — | — |
| **app-argue** | Forge app — offline, single-file, no account, no telemetry. | The rewrite is mechanical.** It removes fillers and fixes the punctuation. A model would write a better sentence; a model would also be a claim this app cannot make. | — | — |
| **app-attention** | Forge app — offline, single-file, no account, no telemetry. | by hour of the day, which is the thing you cannot see from inside a single session. | — | — |
| **app-babel** | Forge app — offline, single-file, no account, no telemetry. | Not built** / **A camera and a trained sign-language model.** The signs are synthetic and the page says so above the fold. | [anymd](https://github.com/SylphxAI/anymd), [webclaw](https://github.com/0xMassi/webclaw) | P1-26 |
| **app-belief** | Forge app — offline, single-file, no account, no telemetry. | Not built** / Any population statistic — deliberately, see below. | — | — |
| **app-builder** | A shared build kit that compiles a static web app into a single-file portable Windows EXE and an | ("More info" → "Run anyway"). Code-signing is out of scope for this kit. | [minisign](https://github.com/jedisct1/minisign) ✓ | P0-12 ✓ |
| **app-calm-room** | Forge app — offline, single-file, no account, no telemetry. | Not built** / **Sound.** A fire could crackle and there is none; the app says so rather than implying a soundtrack that is not there. | — | — |
| **app-carrier** | Forge app — offline, single-file, no account, no telemetry. | Not built** / **Bluetooth, cable transfer, QR transfer, and auto-selection between channels.** The file *is* the channel, and the page says so. | — | — |
| **app-claim** | Forge app — offline, single-file, no account, no telemetry. | Not built** / **Search and fetching.** The app never looks anything up, so it never presents an old chain as a current one. You record what you found. | [typst](https://github.com/typst/typst) | P2-01 |
| **app-clip-loom** | Clip Loom — clipboard programs you can read: strip tracking, tidy text, keep what matters. Weft- | expressions, no library, nothing you cannot follow with a pencil. | — | — |
| **app-companion-forge** | Forge tooling, not a product app — an offline pocket console for the Forge system. | — | — | — |
| **app-daily-doodle** | Forge app — offline, single-file, no account, no telemetry. | this app cannot have. What ships is the part that works alone: a prompt, a drawing, a streak, a card. | — | — |
| **app-decay** | Forge app — offline, single-file, no account, no telemetry. | A firing note cannot even be reopened.** "Locked from being worked on" is taken literally: you can add to it, nothing else. | — | — |
| **app-doc-diff** | Forge app — offline, single-file, no account, no telemetry. | "not live yet. The build credential cannot create a GitHub Pages site" | [ripgrep-all](https://github.com/phiresky/ripgrep-all) for text inside the documents it compares | P1-27 |
| **app-encrypted-case-log** | Per-patient clinical notes encrypted on the device with AES-256-GCM — offline, no account, no se | — | — | — |
| **app-endpoints** | Endpoints — find the right free API for a job: an offline directory of 2,214 public APIs, filter | not a monitor. `QUEUE/app-endpoints.md` in forge records each of these as not built. | [webclaw](https://github.com/0xMassi/webclaw) — 2,214 entries that must stay current need a fetch→clean path | P1-32 |
| **app-esoteric** | Forge app — offline, single-file, no account, no telemetry. | Not built** / **A complete dictionary.** Seven symbols is a demonstration of the structure, not a dictionary — said on the page, in the app, in NOTICE and here. | — | — |
| **app-field-kit** | Forge app — offline, single-file, no account, no telemetry. | Bad input** / Wrong band count → refused; no place → refused; a species that is not bundled cannot be confirmed. | — | — |
| **app-hearth** | Forge app — offline, single-file, no account, no telemetry. | An event with no time is refused**, rather than defaulting to now: a rule engine that guesses the clock is a rule engine you cannot test. | — | — |
| **app-image-toolkit** | Compress, resize, convert and strip the GPS from photos on your own device — nothing uploaded, n | — | — | — |
| **app-jacquard** | Jacquard — the loom you program: a Weft-8 8-bit assembler and VM with the device's sensors as me | — | [insta](https://github.com/mitsuhiko/insta) + [proptest](https://crates.io/crates/proptest) — golden disassembly and round-trip tests for an assembler/VM | P1-23 |
| **app-lantern** | A whole library served over your own Wi-Fi — browse and search offline content on the LAN, with  | — | [monolith](https://github.com/Y2Z/monolith), [webclaw](https://github.com/0xMassi/webclaw) | P0-04b |
| **app-ledger** | Forge app — offline, single-file, no account, no telemetry. | "no OCR exists in this estate, so entries are typed" | [anymd](https://github.com/SylphxAI/anymd) is the closest thing to the OCR it says the estate lacks | — |
| **app-mail-merge** | Forge app — offline, single-file, no account, no telemetry. | Not built** / Attachments. A direct send of any kind — by design, not by omission. | — | — |
| **app-memory** | Forge app — offline, single-file, no account, no telemetry. | — | [monolith](https://github.com/Y2Z/monolith), [anymd](https://github.com/SylphxAI/anymd), [graphicle](https://github.com/graphicle-ai/graphicle) | P1-26 |
| **app-memory-palace** | Forge app — offline, single-file, no account, no telemetry. | Not built** / Multiple rooms, images, and **any spaced-repetition schedule** — the last is deliberate. | — | — |
| **app-mind-kit** | Forge app — offline, single-file, no account, no telemetry. | — | [lini](https://github.com/monfa-red/lini) | P2-03 |
| **app-minutes** | Forge app — offline, single-file, no account, no telemetry. | — | [typst](https://github.com/typst/typst) | P2-01 |
| **app-monitor** | Forge app — offline, single-file, no account, no telemetry. | "Matched nothing" is a failure, not an empty success**, and the message says the rule may be wrong *or* the page may have changed — the app cannot tell which. | [flowgger](https://github.com/awslabs/flowgger), [rustrak](https://github.com/rustrak/rustrak), [tasklet](https://github.com/stav121/tasklet) | P1-07b |
| **app-nearby** | Forge app — offline, single-file, no account, no telemetry. | Not built** / **The LAN transport**, and therefore real multi-device presence. Also QR joining. The demo runs the whole room on one device, and says so on the page. | — | — |
| **app-nest** | Forge app — offline, single-file, no account, no telemetry. | Not built** / **The LAN transport**, so no real multi-device sync; and **"who is home"**, which needs the presence that transport would carry. Both named on the page. | — | — |
| **app-opd-register** | A daily OPD register for multi-location clinics — month register, dashboard, day-wise statistics | — | [polars](https://github.com/pola-rs/polars) for the dashboard, [qsv](https://github.com/dathere/qsv) for CSV in/out | P1-07 |
| **app-open-when-bad** | Forge app — offline, single-file, no account, no telemetry. | — | — | — |
| **app-oracle** | Forge app — offline, single-file, no account, no telemetry. | Not built** / Face detection in browsers that do not ship `FaceDetector` — Firefox and Safari among them; there the app says so instead of pretending it looked. | — | — |
| **app-organon-reader** | An offline reader for the Organon of Medicine, sixth edition, in the 1922 Boericke translation — | — | [ripgrep-all](https://github.com/phiresky/ripgrep-all) for full-text search inside the book, [anymd](https://github.com/SylphxAI/anymd) for the text layer | P1-29 |
| **app-palimpsest** | Forge app — offline, single-file, no account, no telemetry. | Not built** / Nothing else — no tags, folders, search or sync. The spec forbids a second job and the engine has no shape for one. | [ripgrep-all](https://github.com/phiresky/ripgrep-all) | P1-26 |
| **app-panchang** | A daily Indian almanac — tithi, nakshatra, yoga, karana, rahu-kaal and muhurat, computed offline | — | — | — |
| **app-pantry** | Forge app — offline, single-file, no account, no telemetry. | "reading ingredients from a photo needs an on-device vision model" | [anymd](https://github.com/SylphxAI/anymd) — same OCR/vision gap, same closest source | — |
| **app-paperwork** | Forge app — offline, single-file, no account, no telemetry. | Judge a scheme it cannot read.** No condition found means no verdict, and it says so. | [typst](https://github.com/typst/typst) | P2-01 |
| **app-poets-studio** | Rhyme, metre and fixed forms, fully offline — a poetry workshop that measures what you wrote, wi | — | — | — |
| **app-quorum** | Forge app — offline, single-file, no account, no telemetry. | Not built** / **A camera, a QR scanner, and real cryptography.** The signing is a keyed checksum and the page says so. | — | — |
| **app-rally** | Forge app — offline, single-file, no account, no telemetry. | — | — | — |
| **app-repair** | Forge app — offline, single-file, no account, no telemetry. | Not built** / **A full guide library.** Five appliances, ten guides — a demonstration of the structure, and every guide says what it is. | — | — |
| **app-rota** | Forge app — offline, single-file, no account, no telemetry. | Not built** / **LAN sharing.** The app opens locally and says the others have not seen the change yet — which is true, and better than a sync that fails silently. | — | — |
| **app-semaphore** | Forge app — offline, single-file, no account, no telemetry. | Not built** / **The LAN transport**, and therefore real multi-device messaging. Also **encryption**: messages are plain text on each device. | — | — |
| **app-stethoscope** | Forge app — offline, single-file, no account, no telemetry. | Eight bands, not a spectrogram.** Eight named bands can be tested and read; a picture cannot. | — | — |
| **app-story-engine** | A book the reader moves through: choices, carried state, and a trail of where you have been. Off | — | [lini](https://github.com/monfa-red/lini) | P2-03 |
| **app-study** | Forge app — offline, single-file, no account, no telemetry. | — | — | — |
| **app-sundial** | Forge app — offline, single-file, no account, no telemetry. | One function for both marks and shadows.** `timeAt(dial, position)` is used by the hour marks and by every shadow, which is why they cannot disagree. | — | — |
| **app-symbiote** | Forge app — offline, single-file, no account, no telemetry. | Not built** / **A language model.** There is none: answers are assembled with fixed phrasings, which is exactly why the app can show its work. | — | — |
| **app-thermals** | Homoeopathic remedies by thermal reaction — what each classical source actually says, quoted in  | — | [ripgrep-all](https://github.com/phiresky/ripgrep-all) — "what each classical source actually says" needs the sources searchable | P1-29 |
| **app-voice** | An elder's own words, kept and printed as they were given — and your written voice, measured so  | The clip is kept even with no words.** An elder's recording is the irreplaceable thing; a missing transcript is recoverable, a deleted recording is not. | — | — |
| **app-weft-puzzles** | Weft Puzzles — small programming puzzles you solve in Weft-8 assembly, on the machine from Jacqu | — | — | — |
| **art-kit** | The art primitives Forge was missing: an indexed palette, a pixel canvas, draw ops, a delta undo | The art primitives Forge was missing.** Zero dependencies, one file, no assets. | [lini](https://github.com/monfa-red/lini) | P1-10 |
| **astro-kit** | The shared astronomy core: sun and moon longitude (Meeus), ayanamsa, sunrise/sunset, and tithi,  | — | — | — |
| **audio-kit** | Synthesis, theory, patterns and notation for offline apps: ADSR envelopes, oscillator voices, fi | missing source, or a copyleft licence this licence cannot carry. | — | — |
| **audit** | The change log for the drsamonline fleet: what was measured, what was fixed, and the evidence. | cross-repo change cannot be reverted per repo. | [tokei](https://github.com/XAMPPRocky/tokei), [provenant](https://github.com/getprovenant/provenant), [hyperfine](https://github.com/sharkdp/hyperfine) | P0-03/P0-13 |
| **awesome-singlefile-tools** | A curated list of zero-dependency, local-first, single-file HTML apps, frameworks, and platforms | — | — | — |
| **backup** | Snapshot a repository before a merge replaces it — a reusable GitHub workflow plus a zero-depend | single repository, so it cannot write to the dumps repo.) | [minisign](https://github.com/jedisct1/minisign) — signed backups | P0-12b |
| **base-bench** | Every number base, unit and timezone on one page, with the working shown — offline, no accounts. | — | [hyperfine](https://github.com/sharkdp/hyperfine) — the measurement engine this app is about | P1-24 |
| **blinkcode-ai** | An optical file-transfer PWA — compress a file into a File DNA container, paint it as SpectraCod | — | — | — |
| **bmi-bmr-tdee-macros-fluid-calculator** | A single-file clinical calculator — BMI, BMR (Mifflin–St Jeor), TDEE, macros, fluids and body co | — | — | — |
| **boericke-repertory** | Boericke's Repertory as a free, offline single-file web app — a searchable clinical repertory an | — | [ripgrep-all](https://github.com/phiresky/ripgrep-all) | — |
| **book-kit** | The companion-app-from-a-book pattern: chapters, key points, practices, flashcards, search and r | — | [typst](https://github.com/typst/typst), [mdbook-i18n-helpers](https://github.com/google/mdbook-i18n-helpers) | P2-01/P2-02 |
| **canteen-lan** | Order from your table over the room's own Wi-Fi — a LAN canteen board built with Forge. | — | [miniserve](https://github.com/svenstaro/miniserve) for the menu/asset drop | P1-31 |
| **case-kit** | Clinical case tracking: sections, dated symptoms, follow-ups, a timeline and a summary. | — | — | — |
| **chalk-lan** | A shared whiteboard for the room: everyone on the same Wi-Fi draws on the same board, live. | bounded at 5000), so a buggy or hostile peer on the LAN cannot break the board. | [miniserve](https://github.com/svenstaro/miniserve) for sharing the exported board | P1-31 |
| **code-kit** | QR encoding (versions 1-40, L/M/Q/H, all eight masks), a small syntax highlighter and copyable s | — | [delta](https://github.com/dandavison/delta), [graphicle](https://github.com/graphicle-ai/graphicle) | P1-08 |
| **collection1** | — | — | — | — |
| **compfactory** | The development workspace for the CHCE multi-repository project. | — | — | — |
| **compress-kit** | The shared compression core: gzip, deflate and deflate-raw via the platform's Compression Stream | — | — | — |
| **conqueror-os** | A private, offline resilience workspace in a single HTML file — read, reflect, journal, track an | — | — | — |
| **control-panel** | Every workflow in every repo: what runs, when, what calls what, and what is connected to nothing | This panel** (public) is the **map** — what runs, what calls what, what is missing, and the routes. | [tasklet](https://github.com/stav121/tasklet) — "what runs, when" is a schedule, and the workflows are steps with dependencies | P1-20 |
| **corefit-md** | CoreFit MD — a five-minute video-guided morning core routine. Clip-accurate playback (every set  | missing, and as the source for the `scripts/figures.py` pipeline. | — | — |
| **corpus-extendum** | The public domain, properly shelved — a free library of out-of-copyright books, readable in the  | — | [anymd](https://github.com/SylphxAI/anymd), [ripgrep-all](https://github.com/phiresky/ripgrep-all), [monolith](https://github.com/Y2Z/monolith) | P1-26 |
| **corpus-extendum-vault-01** | Book storage for Corpus Extendum — the public-domain library. Ten books, PDF + EPUB + text + rec | — | [anymd](https://github.com/SylphxAI/anymd) | P1-26 |
| **crypto-kit** | The shared crypto core: AES-256-GCM, PBKDF2 passphrase keys, sealed envelopes and one-time view, | — | — | — |
| **dance-fight** | A single-file browser rhythm game where every fight move is a dance move, driven by the beat gri | dance is locked to the audio playhead — so it can't drift, and it doesn't depend on frame rate. | — | — |
| **dashboard** | Live status of the drsamonline system — the repo fleet, build health, downloads and the store. | — | [tokei](https://github.com/XAMPPRocky/tokei) ✓ pending, [tasklet](https://github.com/stav121/tasklet) | P0-03 |
| **drsamonline** | Dr. Sohil Momin — homeopathic physician & builder of offline-first open-source software | — Book storage for Corpus Extendum — public-domain books as PDF, EPUB, text and records, built to reach 2.5 GB where a Pages site cannot. | — | — |
| **drsamonline.github.io** | Personal project index — a self-updating page that reads the GitHub API so new repositories appe | — | — | — |
| **dumps** | Pre-merge backups written by drsamonline/backup. PRIVATE on purpose: it holds source code, and a | — | — | — |
| **dumps-2** | Pre-merge backups (part 2). Written by drsamonline/backup. | — | — | — |
| **dumps-3** | Pre-merge backups (part 3). Written by drsamonline/backup. | — | — | — |
| **dumps-4** | Pre-merge backups (part 4). Written by drsamonline/backup. | — | — | — |
| **dumps-5** | Pre-merge backups (part 5). Written by drsamonline/backup. | — | — | — |
| **dumps-6** | Pre-merge backups (part 6). Written by drsamonline/backup. | — | — | — |
| **eldervale** | A third-person low-poly action RPG that runs in a browser tab. Sword, sprint, quest, save — Thre | — | — | — |
| **eon-commando** | EON COMMANDO — a retro run-and-gun platformer in one self-contained HTML file: three eras, five  | Broad-phase bullets** skip enemies they cannot reach before doing box maths. | — | — |
| **export-kit** | Save text, JSON, CSV and binary to the user's device, and bundle files into a store-only ZIP. | — | [typst](https://github.com/typst/typst) | P2-01 |
| **faztest-fast-file-forge** | A Brotli front end for files you would rather not upload: compress and decompress in the browse | — | [crabz](https://github.com/sstadick/crabz) as the multi-threaded Brotli reference, [hyperfine](https://github.com/sharkdp/hyperfine) as the harness | P1-30 |
| **feather** | A read-only document viewer that opens before you blink — small, portable, cross-platform, summo | ~~"EPUB can [copy]; PDF cannot yet"~~ — **false since v0.3**; `feather-pdf` emits a full `TextLayer` from hayro's glyph runs and the app and CLI both use it | [ripgrep-all](https://github.com/phiresky/ripgrep-all) for searching *other* documents beside the open one | P1-21 ✓ — README corrected, feather `a223da9` |
| **forge** | Forge - the drsamonline system kit: control plane, templates, prompts, workflows, and the live d | — | [ripsecrets](https://github.com/sirwart/ripsecrets) ✓, [ruff](https://github.com/astral-sh/ruff) ✓, [typos](https://github.com/crate-ci/typos) ✓, [tasklet](https://github.com/stav121/tasklet), [cowork-forge](https://github.com/sopaco/cowork-forge) | P0-01/02/10 ✓ / P1-09 |
| **form-kit** | 24 form controls for offline apps — inputs, OTP, select, autocomplete, calendar, upload, checkbo | — | — | — |
| **frame-kit** | The shared transfer-frame core: a self-describing frame, a rateless collector and byte/checksum  | — | — | — |
| **game-kit** | The shared game core: a fixed-timestep loop, input, scenes, save/load and maths. | — | — | — |
| **gentle-pediatrics-companion** | A triage-first home companion for a sick child — nine common childhood situations, a red-flag ch | — | — | — |
| **heavenzip** | The CHCE orchestrator — chains prebuilt compression binaries into one pipeline. | > with `"ok": false`. A missing binary is refused before the input is touched. | [tasklet](https://github.com/stav121/tasklet) — dependency-ordered parallel steps | P1-20 |
| **helioprism** | One app, two optical transports — send a file with light over QR codes or a colour matrix, with  | — | — | — |
| **holistic** | Eight traditions, one quiet app — numerology, sun-sign astrology, lunar phase and biorhythm. Off | Daily draw.** One card, hexagram or rune per day, fixed by the date so it cannot be re-rolled. | — | — |
| **homoeopathic-materia-medica-repertory-json** | Open-domain homoeopathic materia medica and repertory texts as app-ready JSON — 13 books (1840–1 | — | [qsv](https://github.com/dathere/qsv) for the JSON/CSV shapes | — |
| **iamsingle-sfwa-directory** | A curated, community-submittable directory of single-file web apps — one HTML file, all dependen | — | — | — |
| **idle-city-ages-of-growth** | A single-file idle city-builder that grows from a Stone Age village into a Fusion Age world-city | — | — | — |
| **kinemorph** | A browser animation studio for real video: React + TypeScript + PixiJS editor with a GSAP timeli | — | — | — |
| **kinemotif** | A single-file HTML animation studio: turn a paragraph into a moving, scored presentation. Six ar | — | — | — |
| **kitbox** | 493 tools across 27 categories in one HTML file | The landing page. Built from the app's own stylesheet, so the two cannot drift. | — | — |
| **knowledge** | Forge knowledge base: run logs, resolved issues, and the system documents (plans, build order, m | — | [webclaw](https://github.com/0xMassi/webclaw) ✓, [anymd](https://github.com/SylphxAI/anymd), [graphicle](https://github.com/graphicle-ai/graphicle) | P0-05 ✓ / P1-26 |
| **kosh** | The CHCE file workbench — split, squeeze, archive, verify and inspect files. CLI plus a local we | — | [crabz](https://github.com/sstadick/crabz) as the multi-threaded benchmark reference | P1-19 |
| **lan-kit** | The shared LAN core: a local room with a real-time channel over Server-Sent Events and POST. | — | [miniserve](https://github.com/svenstaro/miniserve) — "send a file to the room" is a directory server, which the board transport is not | P1-31 |
| **lexora** | LEXORA — Layered EXact-text Repository and Adaptive compression architecture: canonicalise text, | — | [proptest](https://crates.io/crates/proptest)/Hypothesis, [insta](https://github.com/mitsuhiko/insta), [stringzilla](https://github.com/ashvardanian/StringZilla), [hyperfine](https://github.com/sharkdp/hyperfine) | P1-17/P1-18 |
| **lm-kit** | — | — | — | — |
| **local-first-tools** | Curated list of local-first, offline-capable, privacy-respecting tools | — | — | — |
| **lockhtml** | PIN-protect or one-time-view any HTML file with AES-256-GCM — a cross-platform CLI plus a browse | — | — | — |
| **lofi-studio-pro** | A lofi beat machine that runs entirely in the browser. Six tracks, nine ambience layers, live ta | The shell ships with its own dependencies.** Tone.js is served from `vendor/`, not a CDN, so a blocked network cannot leave a drawn but silent app. | — | — |
| **lumen** | Lumen — a fast, fully offline photo library in the spirit of Google Picasa. Windows, Linux and A | "There is no map yet ... because [map tiles are an internet feature]" — Places groups by GPS with no map | — (an offline map needs map tiles, not a tool) | — |
| **markdown-kit** | Markdown to HTML with a streaming reveal: render what is finished and hold back what could still | — | [webclaw](https://github.com/0xMassi/webclaw), [monolith](https://github.com/Y2Z/monolith), [lini](https://github.com/monfa-red/lini) | P1-10 / P0-05b |
| **ml-kit** | The classic algorithms from scratch for offline features: tf-idf, Naive Bayes, k-NN, k-means, PC | — | — | — |
| **mnemosyne-companion** | A study companion for Mnemosyne Materia Medica — 100 polycrest remedies as poetic pearls, keynot | — | — | — |
| **mood-mixer** | A private, offline-ready color playground: three mood sliders in, a four-color palette out. HSL/ | — | — | — |
| **motion-kit** | The shared motion core: springs, easings and transition presets as numbers — the Lobe UI motion  | — | — | — |
| **music** | Album-wise music page for drsamonline.github.io/music — streams from SoundCloud, Suno, Flow Musi | — | — | — |
| **musicgen** | A pocket generative composer — an offline-first PWA that writes, synthesises, masters and export | — | — | — |
| **neon-engine** | A code-only open-world game engine for the browser — no assets, no dependencies; every texture,  | — | — | — |
| **neon-games** | Two free open-world browser games on the Neon Engine — Dead Zone (zombie survival) and Neon Poli | — | — | — |
| **neon-runner** | A retro auto-fire side-scrolling shooter in one self-contained HTML file — move, jump and duck;  | — | — | — |
| **neon-velocity** | A procedural retro side-scrolling shooter for Godot 4.3 — zero binary assets, every sprite and s | — | — | — |
| **neonboom** | A beat workstation that lives in a browser tab. 27 procedurally synthesised loops, hardware-styl | — | — | — |
| **nodus** | One browser core, many faces. Fork of NetSurf rebuilt as a library with framebuffer, GTK, headle | — | [boa](https://github.com/boa-dev/boa), [andromeda](https://github.com/tryandromeda/andromeda), [monolith](https://github.com/Y2Z/monolith) | P2-12/P1-16 |
| **ntet-course-source** | PRIVATE — source, question bank, build tooling and licence keys for the NTET 2026 Homoeopathy co | — | — | — |
| **ntet-homoeopathy-cbt** | Offline-first NTET 2026 (Homoeopathy) preparation console: 8-unit blueprint, 15-day plan, 100-qu | — | — | — |
| **offline-pdf-toolkit** | Merge, split, rotate, reorder, watermark, number and compress PDFs entirely in the browser — no  | Form fields** / Reads the AcroForm, fills it, and flattens the values into the page so they cannot be edited back. | [typst](https://github.com/typst/typst) for authoring (it edits, it cannot create) | P2-01 |
| **open-materia-medica** | The classical homeopathic materia medica in plain language — 344 remedy portraits, with a free w | — | [ripgrep-all](https://github.com/phiresky/ripgrep-all) for search across scanned pages | P1-29 |
| **optical-kit** | The shared optical-transfer core: a systematic LT fountain code, self-describing frames and a pl | — | — | — |
| **pico** | A personal automation engine on the Python standard library alone: 66 rules, four risk tiers, un | — | [tasklet](https://github.com/stav121/tasklet), [nushell](https://github.com/nushell/nushell) | P1-09/P3-04 |
| **planner-pro** | An offline-first planner for day, week, month and year. Multi-profile, PIN locked, no accounts,  | Data health** — a check for missing ids, duplicates, dangling repeats and trash; repair fixes what can be fixed and never deletes a day or a note. | — | — |
| **profile-kit** | A small reusable kit for a theme-aware, self-updating GitHub profile — hero banner, metrics card | — | [tokei](https://github.com/XAMPPRocky/tokei) — real LOC per language instead of the API's byte counts | P1-25 |
| **raylib-starter** | One C file on raylib: fixed timestep, scenes, CRC-checked save and an ECS — the C answer to game | cannot reuse the machinery, the machinery is wrong. | — | — |
| **read-live-transform-app** | A companion PWA to Read. Live. Transform.: A Practical Reading of the Qur'an — read the verse, l | — | — | — |
| **registry** | Central database for Forge: repo list, kit dependency graph, build status, audit history, quota, | — | [tokei](https://github.com/XAMPPRocky/tokei) | P0-03 |
| **remedy-finder** | An offline homeopathic repertory workbench — 178 remedies, 634 symptoms, 30,412 graded links fro | "The Boericke extraction covers 379 of roughly 700 entries, so 46 remedies have no Boericke quote" | [anymd](https://github.com/SylphxAI/anymd) + [ripgrep-all](https://github.com/phiresky/ripgrep-all) — lift text from the remaining source pages | P1-29 |
| **remedy-relationship-explorer** | An offline single-file explorer for homeopathic remedy relationships, built from public-domain m | — | — | — |
| **repertory-kit** | The homeopathic repertorisation core: rubric grading and grade-weighted remedy scoring. | — | — | — |
| **repertory-reader** | A quiet reading room for seventeen classical homoeopathic repertories — 271,421 rubrics and 744, | — | [ripgrep-all](https://github.com/phiresky/ripgrep-all) | — |
| **retro-strike** | A complete retro third-person shooter in a single HTML file — a custom software 3D renderer and  | — | — | — |
| **saga-vn-engine** | Saga — a small, dependency-free visual-novel engine for the browser. Plain JavaScript, one style | 1. Every load is wrapped in try/catch — a broken mod cannot take the game down. | — | — |
| **savehorse** | savehorse is a single Rust workspace that replaces a portfolio of twenty-two small Windows utili | count, so the documentation cannot quietly go stale. | [RustWTM](https://github.com/rustwtm/rustwtm), [bottom](https://github.com/ClementTsang/bottom), [procs](https://github.com/dalance/procs), [dust](https://github.com/bootandy/dust), [fd](https://github.com/sharkdp/fd) | P1-05/P1-06 |
| **seance** | Strongbox — sealed notes opened once: seal a note with a passphrase and it opens a single time.  | — | — | — |
| **search-kit** | Ranked search over big corpora — an inverted index with prefix and fuzzy matching. | — | — | — |
| **skills** | Reusable, machine-consumable skills extracted from every drsamonline project — a categorised, se | — | — | — |
| **skin-case-tracker** | A private, offline skin-case tracker built on the HHMS dashboard — history, habits, mapping and  | — | — | — |
| **smartbill-app** | A fast, serverless single-page GST billing and invoicing app for Indian businesses, with local I | — | [typst](https://github.com/typst/typst), [qsv](https://github.com/dathere/qsv) | P2-01 |
| **smartnote-scheduler** | Retired — merged into SmartNotes on 2026-12-03. The app lives there. | — | — | — |
| **smlz** | Pack, compress and unpack files in the browser. No upload, no account, no CDN. | What shipped, what is blocked and every enhancement proposed: **the ledger** · as a page. | — | — |
| **sorex** | A featherweight FLTK browser for machines the modern web forgot. Fork of Dillo, hardened for spe | `tools/build.sh` passes flags and tells you what is missing. | [ruffle](https://github.com/ruffle-rs/ruffle), [monolith](https://github.com/Y2Z/monolith) | P2-12/P1-16 |
| **srs-kit** | Spaced repetition (SM-2) for flashcards — scheduling, lapses, due cards and stats. | — | — | — |
| **sui** | Sui — verification-first, privacy-aware free-tier AI gateway. Free tiers, verified before use. | Budgets that cannot be fooled** — daily and per provider, counted from a per-day total rather than a memory window, so a busy day does not silently stop counting. | [localix-cli](https://github.com/localixai/localix-cli) provider abstraction; [webclaw](https://github.com/0xMassi/webclaw) for clean page fetch | P1-32 |
| **tessera** | UNDER DEVELOPMENT — not finished, not released. Federation mesh + CRM core with a hash-chained l | committed document does not match a fresh run, so it cannot drift into being a claim. | [async-graphql](https://github.com/async-graphql/async-graphql) if a query layer appears — low confidence, repo is unfinished | — |
| **tessera-app** | UNDER DEVELOPMENT — not finished, not released. Single-file CRM console: provenance per field, h | — | — | — |
| **the-symphony-companion** | A pocket PWA companion to The Symphony of the Present — the book's ideas as cards, its practices | gracefully — if a script is blocked, the content is shown rather than hidden. | — | — |
| **today-card** | Today Card — one card for the day: your date, one intention, one task and a streak. Offline, no  | — | — | — |
| **tokens-kit** | The Lobe UI token set as data: 121 colour names, 187 values per mode, sizes and shadows — genera | lobe-mygo's own token source so it cannot drift from it. | — | — |
| **trestle** | Twelve Windows system-maintenance tools in one Rust workspace. One shared Win32 layer, two binar | — | [RustWTM](https://github.com/rustwtm/rustwtm), [VoidTweaker](./VoidTweaker/), [rustregistry](https://github.com/ersinkoc/rustregistry), [app-uninstaller](https://github.com/ducaoya/app-uninstaller), [itsukiManager](https://github.com/AlejandroBast/itsukiManager) | P1-03/P1-04/P1-05 |
| **ui-kit** | A reactive UI layer small enough for a single file: signals, computed, reactive effects, hypersc | — | — | — |
| **unstoppable-mind-companion** | An offline companion to The Unstoppable Mind — the book's key points, exercises, a 7-day challen | — | — | — |
| **volumen** | The web as text, at the speed of reading. Fork of Lynx with deterministic markdown and JSON dump | — | [webclaw](https://github.com/0xMassi/webclaw) for extraction quality, [typst](https://github.com/typst/typst) for print | P1-15/P2-11 |
| **web-kit** | The shared offline-first runtime for drsamonline apps: storage, i18n (EN/HI/GU), CSV, PWA, theme | missing source, or a copyleft licence this licence cannot carry. | [mdbook-i18n-helpers](https://github.com/google/mdbook-i18n-helpers) ✓ | P0-06 ✓ |
| **weft8-classroom** | Weft-8 Classroom — a teacher's pack and exercises for teaching how a computer works, offline, in | is missing — then the check names the register and the value that was expected. | — | — |
| **weft8-compare** | Weft-8 beside x86 and ARM — the same algorithm in three machines, so you can see which part is t | — | — | — |
| **weft8-hardware** | Weft-8 on real silicon — a C port of the Loom's 8-bit machine, an Arduino/ESP32 sketch and a par | — | [awawausb](https://github.com/camil686/awawausb) | P2-08 |
| **weft8-kit** | The Loom's Weft-8 as a reusable kit — an auditable, step-limited rule engine you can drop into a | — | [andromeda](https://github.com/tryandromeda/andromeda) · [insta](https://github.com/mitsuhiko/insta) golden snapshots | P3-01 / P1-23 |
| **whispering-body-first-aid** | A home homeopathic first-aid companion of 30 remedies with a symptom finder, dosing guidance and | — | — | — |
| **widgets-kit** | The component layer for offline apps: buttons, tags, avatars, alerts, progress, modals, drawers, | — | — | — |
| **ziptastic** | The CHCE native engine — a single binary with the codecs embedded. | "0.3–0.6 MB/s at -9 against xz's 1–2 MB/s"; parallel trades ratio for speed | [sevenz-rust2](https://github.com/hasenbanck/sevenz-rust2), [lzma-rust2](https://github.com/hasenbanck/lzma-rust2), [bzip2-rs](https://github.com/trifectatechfoundation/bzip2-rs), [zopfli](https://github.com/zopfli-rs/zopfli) | P1-19 |

---

## Blockers that can be closed here, with no new source

These came out of the sweep as things the fleet already admits are stuck. None of them needs
any of the 56 sources — they need one afternoon and the credentials/CI you already have.

| Repo | The blocker, in its own words | What closes it |
|---|---|---|
| **TaskMeet** | ~~"Pages has to be switched on once, by hand"~~ | **Not a blocker — corrected 2026-12-11.** The Pages API reports `status: built`. The README was stale and is fixed (TaskMeet `0fbe035`) |
| **app-doc-diff** | ~~"not live yet. The build credential cannot create a GitHub Pages site"~~ | **Not a blocker — corrected 2026-12-11.** Pages reports `status: built`, and every asset the app loads is a relative reference, so it works under `/app-doc-diff/play/`. README fixed (app-doc-diff `f954b0a`) |
| **GENTOOL** | "CLI cannot start on any non-Windows platform" | **Done 2026-12-11** (GENTOOL `844e5cc`). It already had a platform guard that two commands bypassed; now all five Windows-only commands exit 3 with one sentence, bad input exits 2, and `build-shim` builds a working 32-bit DLL **on Linux** |
| **All4ONE** | "PyInstaller cannot cross-compile a Windows binary" | Already solved in practice (the Windows runner builds it) — worth stating in BUILDING.md so it stops reading like a defect |
| **profile-kit** | languages panel shows byte counts, not LOC | tokei (P1-25) |
| **app-ledger**, **app-pantry** | "no OCR exists in this estate"; "needs an on-device vision model" | Not closable with these sources. anymd is the closest thing and is not OCR — this stays open and honest |

## The 71 fits, by family

| Family | Repos | What the sources actually give them |
|---|---|---|
| Windows / system | CLDR, trestle, ULTIMATE-WINDOWS-OPTIMIZER, GENTOOL, All4ONE, savehorse, Sorta, feather | Depth per tool (fd, dust, sd, portr), the tweak/registry/residue reference set, and a PDF text layer for feather |
| CHCE / compression | HCS, ziptastic, heavenzip, kosh, lexora, a2z | Property and snapshot gates, pure-Rust codec ports, a pipeline scheduler, multi-threaded benchmark parity, SIMD string matching |
| Browsers | nodus, sorex, volumen, The_Browser, MyChrome | An extraction engine, save-page-as-one-file, a JS engine, Ruffle for legacy content, typst for print |
| Agents / AI | Samhati, ai-bridge, Forge, pico, KILN, Nived | Code graph, context reduction, ACP, role orchestration, scheduling |
| Documents / print | abhilekh, DayDoc, app-paperwork, app-minutes, app-claim, smartbill-app, book-kit, export-kit, offline-pdf-toolkit | typst as the print path (probed: 164 ms, Devanagari and Gujarati correct) |
| Knowledge / capture | knowledge, NIDHI, corpus-extendum, app-memory, app-babel, app-lantern, app-palimpsest, markdown-kit, art-kit, app-mind-kit, app-story-engine | webclaw + monolith + anymd + ripgrep-all + lini |
| Homeopathy data | Repertorium-Publicum, open-materia-medica, boericke-repertory, repertory-reader, homoeopathic-materia-medica-repertory-json | ripgrep-all for search across scanned pages, qsv for the JSON/CSV shapes |
| Fleet ops | dashboard, registry, audit, backup, app-monitor | tokei metrics, provenant licence scan, hyperfine, minisign |

## New tasks from the sweep

| ID | Task | Repo | Source |
|---|---|---|---|
| P1-21 | PDF text layer: copy + search inside PDFs, which hayro's page image cannot give | feather | ripgrep-all, anymd |
| P1-22 | Cut the context ai-bridge injects: a code graph and clean markdown instead of raw page text | ai-bridge | graphicle, webclaw, localix-cli |
| P1-23 | Golden diagnostics and parser round-trips: snapshot the error output, generate the inputs | NEO | insta, proptest, ruff's annotate-snippets |
| P1-24 | Make hyperfine the measurement engine inside the benchmarking app | base-bench | hyperfine |
| P1-25 | Real LOC per language in the languages panel | profile-kit | tokei |
| P1-26 | Ingest and search across PDF/DOCX/EPUB for the library repos | NIDHI, corpus-extendum, app-memory, app-babel, app-palimpsest | anymd, ripgrep-all, monolith |
| P1-27 | Unblock Pages for TaskMeet and app-doc-diff | TaskMeet, app-doc-diff | — (ops) |
| P2-13 | GENTOOL starts off-Windows and explains what it would do | GENTOOL | — |

## What has no fit, and why — stated once

142 repos get a dash. The families that will never appear in this table:

- **Single-file Forge apps** (~55): offline, one HTML file, no build. Their needs are kit
  features (i18n, markdown, export), which arrive through the kits, not through a source.
- **Games** (APEX, Hellgate, eldervale, retro-strike, neon-*, Scrap-and-Gun, eon-commando,
  dance-fight, idle-city): no source here is a game.
- **3D / visual** (INDIA, LARGE_GLOBE, kinemorph, kinemotif, Cobble): ditto.
- **Asset collections** (GAMEASSETS, GAMEASSETS2, awesome-singlefile-tools,
  iamsingle-sfwa-directory, Single-File-Web-Apps): lists, not programs.
- **Personal / study** (INDIA, ntet-*, corefit-md, bmi-bmr-*, planner-pro, music, dumps-*):
  content, not code with gaps.
- **Optical transport** (optical-kit, BLINKTRANSFER, blinkcode-ai, helioprism): nothing in
  either list touches a rateless optical channel.

**One naming note:** there is no repository called `nova`. `NEO`'s README describes the
language as **NOVA**, so I treated "nova" as NEO. If you meant a separate repo, it is not in
the 213.

---

## Second pass — the software repos that still get a dash, and why

You were right that a dash was doing too much work. Every software repo below was looked at
again after CLDR: what it is, what it lacks, and whether anything in either list could help.
A dash here is now a stated reason.

| Repo | Why no source fits |
|---|---|
| **BLINKTRANSFER** | Optical transport; no fit |
| **Matneo** | A products platform; no source maps to it |
| **Veldra** | A game |
| **ambient-sound-studio** | An audio app; nothing fits |
| **app-argue** | Single-file app; kit features only |
| **app-attention** | Single-file app; kit features only |
| **app-belief** | Single-file app; kit features only |
| **app-calm-room** | Single-file app; kit features only |
| **app-carrier** | Single-file app; kit features only |
| **app-clip-loom** | Clipboard text programs; nothing fits |
| **app-companion-forge** | Forge tooling; the Forge tasks cover it |
| **app-daily-doodle** | Single-file app; kit features only |
| **app-decay** | Single-file app; kit features only |
| **app-encrypted-case-log** | Crypto records; crypto-kit covers it |
| **app-esoteric** | Single-file app; kit features only |
| **app-field-kit** | Single-file app; awawausb (P2-08) is the hardware path |
| **app-image-toolkit** | No image-processing source in either list — All4ONE's own image tools are the reference |
| **app-mail-merge** | Single-file app; print path is print-kit (P2-01) |
| **app-memory-palace** | Single-file app; graphicle/anymd reach it through knowledge (P1-26) |
| **app-nearby** | Single-file app; lan-kit's transport is the answer, not a source |
| **app-nest** | Single-file app; kit features only |
| **app-open-when-bad** | Single-file app; kit features only |
| **app-oracle** | Single-file app; kit features only |
| **app-poets-studio** | Needs a pronunciation dictionary, which no source provides |
| **app-quorum** | Single-file app; kit features only |
| **app-rally** | Single-file app; kit features only |
| **app-repair** | Single-file app; kit features only |
| **app-rota** | Single-file app; kit features only |
| **app-semaphore** | Single-file app; kit features only |
| **app-stethoscope** | Single-file app; kit features only |
| **app-sundial** | Single-file app; kit features only |
| **app-symbiote** | Single-file app; kit features only |
| **app-voice** | Voice capture and print; nothing fits |
| **astro-kit** | Meeus astronomy; no source provides it |
| **audio-kit** | DSP primitives; no source provides them |
| **blinkcode-ai** | Optical transport; no fit |
| **bmi-bmr-tdee-macros-fluid-calculator** | A clinical calculator; nothing fits |
| **case-kit** | Domain record, already built |
| **compfactory** | A workspace for CHCE; the CHCE tasks cover it |
| **compress-kit** | The platform's own Compression Streams; CHCE is ahead |
| **conqueror-os** | A journal; kit features only |
| **corefit-md** | Video-guided routine; content |
| **crypto-kit** | AES-GCM and envelopes, already built — cotp/rpgp are adjacent, not better |
| **drsamonline** | A profile page; content |
| **drsamonline.github.io** | A project index; content |
| **form-kit** | 24 controls; nothing fits |
| **frame-kit** | Transfer frame + rateless collector; no source touches it |
| **gentle-pediatrics-companion** | Triage content |
| **helioprism** | Optical transport; no fit |
| **lm-kit** | Language-model plumbing; nothing fits |
| **lockhtml** | Crypto page locking; nothing in either list improves it |
| **lofi-studio-pro** | An audio app; nothing fits |
| **ml-kit** | Classic algorithms from scratch; adopting a library would defeat the point |
| **mnemosyne-companion** | A book companion; content |
| **mood-mixer** | A colour tool; tokens-kit is the layer |
| **motion-kit** | Springs and easings; nothing fits |
| **music** | Audio content |
| **musicgen** | Audio generation; nothing fits |
| **ntet-course-source** | Course content |
| **ntet-homoeopathy-cbt** | Exam preparation content |
| **optical-kit** | LT fountain codes; no source touches it |
| **planner-pro** | A planner; no source is a planner |
| **read-live-transform-app** | A book companion; content |
| **remedy-relationship-explorer** | A view over existing data |
| **repertory-kit** | Domain scoring, already built |
| **seance** | One-time sealed notes; ditto |
| **search-kit** | It *is* the search layer; nothing here beats an in-process tf-idf index |
| **skills** | An extraction pipeline for its own repos; no source is a skill extractor |
| **skin-case-tracker** | Domain tracker on the HMS dashboard |
| **smlz** | In-browser pack/unpack; nothing to add |
| **srs-kit** | SM-2 scheduling, already built |
| **the-symphony-companion** | A book companion; content |
| **today-card** | A single-card app; kit features only |
| **tokens-kit** | Token data; nothing fits |
| **ui-kit** | A reactive layer; nothing fits |
| **unstoppable-mind-companion** | A book companion; content |
| **whispering-body-first-aid** | Remedy content |
| **widgets-kit** | Component layer; nothing fits |
| **APEX** | A 3D game — no source in either list is a game |
| **Cobble** | A 3D illustrated city; nothing fits |
| **GAMEASSETS** | An asset collection, not a program |
| **GAMEASSETS2** | An asset collection, not a program |
| **Hellgate** | A browser FPS |
| **INDIA** | 3D monument miniatures |
| **LARGE_GLOBE** | A reference library of claims; content |
| **Scrap-and-Gun** | A browser shooter |
| **Single-File-Web-Apps** | A list, not a program |
| **awesome-singlefile-tools** | A list, not a program |
| **local-first-tools** | A list, not a program |
| **iamsingle-sfwa-directory** | A directory, not a program |
| **SmartNotes** | Notes that schedule themselves — the scheduling idea is tasklet's, and the app is single-file |
| **smartnote-scheduler** | Retired, merged into SmartNotes |
| **accent-oracle** | Speech classification — needs a model, which no source provides |
| **aethelgard-games** | Games |
| **aethelgard-rpg-engine** | A game engine; no source is one |
| **saga-vn-engine** | A visual-novel engine; ditto |
| **neon-engine** | A game engine; ditto |
| **neon-games** | Games |
| **neon-runner** | A game |
| **neon-velocity** | A game |
| **neonboom** | An audio workstation; nothing fits |
| **retro-strike** | A game |
| **dance-fight** | A game |
| **eldervale** | A game |
| **eon-commando** | A game |
| **idle-city-ages-of-growth** | A game |
| **game-kit** | The shared game core; no source is a game engine |
| **raylib-starter** | A C starter; nothing fits |
| **kinemorph** | An animation studio; nothing fits |
| **kinemotif** | An animation studio; nothing fits |
| **app-hearth** | Single-file app; kit features only |
| **app-panchang** | Almanac arithmetic (tithi, nakshatra); no source provides it |
| **app-study** | Single-file app; kit features only |
| **app-weft-puzzles** | Weft-8 puzzles — the engine's own tests are the reference |
| **weft8-classroom** | Teaching material; content |
| **weft8-compare** | A comparison document; content |
| **holistic** | Numerology and astrology content |
| **dumps** | Backup data, not a program |
| **dumps-2** | Backup data |
| **dumps-3** | Backup data |
| **dumps-4** | Backup data |
| **dumps-5** | Backup data |
| **dumps-6** | Backup data |
| **tessera-app** | Unfinished; async-graphql is the only plausible source and it is already noted on tessera |
| **collection1** | This collection — the sources themselves |

---

## P1-35 — verifying the claims against the code (2026-12-11)

The table above quotes READMEs. Four spot-checks in a row found those quotes stale, so this
pass checked the claims I had written into the plan against each repo's **ROADMAP.md,
CHANGELOG.md and file tree** — the files that record what actually shipped.

**28 claims checked · 7 stale · 4 repos have no ROADMAP or CHANGELOG to check against.**

### Stale — the work was already done

| Repo | What the plan assumed missing | What the repo has | Plan change |
|---|---|---|---|
| **pico** | "no scheduler for timed or chained runs" | `packs/schedule.py` — persistent daily jobs (`daily HH:MM CMD`), `jobs` / `unjob`, inverse handlers for undo, a heartbeat `doctor` reads, tests T91–T94 | P1-09 narrows to **chained** steps: a job is one command, not a pipeline with dependencies |
| **lexora** | "no property tests" | `tests/test_canonicalize_invariants.py` — five named invariants (idempotence, untouched alphabet, ASCII passthrough, script-safety fuzz, output shape) plus 9 byte-exact golden vectors | P1-17 narrows to **generative** property testing: it uses `random` with fixed seeds and hand-written cases, not Hypothesis strategies with shrinking |
| **HMS** | "no analytics or reporting layer named" | `backend/app/api/v1/endpoints/` — `reporting.py`, `reports_clinical.py`, `reports_financial.py`, `report_pdf.py`, `dashboard.py` | P1-07 shrinks: reporting exists; polars would change how it is computed, not whether it exists |
| **feather** | "PDF cannot yet [copy]" | full `TextLayer` from hayro glyph runs; app search, copy and CLI `text`/`find` use it | closed (P1-21) |
| **TaskMeet** | "Pages has to be switched on" | Pages `status: built` | closed (P1-27) |
| **app-doc-diff** | "not live yet" | Pages built; relative asset paths | closed (P1-27) |
| **GENTOOL** | "CLI cannot start off Windows" | starts; five commands now exit 3 cleanly | closed (P2-13) |

### Accurate — checked, and the limitation is real

| Repo | Claim | Evidence |
|---|---|---|
| **NEO** | no GC, file I/O, threading, async | CHANGELOG: "Core modules complete, **I/O and threading pending**" |
| **TTB** | 29 tools removed for unbundled libraries | its own CHANGELOG lists all 29 with reasons |
| **remedy-finder** | Boericke extraction covers 379 of ~700 | its CHANGELOG states it as an explicit limit |
| **ziptastic** | 0.3–0.6 MB/s at `-9` | its 1.0.0 changelog and `FINDINGS.md` say the same, with the rows where it is level with `xz` |

### Cannot be checked — no ROADMAP or CHANGELOG

**profile-kit, registry, audit, UniRep** publish neither file, so a claim about them can only
be tested against code, and two of those (profile-kit, UniRep) are the ones whose claims I
have already had to soften.

### Documents corrected in the repos themselves

A finding that stays in this repository is a finding nobody acting on that repo will read. Each
one was written back where it belongs, with the evidence and the date:

| Repo | The document that was wrong | What it said | What it says now | Commit |
|---|---|---|---|---|
| **pico** | `docs/ARCHITECTURE.md` | the diagram listed `Scheduler (future)` | `Scheduler`, with a paragraph naming `packs/schedule.py`, its commands and its heartbeat — and stating what a job is *not* (no dependency ordering, no parallel steps, no retry) | `b153dcc` |
| **lexora** | `CONTRIBUTING.md` | "There is no test suite, linter, or CI configured yet" | 52 test modules · `pytest -q` → 716 passed, 13 skipped · `.github/workflows/ci.yml` green on main · **linter still absent** · the one real gap: generative property testing (invariants use fixed seeds, so nothing is shrunk) | `0c3bfa1` |
| **feather** | `README.md` | "PDF cannot yet [copy], because hayro hands back a page image" | PDF text is selectable and searchable; the app's search and copy and the CLI's `text`/`find` all use the layer; `ROADMAP.md` annotated with the drift | `a223da9` |
| **TaskMeet** | `README.md` | "Pages has to be switched on once, by hand" | Pages is on; the token cannot *create* a site, only deploy to one | `0fbe035` |
| **app-doc-diff** | `README.md` | "not live yet. The build credential cannot create a GitHub Pages site" | live; every asset is a relative reference, so it works under `/app-doc-diff/play/` | `f954b0a` |
| **GENTOOL** | `README.md` + `docs/PLATFORM_SUPPORT.md` | "CLI cannot start on any non-Windows platform"; "never a traceback" | five Windows-only commands exit 3 with one sentence; bad input exits 2; `build-shim` builds a working DLL on Linux; the platform page now carries the measured table | `844e5cc` |
| **HMS**, **registry**, **audit** | — | — | **Nothing to correct.** Their own docs are accurate; the stale claims were mine, and the plan was narrowed instead | — |

### What this pass changes

1. **Three plan items shrink** (P1-09, P1-17, P1-07) — each was written as "build X" where the
   repo already has X and needs a narrower version of it.
2. **The gap column's job is now stated**: it records *what a repo claims*, and this section is
   the check. Anyone acting on a row should read this section first.
3. **A repo with no ROADMAP or CHANGELOG cannot be verified from documentation** — for those,
   only reading the code answers the question, and that is the remaining work.

## Added after the sweep — 2026-12-11 → 13

Four repositories exist that this sweep did not scan. Three were created by the owner;
the fourth was built in this plan and published to a repo the owner created.

| Repo | Created | What it is | What the plan does about it |
|---|---|---|---|
| **HHMSPHARMA** | 2026-12-11 | Offline LAN hospital management **and pharmacy billing** — 111 files in `server/ client/ shared/ tests/ docs/`, FastAPI + SQLite WAL, `1.0.0-slice8b`, its `TECH_DOCS.md` calls it a *"Unified HMS + Pharmacy workspace"* and names HMS 105 times; slices 0–8B with an upgrade/rollback procedure | **P2-14.** A sibling that shares HMS's model, not a fork to archive — so the call is absorb or sibling, with the reason written down. **No PDF anywhere** (`typst` and `PDF` appear zero times), so invoices are the first `print-kit` adoption outside the plan's own list |
| **dailyforge** | 2026-12-12 | One science-backed action per day — 132 files, Svelte 5 + SvelteKit 2 + Tauri 2 + Capacitor, Dexie for storage, uPlot charts; carries its own `ADR.MD`, `ARCHITECTURE.MD`, `AUDIT.MD`, `PLAN.MD` | **P2-15.** It has already written its own gap list (`AUDIT.MD` F-10…F-20) and four of those are fleet work: F-12 PolyForm is not OSI-approved, F-13 DB encryption not addressed, F-15 CI never tested offline, F-17/F-18/F-19 legal entity, pricing and repo URL still placeholders |
| **keygen** | 2026-12-12 | **Private** (confirmed). 9 files: `README.md` (the policy), one folder per product, `hhms/keys/private.pem` **in the working tree**, `hhms/keygen.py`, `hhms/issued/2026.csv` (the issued-licence register) and one workflow | **P2-16.** The only repo in the fleet where a leak is unrecoverable, and reading it found three concrete risks: the sole workflow triggers on **`push` to main touching `*/keys/**`** — a build that reads the private key starts without a human; the register sits beside the key; and secret scanning will flag the `.pem` unless it is allowlisted with a reason |
| **Print-kit** | 2026-12-12 | Markdown to a print-ready PDF through typst — built by **P2-01** and pushed to a repo the owner created | Already **P2-01**; the remaining half is adoption in `abhilekh`, `HMS` and `book-kit` |

That takes the fleet from **213 to 217** repositories, and the plan from 65 rows to 68.
Nothing in the original sweep is invalidated: none of the four changes a fit or a dash
already recorded, because none of them is a source — three are apps and one is a key store.
