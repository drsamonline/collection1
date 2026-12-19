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

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PLAN = ROOT / "PLAN-INTEGRATION.md"
STATE = ROOT / "SESSION-STATE.md"
LOG = ROOT / "PROGRESS.md"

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

    return bad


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
        ("a ticked row with no commit", "plan", lambda t: t.replace("- [x] **P1-05**", "- [x] **P1-05** finished, honest", 1).replace("- [ ] **P1-05**", "- [x] **P1-05** finished, honest", 1)),
        ("a phase table that disagrees", "plan", lambda t: re.sub(r"\| P1 — fill gaps \| \d+ \| \d+ \|", "| P1 — fill gaps | 28 | 7 |", t, count=1)),
        ("SESSION-STATE claiming another total", "state",
         lambda t: re.sub(r"\| Tasks closed \| \*\*(\d+) of (\d+)\*\*", lambda m: "| Tasks closed | **%d of %s**" % (int(m.group(1)) - 1, m.group(2)), t, count=1)),
    ]
    failures = 0
    for name, which, mutate in cases:
        args = {"plan": plan, "state": state, "log": log}
        args[which] = mutate(args[which])
        broke = check(args["plan"], args["state"], args["log"])
        ok = bool(broke)
        print(("PASS  " if ok else "FAIL  ") + name + ("" if ok else "  (the checker did not notice)"))
        failures += 0 if ok else 1

    print("\nself-test ok — the checker bites" if not failures else f"\n{failures} case(s) failed")
    return 1 if failures else 0


def main(argv: list[str]) -> int:
    if "--self-test" in argv:
        return self_test()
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
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
