# Test results — How to Make Madam Moiselle Perfume

- Entrypoint: `main.py` (kit: templates/judged-text v1.0, Builder
  skill skills/builder.md v1.0)
- Template deviations:
  - Python entrypoint (`main.py`) instead of the kit's `main.ts`
    scaffold; the bounty accepts either, and the structure (one
    entry-text constant, `OUTPUT_DIR` env var defaulting to
    `/output`, single file write, output root never removed) follows
    the kit.
  - No trailing newline: the gate counts characters (1–280), so
    `entry.txt` is exactly the 278-character recipe with nothing
    after it.
  - No `test_entry.mjs`: tests were run directly against `main.py`
    grader-style (below) instead of through the kit's Node harness.
  - Candidate rubric is the bounty-specific /12 from the brief
    (fidelity/followable/safety/vividness/economy), not the kit's
    one-liner O-2 rubric.
- Runtime: Python 3.12.3 locally, run as `python3 -P -s main.py`;
  code is stdlib-only (`os`, `pathlib`), no network/random/time, no
  version-specific syntax.
- Command: `OUTPUT_DIR=<temp-dir> python3 -P -s main.py`, run twice
  into two separate temp directories.
- Determinism: two runs byte-identical (`cmp` clean) — PASS
- Output: `entry.txt`, 278 chars / 278 bytes (gate 1–280), 1 line,
  no trailing newline, valid UTF-8, not only white space — PASS
- Output sha256:
  `3883da2913acff506c2f37bc5dc77d0e3a710e33babce41902f3c7f18d552011`
- Gate assertion in `main.py` (1 <= len <= 280, non-whitespace) runs
  before every write — PASS
- Candidate pool: 44 candidates in `CANDIDATES.md`, all <=280 chars
  (range 227–280, none invalid), all rubric-scored /12
  (35 at 12/12, 7 at 11/12, 2 at 10/12); provisional pick #1 scores
  12/12 at 278 chars with all 14 public notes labelled
  top/heart/base. Worker pairwise tournament + benchmark gate still
  to run over the pool.
- Placeholder grep (template markers and braces): none found in
  any repo file — PASS
- Absolute home/temp paths in repo files: none (only the `/output`
  protocol path) — PASS
- Grade-local / check / submit: not run by Builder (worker stage).
- Quality verdict: pending worker §23 tournament (provisional pick
  12/12 by Builder rubric).

## Fix round — combined candidate #45 (worker §23 tournament)

- Change: `ENTRY_TEXT` in `main.py` replaced verbatim with combined
  candidate #45 (labels+FCF-safety): #1 won the strict-judge and
  casual personas (top/heart/base labels = fidelity), #13 won the
  domain-expert persona (FCF bergamot + avoid-sun safety). Gate
  assertion (1–280 chars, non-whitespace) kept unchanged.
- Rubric: #45 scores 12/12 (fidelity 3/3, followable 3/3, safety
  2/2, vividness 2/2, economy 2/2), all 14 public notes present.
- Command: `OUTPUT_DIR` set to a fresh temp directory,
  `python3 -P -s main.py` (Python 3.12.3 locally), run twice into
  two separate temp directories; both runs exited 0.
- Determinism: two runs byte-identical (`cmp` clean) — PASS
- Output: `entry.txt`, 274 chars / 274 bytes (gate 1–280), 1 line,
  no trailing newline, valid UTF-8, not only white space, matches
  candidate #45 verbatim — PASS
- Output sha256:
  `d95284d1fe7bdb1a055f51353ae69bf6e0cff37fe869cdbc2cf28e236fe9efe4`
- Candidate pool: 45 candidates in `CANDIDATES.md`, all <=280 chars
  (range 227–280, none invalid), all rubric-scored /12
  (36 at 12/12, 7 at 11/12, 2 at 10/12); provisional pick updated
  to #45 at 274 chars.
- Template-marker grep and absolute home/temp path grep over the
  repo files (`CANDIDATES.md`, `LICENSE`, `README.md`,
  `TEST_RESULTS.md`, `main.py`): none found (only the `/output`
  protocol path in `main.py`/`TEST_RESULTS.md`) — PASS
- Grade-local / check / submit: not run in this fix round (worker
  stage).
