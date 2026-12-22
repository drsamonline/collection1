#!/usr/bin/env python3
"""build-coverage — render the derived artefacts from coverage.json, and refuse to let them drift.

WHY THIS EXISTS. `coverage.json` is the only place a repository's status, blocker and open question
live. Two files are rendered from it and nothing else:

  OWNER-QUESTIONS.md   one row per decision waiting on the owner
  (the coverage figures in SESSION-STATE.md and PLAN-INTEGRATION.md, which
   tools/check-progress.py verifies against this file)

The first version of these documents was written by hand. It was wrong inside two hours — five
repositories that had been run and pushed were still marked pending, and four commits were unrecorded
— because a `str.replace` that no longer matched did nothing and said nothing. So the numbers are
recomputed here from the list they describe, and a disagreement is an error rather than a silent pass.

    python3 tools/build-coverage.py            # verify the summary, then render
    python3 tools/build-coverage.py --check     # verify only, change nothing

Exit 0 clean, 1 a disagreement, 2 the file cannot be read.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
COVERAGE = ROOT / "coverage.json"
QUESTIONS = ROOT / "OWNER-QUESTIONS.md"

STATUSES = ("checked", "exempt", "pending")
GATES = ("links", "meta", "claims", "docs", "assets")


def load() -> dict:
    try:
        return json.loads(COVERAGE.read_text(encoding="utf-8"))
    except FileNotFoundError:
        raise SystemExit("build-coverage: coverage.json is missing")
    except json.JSONDecodeError as exc:
        raise SystemExit(f"build-coverage: coverage.json is not valid JSON: {exc}")


def counted(data: dict) -> dict[str, int]:
    repos = data.get("repos", [])
    pending = [r for r in repos if r.get("status") == "pending"]
    blocked = [r for r in pending if str(r.get("blocker", "")).startswith("toolchain")]
    return {
        "fleet": len(repos),
        "checked": sum(1 for r in repos if r.get("status") == "checked"),
        "checked_all_green": sum(1 for r in repos if r.get("status") == "checked"
                                 and all(v == "ok" for v in (r.get("gates") or {}).values())),
        "exempt": sum(1 for r in repos if r.get("status") == "exempt"),
        "pending": len(pending),
        "pending_blocked": len(blocked),
        "pending_runnable": len(pending) - len(blocked),
        "owner_questions": sum(1 for r in repos if r.get("question")),
        "ci_adopted": sum(1 for r in repos if r.get("ci_gate")),
    }


def verify(data: dict) -> list[str]:
    """The summary must be the count of the list it summarises, and every entry must be well formed."""
    bad: list[str] = []
    real = counted(data)
    for key, value in real.items():
        if data.get(key) != value:
            bad.append(f"coverage.json says {key} is {data.get(key)}; its own list holds {value}")

    seen: set[str] = set()
    for r in data.get("repos", []):
        name = r.get("name")
        if not name:
            bad.append("an entry has no name")
            continue
        if name in seen:
            bad.append(f"{name} is listed twice")
        seen.add(name)
        status = r.get("status")
        if status not in STATUSES:
            bad.append(f"{name} has status {status!r}")
            continue
        if not r.get("why"):
            bad.append(f"{name} is {status} and records no reason")
        if status == "pending" and not r.get("blocker"):
            bad.append(f"{name} is pending with no blocker: time, or a machine?")
        if status == "checked":
            gates = r.get("gates") or {}
            for gate in GATES:
                if gate not in gates:
                    bad.append(f"{name} is checked but records no {gate} result")
            if any(v != "ok" for v in gates.values()) and not r.get("why"):
                bad.append(f"{name} has a gate red and no reason for it")
    return bad


def render(data: dict) -> str:
    rows = sorted([r for r in data["repos"] if r.get("question")], key=lambda r: r["name"].lower())
    out = ["# Questions waiting on the owner", "",
           f"**{len(rows)} open.** Rendered from [`coverage.json`](coverage.json) by "
           "`python3 tools/build-coverage.py`.",
           "",
           "The `question` field on a repository is the only place a question lives; "
           "`tools/check-progress.py` fails when this file and that field disagree. **To answer one, "
           "edit the field or remove it, then re-run the generator** — do not edit this table, because "
           "the next run overwrites it and the answer would be lost.", "",
           "| # | Repository | Question | Coverage status | Gate still red |",
           "|---|---|---|---|---|"]
    for i, r in enumerate(rows, 1):
        gates = r.get("gates") or {}
        red = ", ".join(g for g, v in gates.items() if v != "ok") or "—"
        out.append("| %d | **%s** | %s | %s | %s |" % (i, r["name"], r["question"], r["status"], red))
    out += ["",
            "**A question is not a failure.** Each one is a decision this sweep could not make on the",
            "owner's behalf — a licence only he can name, a number only he knows, a build layout only he",
            "can confirm. Every repository that carries one has had everything else fixed: the asset",
            "manifest, the runner, the count, the licence line. The gate that stays red is the one the",
            "answer unblocks.", ""]
    return "\n".join(out)


def main(argv: list[str]) -> int:
    data = load()
    bad = verify(data)
    if bad:
        for b in bad:
            print("VIOLATION " + b)
        print(f"\n{len(bad)} disagreement(s). coverage.json is the authority; fix the list, not the summary.")
        return 1
    real = counted(data)
    print(f"build-coverage: {real['fleet']} repositories, {real['checked']} checked "
          f"({real['checked_all_green']} all green), {real['exempt']} exempt, "
          f"{real['pending']} pending ({real['pending_runnable']} runnable, "
          f"{real['pending_blocked']} blocked), {real['owner_questions']} questions, "
          f"{real['ci_adopted']} running the checks in CI")
    if "--check" in argv:
        return 0
    QUESTIONS.write_text(render(data), encoding="utf-8")
    print(f"build-coverage: rendered {QUESTIONS.name}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
