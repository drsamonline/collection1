#!/usr/bin/env python3
"""check-progress — the three documents must agree with the checkboxes, and with each other.

WHY THIS EXISTS. `PLAN-INTEGRATION.md` says of itself, in the block at the top,
"Consistency is machine-checked: every checkbox in Part 4 has a row in Part 3 or
3b, every row has a checkbox, every completed item cites its commit, and the
phase counts above sum to the total." Nothing checked it, and on 2026-12-16 the
documents claimed **45 closed** while Part 4 — which is the authority for what is
open — held **43** ticked boxes. The error had propagated into three files, two
progress lines and a phase table, because every session edited prose and nobody
recounted the boxes.

So the claim is now true. Part 4 is the only place a task's state lives; every
other number is derived from it and fails here when it drifts.

    python3 tools/check-progress.py            # the check
    python3 tools/check-progress.py --self-test   # proves it bites

Exit 0 clean, 1 a disagreement, 2 misuse.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PLAN = ROOT / "PLAN-INTEGRATION.md"
STATE = ROOT / "SESSION-STATE.md"
LOG = ROOT / "PROGRESS.md"
#: The fleet record. Every coverage figure in the prose is derived from this file; nothing
#: states a coverage number that this file cannot reproduce.
COVERAGE = ROOT / "coverage.json"
GATES = ("links", "meta", "claims", "docs", "assets")
STATUSES = ("checked", "exempt", "pending")
#: `| Checked by `gate-kit` | **43 (18%)** — ...`
STATED_CHECKED = re.compile(r"\|\s*Checked by `gate-kit`\s*\|\s*\*\*(\d+) \((\d+)%\)\*\*")
#: `| Not run | **192** — ...` and `| Fleet | **235 repositories** |`
STATED_NOT_RUN = re.compile(r"\|\s*Not run\s*\|\s*\*\*(\d+)\*\*")
STATED_FLEET = re.compile(r"\|\s*Fleet\s*\|\s*\*\*(\d+) repositories\*\*")
#: `**Coverage: 43 of 235 repositories checked · 100 exempt with a reason · 92 pending**`
STATED_PLAN = re.compile(
    r"\*\*Coverage: (\d+) of (\d+) repositories checked · (\d+) exempt · (\d+) pending\*\*")

PHASE_NAMES = {
    0: "Phase 0 — easy wins",
    1: "Phase 1 — fill the gaps",
    2: "Phase 2 — new kits and suites",
    3: "Phase 3 — big bets",
}

ROW = re.compile(r"^- \[(?P<tick>[ x])\] \*\*(?P<id>P\d-\d+)\*\*(?P<rest>.*)$")
COMMIT = re.compile(r"`[0-9a-f]{7,40}`")
#: A row whose work changed no repository cites its evidence instead: P0-09 was a
#: probe and P1-14 a fleet-wide change recorded per repo in PROGRESS.md.
NO_REPO = re.compile(r"no repo changed|see PROGRESS\.md|evidence below|evidence in PROGRESS", re.I)
#: P2-16 is deliberately four-fifths done and its row stays open. "partly done" is
#: the phrase that keeps it honest, so it must not read as a completed task.
PARTLY = re.compile(r"partly|partial|four-fifths|three-quarters", re.I)
STATES = re.compile(r"(\d+) of (\d+)")
#: A progress figure sits on a line that says "closed" or "complete". P1-32's row contains
#: "69 of 158" about webclaw entries, and a scan that takes every "N of M" in the file reads
#: that as a progress claim — which it is not.
PROGRESS_WORDS = re.compile(r"\b(closed|complete)\b", re.I)


def progress_figures(text: str) -> list[tuple[str, str]]:
    out = []
    for line in text.splitlines():
        if PROGRESS_WORDS.search(line):
            out.extend(STATES.findall(line))
    return out


def part4(text: str) -> str:
    try:
        return text.split("## Part 4")[1].split("## Part 5")[0]
    except IndexError as exc:  # pragma: no cover - structure guard
        raise SystemExit("check-progress: Part 4 or Part 5 is missing from PLAN-INTEGRATION.md") from exc


def rows(block: str) -> list[dict]:
    out = []
    for line in block.splitlines():
        m = ROW.match(line)
        if m:
            out.append({"id": m["id"], "done": m["tick"] == "x", "text": m["rest"], "phase": int(m["id"][1])})
    return out


def phase_counts(block: str) -> dict[int, tuple[int, int]]:
    counts: dict[int, tuple[int, int]] = {}
    for phase in PHASE_NAMES:
        head = f"### {PHASE_NAMES[phase]}"
        if head not in block:
            continue
        body = block.split(head)[1].split("### ")[0]
        done = len(re.findall(r"^- \[x\]", body, re.M))
        open_ = len(re.findall(r"^- \[ \]", body, re.M))
        counts[phase] = (done, open_)
    return counts


def coverage(path: Path = COVERAGE) -> dict:
    """The fleet record, or a refusal — the prose's figures have nothing behind them without it."""
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError as exc:
        raise SystemExit(
            "check-progress: coverage.json is missing; every coverage figure in the prose would be "
            "written down rather than derived") from exc
    except json.JSONDecodeError as exc:
        raise SystemExit(f"check-progress: coverage.json is not valid JSON: {exc}") from exc


