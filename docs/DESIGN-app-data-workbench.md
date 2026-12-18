# Design: `app-data-workbench` — and what it absorbs from the round-2 sources

**Recorded 2026-12-17 by the integration plan (P2-09). Owner: DR SOHIL MOMIN.**
**Status: design recorded. The app itself is P2-06 and is not greenlit, so there is no
repository yet — this page is the design the repository would start from.**

## What it is

An offline data bench: open CSV, SQLite, Parquet or JSON, query it with SQL, chart it, export
it — in the browser, on the machine the data is already on. Aimed at clinic and audit data,
which is the fleet's own subject matter: a hospital's month of billing, an audit's sample
schedule, a repertory's export.

The promise is the same one every other app makes: **no upload, no account, no server, no
CDN.** A file opened in this bench does not leave the machine, and that is the whole reason it
can be pointed at patient data at all.

## What each round-2 source contributes — and what is refused

| Source | What it is | Absorbed as | Refused |
|---|---|---|---|
| **polars** (Part 2.5) | a Rust dataframe library with Python bindings | the **semantics**: lazy query plan, typed columns, `group_by`/`join`/`pivot` behaving like a dataframe rather than like a spreadsheet | the **library**: it is Python + Rust, and this app is a browser page. Shipping it means a server, which is the one thing the app cannot have |
| **DuckLocal** (Part 7, Tier A) | native desktop workspace for CSV/Parquet/JSON | the **shape**: open a file → a table → a query → a result grid, in one window | the **native shell**: a desktop binary breaks "runs from a URL, installs nothing" |
| **nushell** (Part 2.5) | a shell where everything is a table | the **result model**: every query returns a table, and every table can be charted or exported without a second step | the **language**: pico already rejected a second grammar for structured data (`pico/docs/DECISION-STRUCTURED-DATA.md`), and the same reasoning holds here — SQL is the language, because the user already knows it |
| **dbx** (Part 2.5) | a database client | the **connection list**: recent files, their schemas, a schema pane beside the editor | the **server connections**: this bench opens files, not servers |
| **kwant / agent sources** (Part 7) | bot teams | nothing — out of scope here | everything |

**One source is deliberately not absorbed: polars.** A dataframe's speed is worth nothing if it
costs a server, and the datasets this bench is aimed at — a clinic's year, an audit's sample —
are small enough that the browser is not the bottleneck. If a real file ever proves otherwise,
the measurement comes first and the design changes after it.

## The engine decision, and the measurement it needs

Two candidates, and the choice is a size question more than a feature question:

| Candidate | Gives | Costs |
|---|---|---|
| **sql.js** (SQLite compiled to WASM) | SQL, one dialect the fleet already speaks — HMS, HHMSPHARMA and pico all use SQLite | no Parquet, no Arrow |
| **DuckDB-WASM** | SQL **and** Parquet, CSV, JSON, Arrow, with the analytics functions a data bench wants | a much larger download, and the first load is the thing a user judges |

**The decision rule, recorded now so it is not argued later:** measure the compressed transfer
size and the time-to-first-query on a 50 MB CSV and a 50 MB Parquet file, on a mid-range
laptop, and publish both numbers. If DuckDB-WASM's first load is under five seconds on the
connection the app is actually used on, it wins on capability; if not, sql.js ships first and
Parquet is a documented gap. **Neither number exists yet, and this design does not invent one.**

## What the app must do, and what it must refuse

1. **Open** CSV, TSV, JSON, SQLite and (if the engine allows) Parquet, by file picker or drag.
   A file that is too large to open says so with the size and the cap, rather than freezing.
2. **Query** in SQL, read-only by construction: `SELECT`/`WITH` and describing pragmas only, the
   same refusal list pico uses. A data bench that can `DROP` is a data bench that will.
3. **Show** the result as a grid, row-capped, with the column types it inferred and a way to
   correct them — an inference the user cannot override is a bug report waiting.
4. **Chart** one series or one group-by, drawn as SVG in the page, no CDN.
5. **Export** CSV and JSON always; PDF through **print-kit**, which exists and is tested.
6. **Never** upload, never phone home, never fetch a font. A bench pointed at patient data has
   to be checkable by reading its network log, and the log must be empty.

## Done when

- The engine measurement above is published, with the numbers.
- A 50 MB CSV opens, queries and charts in the browser with the network disabled.
- The read-only refusal list is tested, including `DROP`, `ATTACH` and `PRAGMA writable_schema`.
- The export path produces a PDF through print-kit and a CSV byte-identical to the source
  columns it came from.

## What this design does not decide

Whether the app is built at all (P2-06, owner decision), and whether it merges with the audit
tooling in `audit` or stays a separate bench. Both are product decisions, not design ones.
