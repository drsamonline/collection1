# Source Collection — cleaned reference library

40 projects · 27,087 files · 338.0 MB. Each folder is one upstream repository with the reading-useful parts kept: documentation, build manifests and the core source tree.

## What is kept / removed

**Kept** — `README*`, `LICENSE`, `CHANGELOG`, `CONTRIBUTING`, `SECURITY`, architecture notes, `docs/` `doc/` `book/` `devdocs/` in full, and the source tree (`src/`, `crates/`, `lib/`, `cmd/`, `include/`, `app/`, `packages/`) with the project's own manifest files.

**Removed** — `.git`, CI configs (`.github/`, `.gitlab-ci.yml`, buildkite), `tests/` `benches/` `examples/` `fixtures/`, assets and media (images, fonts, icons, screenshots), vendored and third-party code, build output (`target/`, `dist/`, `build/`), lockfiles, `node_modules`, translation tables (`locales/`, `i18n/`), third-party licence dumps, generated data tables, and any single file over 1.5 MB that is not Markdown.

Nothing was modified inside a file; the kept files are byte-for-byte upstream.

## Projects

| # | Folder | Project | What it is | Main language | Docs entry | Licence | Files |
|---|--------|---------|-----------|---------------|-----------|---------|-------|
| 1 | [`Astur/`](Astur/) | Astur | Tiling window manager for Windows 10/11 written in Rust. | Rust, Markdown | `README.md` | Apache-2.0 | 255 |
| 2 | [`RustWTM/`](RustWTM/) | RustWTM | Windows task manager and resource governor in Rust, with dry-run policy mode. | Rust, Markdown | `README.md` | MIT | 329 |
| 3 | [`VoidTweaker/`](VoidTweaker/) | VoidTweaker | Windows 10/11 system tweaker (registry, services, network, power plans); Tauri v2 + Rust + React. | Rust, TypeScript | `README.md` | - | 52 |
| 4 | [`alacritty/`](alacritty/) | alacritty | GPU-accelerated cross-platform terminal emulator, OpenGL based; config in TOML. | Rust, Markdown | `README.md` | Apache-2.0 | 132 |
| 5 | [`andromeda/`](andromeda/) | andromeda | Modular embeddable JavaScript/TypeScript runtime in Rust, with opt-in extension crates (console, fs, net) and a reference CLI + REPL. | Rust, TypeScript | `README.md` | MPL-2.0 | 225 |
| 6 | [`async-graphql/`](async-graphql/) | async-graphql | High-performance, spec-compliant GraphQL server library for Rust (code-first schema, subscriptions, federation). | Rust, Markdown | `README.md` | Apache-2.0 | 331 |
| 7 | [`awawausb/`](awawausb/) | awawausb | Windows utility that bridges USB hardware to web browsers (WebUSB), Tauri + Rust. | Rust, JavaScript | `README.md` | ISC | 44 |
| 8 | [`bat/`](bat/) | bat | `cat` clone with syntax highlighting, git integration and paging. | Rust, Markdown | `README.md` | Apache-2.0 | 120 |
| 9 | [`bottom/`](bottom/) | bottom | Cross-platform graphical process/system monitor for the terminal (`btm`): CPU, memory, disk, network, temperature. | Rust, Markdown | `docs/README.md` | MIT | 267 |
| 10 | [`broot/`](broot/) | broot | Terminal file navigator: tree browsing, fuzzy search, previews and file operations. | Rust, Markdown | `README.md` | MIT | 274 |
| 11 | [`cowork-forge/`](cowork-forge/) | cowork-forge | Full-stack multi-agent AI development system: PM / architect / engineer agent roles producing artefacts end to end. | Rust, Markdown | `README.md` | MIT | 332 |
| 12 | [`dbx/`](dbx/) | dbx | Desktop database client/IDE (Rust core + Vue desktop app, many DB drivers, NixOS-packaged). | TypeScript, Rust | `README.md` | Apache-2.0 | 6901 |
| 13 | [`delta/`](delta/) | delta | Syntax-highlighting pager for git, diff and grep output. | Rust, Markdown | `README.md` | MIT | 166 |
| 14 | [`exa/`](exa/) | exa | Modern replacement for `ls` (unmaintained; fork is eza). | Rust, Shell | `README.md` | MIT | 219 |
| 15 | [`firecracker/`](firecracker/) | firecracker | AWS microVM manager (VMM) for serverless/container workloads, written in Rust. | Rust, Markdown | `README.md` | Apache-2.0 | 472 |
| 16 | [`fractalide/`](fractalide/) | fractalide | Service-programming platform built on typed dataflow graphs, combining Rust, Nix and Scheme nodes. | Rust, Nix | `doc/README.md` | MPL-2.0 | 308 |
| 17 | [`graphicle/`](graphicle/) | graphicle | Code-graph service for coding agents (Graphify ported to Rust, plus memory): functions, callers and decisions cited to file and line, over MCP. | Rust, Python | `README.md` | Apache-2.0 | 688 |
| 18 | [`helix/`](helix/) | helix | Modal, multi-selection text editor for the terminal (Kakoune-inspired). | Scheme, Rust | `README.md` | MPL-2.0 | 1717 |
| 19 | [`itsukiManager/`](itsukiManager/) | itsukiManager | Windows disk-space manager in Rust: fast disk/MFT scanning, large-file and duplicate detection, SMART health, CLI + desktop app. | Rust, TypeScript | `README.md` | MIT | 84 |
| 20 | [`kdash/`](kdash/) | kdash | Fast and simple terminal dashboard for Kubernetes. | Rust, Markdown | `README.md` | MIT | 92 |
| 21 | [`kwant/`](kwant/) | kwant | Self-hosted AI bot team: a lead bot delegates to other bots, approval gates on risky steps, single Rust binary with embedded web app. | TypeScript, Rust | `README.md` | MIT | 1610 |
| 22 | [`lini/`](lini/) | lini | Small declarative language and compiler that turns plain text into themeable SVG figures (flowcharts, mindmaps, ER, schematics). | Rust, Markdown | `README.md` | MIT | 310 |
| 23 | [`localix-cli/`](localix-cli/) | localix-cli | Lightweight terminal coding agent in one <4 MB Rust binary; works with editor (ACP), CI, ChatGPT/OpenRouter/local models. | Rust, Markdown | `README.md` | MIT | 1060 |
| 24 | [`monolith/`](monolith/) | monolith | CLI that saves a complete web page — HTML, CSS, JS, images — as a single self-contained HTML file. | Rust, Markdown | `README.md` | ISC | 34 |
| 25 | [`nfm/`](nfm/) | nfm | NeoFM: TUI file manager with built-in multi-tab text editor, written in Rust. | Rust, Markdown | `README.md` | - | 12 |
| 26 | [`nushell/`](nushell/) | nushell | Structured-data shell: pipelines of typed tables instead of plain text streams. | Rust, Markdown | `devdocs/README.md` | MIT | 1827 |
| 27 | [`polars/`](polars/) | polars | Multi-threaded dataframe library (Rust core, Python bindings, query optimiser, lazy API). | Rust, Python | `docs/README.md` | MIT | 2864 |
| 28 | [`portr/`](portr/) | portr | Lightning-fast port inspector and process killer. | Rust, Markdown | `README.md` | MIT | 21 |
| 29 | [`procs/`](procs/) | procs | Modern replacement for `ps`, with colour, tree view and configurable columns. | Rust, Markdown | `README.md` | MIT | 114 |
| 30 | [`ripgrep/`](ripgrep/) | ripgrep | Line-oriented recursive regex search tool that respects gitignore (`rg`). | Rust, Markdown | `README.md` | MIT | 181 |
| 31 | [`ruff/`](ruff/) | ruff | Extremely fast Python linter and formatter in Rust (also ships the ty type checker crates). | Rust, Markdown | `README.md` | MIT | 2298 |
| 32 | [`rustregistry/`](rustregistry/) | rustregistry | Native Windows registry inspector and repair utility with backup/undo, Tauri + Rust. | Rust, JavaScript | `README.md` | MIT | 198 |
| 33 | [`starship/`](starship/) | starship | Minimal, fast, customisable cross-shell prompt. | Markdown, Rust | `docs/README.md` | ISC | 746 |
| 34 | [`topgrade/`](topgrade/) | topgrade | Single command that upgrades everything on your machine: package managers, toolchains, plugins, dotfiles. | Rust, Markdown | `README.md` | MIT | 111 |
| 35 | [`typst/`](typst/) | typst | Modern markup-based typesetting system (compiler, layout engine, incremental by design). | Rust, Typst | `docs/README.md` | Apache-2.0 | 496 |
| 36 | [`webclaw/`](webclaw/) | webclaw | Web extraction engine that turns pages into clean markdown/JSON for LLM and RAG pipelines; CLI, MCP server, REST API and SDKs. | Rust, Markdown | `README.md` | MIT | 171 |
| 37 | [`wezterm/`](wezterm/) | wezterm | GPU-accelerated terminal emulator and multiplexer with Lua configuration. | Markdown, Rust | `docs/index.md` | MIT | 1181 |
| 38 | [`yal-file-listing/`](yal-file-listing/) | yal-file-listing | Fast `ls`/`lsd`-style file listing utility with icons and colour-coded output. | Markdown, Rust | `README.md` | - | 5 |
| 39 | [`zellij/`](zellij/) | zellij | Terminal workspace and multiplexer with layouts, plugins (WASM) and panes/tabs. | Rust, Markdown | `README.md` | MIT | 783 |
| 40 | [`zoxide/`](zoxide/) | zoxide | Smarter `cd` that jumps to directories you use most (frecency ranking). | Rust, Markdown | `README.md` | MIT | 57 |

## Notes

- Folder names drop the `-main` / `-master` suffix of the uploaded archive.
- `dbx`, `kwant`, `ruff`, `polars` and `zellij` are the large folders — they are genuinely code-heavy projects; nothing bloated was kept.
- `exa` is upstream-archived; its maintained fork is `eza`.
- Source archives were `.zip` snapshots of each project's default branch, not git clones, so there is no commit history in this repository.