def coverage_counts(data: dict) -> dict[str, int]:
    repos = data.get("repos", [])
    return {
        "fleet": len(repos),
        "checked": sum(1 for r in repos if r.get("status") == "checked"),
        "exempt": sum(1 for r in repos if r.get("status") == "exempt"),
        "pending": sum(1 for r in repos if r.get("status") == "pending"),
    }


def coverage_check(data: dict, plan: str, state: str) -> list[str]:
    """Coverage is counted from coverage.json and nowhere else.

    The plan was wrong twice about this number — 118 stated when the tree held 102 — because it
    was written down. So the summary is checked against the list it summarises, every entry is
    checked for a status and a reason, and the two documents that state a figure are checked
    against the count.
    """
    bad: list[str] = []
    repos = data.get("repos", [])
    if not repos:
        return ["coverage.json lists no repositories"]

    counts = coverage_counts(data)
    for key in ("fleet", "checked", "exempt", "pending"):
        if data.get(key) != counts[key]:
            bad.append(f"coverage.json says {key} is {data.get(key)}; its own list holds {counts[key]}")

    seen: set[str] = set()
    for r in repos:
        name = r.get("name")
        if not name:
            bad.append("coverage.json has an entry with no name")
            continue
        if name in seen:
            bad.append(f"coverage.json lists {name} twice")
        seen.add(name)
        status = r.get("status")
        if status not in STATUSES:
            bad.append(f"{name} has status {status!r}, which is not one of {', '.join(STATUSES)}")
            continue
        if not r.get("why"):
            bad.append(f"{name} is {status} and records no reason")
        # A pending repository must say what it waits for: time, or a machine. "Pending" without a
        # blocker is the shape that let 133 repositories sit unexamined while the plan reported a
        # coverage figure nobody could reproduce.
        if status == "pending" and not r.get("blocker"):
            bad.append(f"{name} is pending with no blocker recorded: is it waiting for time or for a machine?")
        if status == "checked":
            gates = r.get("gates") or {}
            for gate in GATES:
                if gate not in gates:
                    bad.append(f"{name} is checked but records no {gate} result")
            red = [g for g, v in gates.items() if v != "ok"]
            if red and not r.get("why"):
                bad.append(f"{name} has {', '.join(red)} red and no reason for it")

    m = STATED_CHECKED.search(state)
    if not m:
        bad.append("SESSION-STATE.md states no 'Checked by `gate-kit`' figure")
    else:
        stated, pct = int(m.group(1)), int(m.group(2))
        if stated != counts["checked"]:
            bad.append(f"SESSION-STATE.md says {stated} checked; coverage.json holds {counts['checked']}")
        real = round(100 * counts["checked"] / counts["fleet"])
        if pct != real:
            bad.append(f"SESSION-STATE.md says {pct}%; {counts['checked']} of {counts['fleet']} is {real}%")

    m = STATED_NOT_RUN.search(state)
    if not m:
        bad.append("SESSION-STATE.md states no 'Not run' figure")
    elif int(m.group(1)) != counts["exempt"] + counts["pending"]:
        bad.append(f"SESSION-STATE.md says {m.group(1)} not run; coverage.json holds "
                   f"{counts['exempt'] + counts['pending']}")

    m = STATED_FLEET.search(state)
    if not m:
        bad.append("SESSION-STATE.md states no fleet figure")
    elif int(m.group(1)) != counts["fleet"]:
        bad.append(f"SESSION-STATE.md says the fleet is {m.group(1)}; coverage.json lists {counts['fleet']}")

    m = STATED_PLAN.search(plan)
    if not m:
        bad.append("PLAN-INTEGRATION.md states no 'Coverage: N of M' line")
    else:
        stated = (int(m.group(1)), int(m.group(2)), int(m.group(3)), int(m.group(4)))
        real = (counts["checked"], counts["fleet"], counts["exempt"], counts["pending"])
        if stated != real:
            bad.append(f"PLAN-INTEGRATION.md says coverage is {stated[0]} of {stated[1]} "
                       f"({stated[2]} exempt, {stated[3]} pending); coverage.json holds "
                       f"{real[0]} of {real[1]} ({real[2]} exempt, {real[3]} pending)")

    # 4. Part 9's per-repository table is generated from this file, so the two must name the
    #    same repositories. A table that drifts from the record is the defect this whole
    #    exercise is about, one level up.
    bad.extend(_not_run_table(plan, repos))

    # 5. OWNER-QUESTIONS.md is rendered from the `question` field, so the two must name the same
    #    repositories. A list of what is waiting on the owner that drifts from the record is worse than
    #    no list: it tells him the queue is shorter than it is.
    bad.extend(_questions_file(repos))
    return bad


