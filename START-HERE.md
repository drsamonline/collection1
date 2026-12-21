# Start here — the prompt for a new session

Paste the block below as the first message of a new conversation.

---

You are continuing an integration plan for the `drsamonline` repository fleet. Work from the
documents in the repository `drsamonline/collection1` — clone it first:

```
git clone https://github.com/drsamonline/collection1.git
```

**Read, in this order:**

1. `SESSION-STATE.md` — where things stand, the five decisions waiting on me, and the rules.
2. `PLAN-INTEGRATION.md` **Part 4** — the checklist, which is the authority for what is open.
3. `PLAN-INTEGRATION.md` **Part 10** — the re-plan: thirteen items ordered by severity over ease.
4. `PROGRESS.md` — what was done, with commit hashes and the evidence.

**Then work R1, the coverage sweep**, which Part 10 marks as the highest-severity item:

- The fleet is **235 repositories**; **102 have been run through `gate-kit`'s five checks**; **133
  have not**. Start with the ones that have an `.html` file, a `README.md` and a test suite.
- Clone in batches of six. For each: run `node <gate-kit>/gate-kit.js links meta claims docs assets`,
  then fix what it finds. The standard fix set is in `PROGRESS.md` and repeats constantly: a
  `package.json` behind `VERSION`, a README count behind the suite, assets undeclared, shields.io
  badges on an offline-first page, a `docs/play/` copy whose relative links point at the repository
  root, a licence mentioned only inside an image URL.
- **Verify the premise before building.** Nine of the earlier tasks turned out to be already done,
  half done, or a different task entirely. Run the command and read the output before claiming
  anything.
- **Write the finding back into the repository that made the claim**, then tick the box in Part 4,
  add a `PROGRESS.md` entry with the commit hash, and push.
- When a suite cannot run here (Rust with no `cargo`, C# with no `dotnet`, Pester with no `pwsh`,
  TypeScript with no runner, or no suite at all), **leave `claims` red and say why in the commit**.
  A blocked red beats a false green.
- Add a **coverage mode** to `tools/check-progress.py` so the checked-count is derived from the trees
  that were actually run, not written down by hand — this plan has already overstated it twice.

**My standing instructions, which do not change:**

- Report status as **tables only**.
- **Push work to the repositories, not into the chat.** No archives, no files in the chat.
- **Before creating any new repository**, ask me to create it and send the link — this token cannot
  create repositories.
- Commit messages containing backticks: use `git commit -F <file>`, the shell eats them.
- Do not delete anything of mine to make a check go green. Record the question instead.

**Five things are waiting on me** — ask for them early, then carry on with what does not need them:
which `LICENSE` and which TypeScript runner for `drsohil-site`; what shipped in 4.2.0 and 4.3.0 for
`All4ONE`; whether the root `remedies/` in `open-materia-medica` is a leftover or the source of a
build; what the three undeclared assets in `book-kit` are and under what licence; and an admin token
for `keygen`'s branch protection.