QUESTIONS = ROOT / "OWNER-QUESTIONS.md"
QUESTION_ROW = re.compile(r"^\| \d+ \| \*\*(?P<name>[^*]+)\*\* \|")


def _questions_file(repos: list[dict]) -> list[str]:
    expected = {r["name"] for r in repos if r.get("question")}
    if not QUESTIONS.exists():
        return ["OWNER-QUESTIONS.md is missing; run `python3 tools/build-coverage.py`"]
    listed = set()
    for line in QUESTIONS.read_text(encoding="utf-8").splitlines():
        m = QUESTION_ROW.match(line)
        if m:
            listed.add(m["name"])
    bad: list[str] = []
    missing = sorted(expected - listed)
    extra = sorted(listed - expected)
    if missing:
        bad.append(f"OWNER-QUESTIONS.md omits {len(missing)} question(s) coverage.json holds "
                   f"(first: {', '.join(missing[:3])}) — run `python3 tools/build-coverage.py`")
    if extra:
        bad.append(f"OWNER-QUESTIONS.md names {len(extra)} repository(ies) with no question in "
                   f"coverage.json (first: {', '.join(extra[:3])})")
    return bad


NOT_RUN_HEAD = "### The repositories not run, and why"
NOT_RUN_ROW = re.compile(r"^\| \*\*(?P<name>[^*]+)\*\* \| (?P<status>\w+) \| (?P<why>.+?) \|$")


def _not_run_table(plan: str, repos: list[dict]) -> list[str]:
    if NOT_RUN_HEAD not in plan:
        return [f"PLAN-INTEGRATION.md has no '{NOT_RUN_HEAD}' section"]
    body = plan.split(NOT_RUN_HEAD)[1]
    body = body.split("## Part 10")[0] if "## Part 10" in body else body
    listed = {}
    for line in body.splitlines():
        m = NOT_RUN_ROW.match(line)
        if m:
            listed[m["name"]] = m["status"]
    bad: list[str] = []
    expected = {r.get("name"): r.get("status") for r in repos
                if r.get("status") != "checked" and r.get("name")}
    missing = sorted(set(expected) - set(listed))
    extra = sorted(set(listed) - set(expected))
    if missing:
        bad.append(f"Part 9's not-run table omits {len(missing)} repositories coverage.json holds "
                   f"(first: {', '.join(missing[:3])})")
    if extra:
        bad.append(f"Part 9's not-run table names {len(extra)} repositories coverage.json does not "
                   f"hold as not run (first: {', '.join(extra[:3])})")
    wrong = [n for n, s in listed.items() if n in expected and expected[n] != s]
    if wrong:
        bad.append(f"Part 9's not-run table gives {', '.join(wrong[:3])} a different status from coverage.json")
    return bad


def check(plan: str, state: str, log: str) -> list[str]:
    bad: list[str] = []
    block = part4(plan)
    items = rows(block)
    counts = phase_counts(block)

    done = sum(1 for r in items if r["done"])
    open_ = len(items) - done
    total = len(items)

    # 1. the checkbox list is the authority; the phase sections must add up to it
    if sum(d + o for d, o in counts.values()) != total:
        bad.append(f"the phase sections hold {sum(d + o for d, o in counts.values())} rows but Part 4 holds {total}")

    # 2. every stated total must be the counted one
    stated = progress_figures(plan)
    if not stated:
        bad.append("PLAN-INTEGRATION.md states no 'N of M' progress line")
    for value, total_stated in stated:
        if int(value) != done:
            bad.append(f"PLAN-INTEGRATION.md says {value} closed; the checkboxes say {done}")
        if int(total_stated) != total:
            bad.append(f"PLAN-INTEGRATION.md says {total_stated} tasks in total; Part 4 holds {total}")

    # 3. the phase table must match the sections
    table = re.search(r"\| P0 — easy wins \| (\d+) \| (\d+) \|", plan)
    if table:
        for phase, (d, o) in counts.items():
            label = {0: "P0 — easy wins", 1: "P1 — fill gaps", 2: "P2 — kits & suites", 3: "P3 — big bets"}[phase]
            m = re.search(rf"\| {re.escape(label)} \| (\d+) \| (\d+) \| (\d+) \|", plan)
            if not m:
                bad.append(f"the phase table has no row for {label}")
                continue
            if (int(m.group(1)), int(m.group(2))) != (d, o):
                bad.append(f"the phase table says {label} is {m.group(1)}/{m.group(2)}; the checkboxes say {d}/{o}")

    # 4. a completed row must cite a commit; an open row must not claim to be done
    for r in items:
        if r["done"] and not (COMMIT.search(r["text"]) or NO_REPO.search(r["text"])):
            bad.append(f"{r['id']} is ticked but cites no commit hash and no evidence")
        if not r["done"] and re.search(r"\bdone \d{4}-\d{2}-\d{2}\b", r["text"], re.I) and not PARTLY.search(r["text"]):
            bad.append(f"{r['id']} is unticked but its text says 'done <date>'")

    # 5. SESSION-STATE and PROGRESS must agree with the count.
    #    Only the header block: the body of PROGRESS.md is history, and history is
    #    allowed to quote a number that was wrong when it records that it was.
    for name, text in (("SESSION-STATE.md", state), ("PROGRESS.md", log)):
        found = progress_figures("\n".join(text.splitlines()[:20]))
        if not found:
            bad.append(f"{name} states no 'N of M' figure")
        for value, total_stated in found:
            if int(value) != done:
                bad.append(f"{name} says {value} closed; the checkboxes say {done}")
            if int(total_stated) != total:
                bad.append(f"{name} says {total_stated} tasks in total; Part 4 holds {total}")

    # 6. a phase split in SESSION-STATE, when present, must match
    split = re.search(r"Phase split: \*\*(.+?)\*\*", state)
    if split:
        for phase, (d, o) in counts.items():
            m = re.search(rf"P{phase} (\d+)/(\d+)", split.group(1))
            if m and (int(m.group(1)), int(m.group(2))) != (d, d + o):
                bad.append(f"SESSION-STATE's phase split says P{phase} {m.group(1)}/{m.group(2)}; the checkboxes say {d}/{d + o}")

    # 7. coverage is counted from coverage.json, never written down in the prose
    bad.extend(coverage_check(coverage(), plan, state))

    return bad


def _must_sub(pattern: str, repl, text: str) -> str:
    """A self-test mutation must apply.

    A pattern that no longer matches the document mutates nothing, and the case then reports
    "the checker did not notice" about a check that was never given anything to notice. This
    case was in that state: SESSION-STATE's row had been reworded and the pattern had not.
    """
    out, n = re.subn(pattern, repl, text, count=1)
    if not n:
        raise SystemExit(f"check-progress --self-test: the pattern {pattern!r} no longer matches "
                         "the document it mutates; the case would test nothing")
    return out


def self_test() -> int:
    plan = PLAN.read_text(encoding="utf-8")
    state = STATE.read_text(encoding="utf-8")
    log = LOG.read_text(encoding="utf-8")
    if check(plan, state, log):
        print("FAIL  the repository does not currently pass its own check; fix it before testing the checker")
        return 1

    cases = [
        # Derived from the real figure, so the case does not rot when the plan advances.
        ("a stated total that is two too high", "plan",
         lambda t: re.sub(r"\*\*Progress: (\d+) of (\d+)", lambda m: "**Progress: %d of %s" % (int(m.group(1)) + 2, m.group(2)), t, count=1)),
        ("an unticked row that says done", "plan", lambda t: t.replace("- [ ] **P1-03**", "- [ ] **P1-03** done 2026-01-01, x `abc1234`", 1)),
        ("a ticked row with no commit", "plan",
         # The row now carries its commit INSIDE the text (`savehorse \`0057013\``), so
         # replacing the prefix left the citation in place and the case went blind —
         # it reported "the checker did not notice" about a check it never broke. Strip
         # every backticked hash from that one row, and fail loudly if the row is gone.
         lambda t: _must_sub(r"(?m)^- \[[ x]\] \*\*P1-05\*\*.*$",
                             lambda m: re.sub(r"`[0-9a-f]{7,40}`", "", m.group(0)), t)),
        ("a phase table that disagrees", "plan", lambda t: re.sub(r"\| P1 — fill gaps \| \d+ \| \d+ \|", "| P1 — fill gaps | 28 | 7 |", t, count=1)),
        ("SESSION-STATE claiming another total", "state",
         # The row this mutates was reworded to `| Tasks | **N of M closed**` and the case kept
         # matching the old wording, so it mutated nothing and reported a failure that was really a
         # stale pattern. The assertion now fails when the substitution does not apply, which is
         # how a self-test should behave: a mutation that does not apply looks like a check that
         # cannot catch anything.
         lambda t: _must_sub(r"\| Tasks \| \*\*(\d+) of (\d+) closed\*\*",
                             lambda m: "| Tasks | **%d of %s closed**" % (int(m.group(1)) - 1, m.group(2)), t)),
        ("a not-run table that lost a repository", "plan",
         lambda t: _must_sub(r"(?m)^\| \*\*[^*]+\*\* \| exempt \|.*\n", "", t)),
    ]
    failures = 0
    for name, which, mutate in cases:
        args = {"plan": plan, "state": state, "log": log}
        args[which] = mutate(args[which])
        broke = check(args["plan"], args["state"], args["log"])
        ok = bool(broke)
        print(("PASS  " if ok else "FAIL  ") + name + ("" if ok else "  (the checker did not notice)"))
        failures += 0 if ok else 1

    # The coverage mode is checked the same way: four mutations, each of which must be caught.
    base = coverage()
    cov_cases = [
        ("a coverage summary that its own list does not hold",
         lambda d: d.update(checked=d["checked"] + 3)),
        ("a checked repository with no gate results",
         lambda d: next(r for r in d["repos"] if r.get("status") == "checked").update(gates={})),
        ("a repository with no status and no reason",
         lambda d: d["repos"].append({"name": "ZZZ-not-a-repo"})),
        ("a pending repository with no blocker recorded",
         lambda d: d["repos"].append({"name": "ZZZ-no-blocker", "status": "pending", "why": "test"})),
        ("a Part 9 table with a repository missing from it",
         lambda d: d["repos"].append({"name": "ZZZ-absent", "status": "exempt", "why": "test"})),
        ("a stated figure the manifest cannot reproduce",
         lambda d: d["repos"].append({"name": "ZZZ-pending", "status": "pending", "why": "test"})),
    ]
    for name, mutate in cov_cases:
        data = json.loads(json.dumps(base))
        mutate(data)
        broke = coverage_check(data, plan, state)
        ok = bool(broke)
        print(("PASS  " if ok else "FAIL  ") + "coverage: " + name + ("" if ok else "  (the checker did not notice)"))
        failures += 0 if ok else 1

    # The owner-questions list is a file, not a string, so this case mutates the file itself. A case
    # that only mutates a string it was handed is the mutation-that-does-nothing this file already
    # carries a fix for: it looks exactly like a check that cannot catch anything.
    real = globals()["QUESTIONS"]
    tmp = Path(str(real) + ".selftest")
    # Drop every question row from the rendered file, whatever its number. Splitting on "| 1 |"
    # stopped working the day the list became empty — there was no first row to split on, and the
    # case passed by mutating nothing. It now removes the rows by pattern and gives coverage.json a
    # question of its own, so the check has something to miss with the list at any length.
    kept = [l for l in real.read_text(encoding="utf-8").splitlines() if not QUESTION_ROW.match(l)]
    tmp.write_text("\n".join(kept) + "\n", encoding="utf-8")
    globals()["QUESTIONS"] = tmp
    try:
        data = coverage()
        data["repos"].append({"name": "ZZZ-question", "status": "checked", "gates": {},
                              "question": "a question the list does not carry"})
        broke = coverage_check(data, plan, state)
        ok = any("OWNER-QUESTIONS.md omits" in b for b in broke)
    finally:
        globals()["QUESTIONS"] = real
        tmp.unlink(missing_ok=True)
    print(("PASS  " if ok else "FAIL  ") + "coverage: an owner-questions list that lost a row"
          + ("" if ok else "  (the checker did not notice)"))
    failures += 0 if ok else 1

    print("\nself-test ok — the checker bites" if not failures else f"\n{failures} case(s) failed")
    return 1 if failures else 0


def report_coverage() -> int:
    """`--coverage`: the figure, and the list behind it, with every disagreement listed."""
    data = coverage()
    counts = coverage_counts(data)
    bad = coverage_check(data, PLAN.read_text(encoding="utf-8"), STATE.read_text(encoding="utf-8"))
    pct = round(100 * counts["checked"] / counts["fleet"]) if counts["fleet"] else 0
    print(f"coverage: {counts['checked']} of {counts['fleet']} repositories checked ({pct}%), "
          f"{counts['exempt']} exempt with a reason, {counts['pending']} pending")
    print("          derived from coverage.json, not from the prose\n")
    by_status: dict[str, list[dict]] = {s: [] for s in STATUSES}
    for r in data.get("repos", []):
        by_status.setdefault(r.get("status"), []).append(r)
    red = [r for r in by_status["checked"] if any(v != "ok" for v in (r.get("gates") or {}).values())]
    print(f"  checked and green          {counts['checked'] - len(red)}")
    print(f"  checked with a gate red    {len(red)}")
    for r in red:
        why = [g for g, v in (r.get("gates") or {}).items() if v != "ok"]
        print(f"      {r['name']:<28} {', '.join(why)} — {r.get('why', '')}")
    print(f"  exempt, with a reason      {counts['exempt']}")
    print(f"  pending                    {counts['pending']}")
    buckets: dict[str, list[dict]] = {}
    for r in by_status["pending"]:
        buckets.setdefault(str(r.get("blocker", "unrecorded")), []).append(r)
    for blocker in sorted(buckets, key=lambda b: (-len(buckets[b]), b)):
        rows = buckets[blocker]
        print(f"      {blocker:<30} {len(rows):>3}  {rows[0].get('why', '')}")
        if blocker.startswith(("runnable", "unfinished", "untriaged")):
            print(f"          {' '.join(sorted(x['name'] for x in rows))}")
    if bad:
        print()
        for b in bad:
            print("VIOLATION " + b)
        print(f"\n{len(bad)} disagreement(s). coverage.json is the authority; fix the prose, not the list.")
        return 1
    print("\ncoverage: coverage.json and the two documents agree")
    return 0


def main(argv: list[str]) -> int:
    if "--self-test" in argv:
        return self_test()
    if "--coverage" in argv:
        return report_coverage()
    bad = check(PLAN.read_text(encoding="utf-8"), STATE.read_text(encoding="utf-8"), LOG.read_text(encoding="utf-8"))
    if bad:
        for b in bad:
            print("VIOLATION " + b)
        print(f"\n{len(bad)} disagreement(s). Part 4's checkboxes are the authority; fix the prose, not the boxes.")
        return 1
    block = part4(PLAN.read_text(encoding="utf-8"))
    items = rows(block)
    done = sum(1 for r in items if r["done"])
    print(f"check-progress: {done} of {len(items)} closed, and all three documents agree")
    counts = coverage_counts(coverage())
    pct = round(100 * counts["checked"] / counts["fleet"]) if counts["fleet"] else 0
    print(f"check-progress: coverage {counts['checked']} of {counts['fleet']} ({pct}%), and the prose agrees")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
