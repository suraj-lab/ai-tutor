---
topic: "Hive project — Queen.can_follow_steps"
lecture: "Rules 0–3 from [[Worksheet 00 the game]]; brief hint: use `can_step`, `is_one_hive`; [[43 Polymorphism]] (same method name on both piece classes)"
source: "Project brief: Queen.can_follow_steps"
format: "cut depth (project-2 Schedule): one case → skeleton → tests table"
---
# Worksheet 15 — Queen.can_follow_steps
Back to [[project-2]] · previous: [[Worksheet 14 is_one_hive]]
## 1. The contract in one line
```python
def can_follow_steps(self, S : Steps, B: Board) -> bool:
    '''checks if this queen can move from its current cell
    in the sequence of steps S on B
    respecting Rule0, Rule1, Rule2, and Rule3'''
```
`Steps = list[tuple[int,int]]`, and the brief says the sequence **does not include** the piece's starting cell.

**Plain words:** the move is legal when all four hold:
| check | rule | in plain words |
|---|---|---|
| a | Rule 3 | the list `S` has **exactly one** step (a queen never takes two) |
| b | Rule 0 + 1 | that one step is legal: `self.can_step(...)` (empty, touching another piece, neighbour cell, gap not blocked) |
| c | Rule 2 | after **lifting** this queen off the board, the pieces that remain are still one hive |
| d | — | `True` only if a, b and c all pass |

The brief's hint for both `can_follow_steps` methods is the same: **use `can_step` and `is_one_hive`**. No lecture shows this function — it is the two written functions called in order.
## 2. One case (the only question before the code)
Board `B4` — the queen `wq` at `(0,0)` with three pieces around it:

```
 S s .     ← y = 1     S at (-1,1), s at (0,1)
 . Q S     ← y = 0     Q at (0,0),  S at (1,0)
           x = -1  0  1
```
Move `S = [(-1, 0)]`, i.e. one step west.

- a: `len(S)` is 1 ✅
- b: `(-1,0)` is empty, `(-1,1)` touches it, the step is a neighbour (west), and only one of its two posts is occupied ✅
- c: lift `Q` → the other three `(-1,1)`, `(0,1)`, `(1,0)` still touch each other ✅
- d: all pass → **True**
## 3. Skeleton — fill the `?` in `hive.py`
```python
  def can_follow_steps(self, S : Steps, B: Board) -> bool:
    if len(S) != ?1:
      return False
    x, y = S[0]
    if not self.can_step(self.x, self.y, x, y, B):
      return False
    rest = [p for p in B if p != ?2]
    return is_one_hive(?3)
```
`x, y = S[0]` unpacks the only step into two names (tuple → two variables, [[08 Dictionaries, tuples and strings]]).
> [!note] Not from the lecture
> Lifting by building a new list `rest` (instead of `move_to`) is mine. `move_to` puts the piece back down somewhere else, which is not "after lifting".
## 4. Tests — the calls are picked, you fill "expected" and type them
`B1` is the brief's board (same one as in `test_is_one_hive`). `B4` is the board drawn in §2: `wq4 = Queen(0,0,True)`, `ws4a = Spider(-1,1,True)`, `ws4b = Spider(1,0,True)`, `bs4 = Spider(0,1,False)`.
| # | call | expected |
|---|---|---|
| 1 | `wq4.can_follow_steps([(-1,0)], B4)` | True — the §2 case, all four checks pass |
| 2 | `wq1.can_follow_steps([(0,-1)], B1)` | False — target `(-1,-1)` holds `ws1` (`can_step` fails) |
| 3 | `wq1.can_follow_steps([(-1,1)], B1)` | False — target `(-2,1)` touches nothing but `wq1` itself (`can_step` fails) |
| 4 | `wq4.can_follow_steps([(-1,0),(0,-1)], B4)` | False — 2 steps, `len(S) != 1` |
| 5 | `wq1.can_follow_steps([], B1)` | False — 0 steps, `len(S) != 1` |
## Done
- 20/12 evening: worksheet built (cut depth) and linked. Blanks answered: `?1 = 1` (Rule 3), `?2 = self` (the piece lifted), `?3 = rest` — all first try. Line-by-line explanation given on request. Function **not typed yet**; §4 expected values not filled.
- Next session (cut depth): function typed in `hive.py`. §4 expected values filled: row 1 True, rows 2–5 False. Slips: row 3 — `ws1` named as touching `(-2,1)` (only `wq1` does); rows 4–5 answered True (both hit `len(S) != 1` first). `test_can_follow_steps` not typed yet.
- Tests typed: `test_can_follow_steps` (B1 + B4 set up in the test, 5 asserts). `python -m pytest`: **12 passed** (21/12, tutor-run). Asked how `wq4` and `B1`'s pieces get defined — both given.


Rule 7 is in and verified. Next function: **`Queen.can_follow_steps`** — new worksheet, linked: open `Hive/Worksheet 15 can_follow_steps.md` in Obsidian.

**The contract (brief):** `Queen.can_follow_steps(S: Steps, B: Board) -> bool` — the queen can move from its cell following the steps `S`, respecting Rules 0, 1, 2 and 3. Brief hint: use `can_step` and `is_one_hive`.

**One case.** Board `B4`: `Q` at `(0,0)`, white spiders at `(-1,1)` and `(1,0)`, black spider at `(0,1)`. Move `S = [(-1,0)]` (one step west):

```
 S s .     ← y = 1     S (-1,1), s (0,1)
 . Q S     ← y = 0     Q (0,0),  S (1,0)
           x = -1  0  1
```

`len(S)` is 1; the step is legal by `can_step`; after lifting `Q`, the other three still touch each other → `True`.

**Skeleton** — fill the `?` and type it into `hive.py` (inside `class Queen`):

```python
  def can_follow_steps(self, S : Steps, B: Board) -> bool:
    if len(S) != ?1:
      return False
    x, y = S[0]
    if not self.can_step(self.x, self.y, x, y, B):
      return False
    rest = [p for p in B if p != ?2]
    return is_one_hive(?3)
```

**Question 1:** what goes in `?1` — what length must a queen's step list have (Rule 3)?

Skipped: tests table for this function is in §4 of the worksheet, expected values not filled yet. Risk: none.

---
---


Yes — `?1 = 1`: Rule 3 is exactly one step, so any other length returns `False` straight away.

Current skeleton:

```python
  def can_follow_steps(self, S : Steps, B: Board) -> bool:
    if len(S) != 1:
      return False
    x, y = S[0]
    if not self.can_step(self.x, self.y, x, y, B):
      return False
    rest = [p for p in B if p != ?2]
    return is_one_hive(?3)
```

`rest` is the board **after lifting** the queen — Rule 2 says the pieces that remain must still be one hive.

**Question 2:** what goes in `?2` — which piece must be filtered out of `B`?

Skipped: nothing. Risk: none.

---
---


Yes — `?2 = self` (the piece being lifted is `self`, and `!=` on pieces compares identity since `Piece` has no `__eq__`).

Last blank:

```python
    rest = [p for p in B if p != self]
    return is_one_hive(?3)
```

**Question 3:** what goes in `?3` — which list do you pass to `is_one_hive`?

Skipped: nothing. Risk: none.

---
---


Yes — `?3 = rest`. All three blanks done.

Full function to type into `hive.py`, inside `class Queen` (right below the `can_follow_steps` stub):

```python
  def can_follow_steps(self, S : Steps, B: Board) -> bool:
    if len(S) != 1:
      return False
    x, y = S[0]
    if not self.can_step(self.x, self.y, x, y, B):
      return False
    rest = [p for p in B if p != self]
    return is_one_hive(rest)
```

Then the tests, §4 of Worksheet 15 — calls picked, you fill `expected`:

| # | call | expected |
|---|---|---|
| 1 | `wq4.can_follow_steps([(-1,0)], B4)` | ? |
| 2 | `wq1.can_follow_steps([(0,-1)], B1)` | ? |
| 3 | `wq1.can_follow_steps([(-1,1)], B1)` | ? |
| 4 | `wq4.can_follow_steps([(-1,0),(0,-1)], B4)` | ? |
| 5 | `wq1.can_follow_steps([], B1)` | ? |

`B1` = the brief's board (`ws1(-1,-1,True)`, `wq1(-1,0,True)`, `ws2(0,0,True)`, `bs1(0,1,False)`, `bq1(1,1,False)`). `B4` = `wq4(0,0,True)`, `ws4a(-1,1,True)`, `ws4b(1,0,True)`, `bs4(0,1,False)`.

**Question:** type the function, save, then tell me when it's in — we'll do the 5 expected values next.

Skipped: didn't touch `hive.py`; tests not typed yet. Risk: `Queen` stub still raises/returns nothing if you run pytest before saving — no test calls it yet, so the 11 stay green.

---
---


Worksheet 15 §3 code, line by line — provenance in the last column:

| line | code | what it does | where from |
|---|---|---|---|
| 1 | `def can_follow_steps(self, S : Steps, B: Board) -> bool:` | a method on `Queen`; `self` is the queen being moved, `S` the steps list, `B` the board; answer is `True`/`False` | signatures from the brief; method on a class from [[37 Constructors and self]] |
| 2 | `if len(S) != 1:` | `len(S)` counts the steps. Rule 3 says a queen takes **exactly one** step, so anything but 1 is not a legal move | Rule 3, [[Worksheet 00 the game]]; `len`/`!=` from [[01 Simple data types]] |
| 3 | `  return False` | leave the function straight away with "not allowed". The first `return` that runs ends it | [[05 Functions]] |
| 4 | `x, y = S[0]` | `S[0]` is the one tuple in the list, e.g. `(-1, 0)`. Unpacking puts its two numbers into `x` and `y` | tuples, [[08 Dictionaries, tuples and strings]] |
| 5 | `if not self.can_step(self.x, self.y, x, y, B):` | ask your own `can_step`: may this piece go from where it is now (`self.x, self.y`) to `(x, y)` on this board? `not` flips the answer, so the `if` runs when the step is **refused** | Rules 0 and 1, [[Worksheet 09 can_step]] |
| 6 | `  return False` | refused by `can_step` → not a legal move | — |
| 7 | `rest = [p for p in B if p != self]` | Rule 2: build the board **after lifting** this queen — every piece in `B` except `self`. `!=` compares the pieces' identity: the same object is "itself" | Rule 2; list comprehension [[45 Functional programming and comprehensions]]; **the lift-by-new-list is mine, not from the brief** |
| 8 | `return is_one_hive(rest)` | are the remaining pieces still one connected group? That answer **is** the answer — no `if` or final `return True` needed | brief hint "use `is_one_hive`"; [[Worksheet 14 is_one_hive]] |

Two things worth noticing:
- **Rule 3 is checked before anything else** (line 2) because it is the cheapest test — a list of the wrong length can't be legal whatever the board looks like.
- **`move_to` is not used here.** `move_to` lifts *and puts the piece down*, but Rule 2 is about the board with the piece still in your hand (§3 note in the worksheet).

**Question:** ready to type it in and do the 5 expected values?

Skipped: no changes made. Risk: none.

---
---


Saved and pushed. Good night.

**Done this session (desktop, 20/12 evening)**
- `test_is_one_hive` typed — 5 expected values all right first try; `python -m pytest`: **11 passed** (I re-ran it).
- `read_board` rule 7 (`if not is_one_hive(B): raise IOError('not one hive')`) + test row 9 typed. Verified by turning rule 7 off: `test_read_board` fails at the row, so the test really covers rule 7.
- Worksheet 15 `Queen.can_follow_steps` built (cut depth) and linked: blanks `?1 = 1`, `?2 = self`, `?3 = rest` answered, line-by-line explanation given. **Function not typed yet.**

**Recorded**
- `00 Progress.md`: Hive "Next session" bullet updated + a 20/12 evening row in `## Session ratings`.
- `project-2.md`: Current state and resume line updated.
- Commit **`e2fc8ea`** pushed (5 files: Worksheet 13, 14, 15, `00 Progress.md`, `project-2.md`). The other modified files (worksheets 06, 07, 09, 05, 29, two practice papers) and untracked `.obsidian/`, `practice/29_*` were left alone.

**Resume (next session):** type `can_follow_steps` into `hive.py` (Worksheet 15 §3), then fill the 5 expected values in §4 and type `test_can_follow_steps`; then `Spider.can_follow_steps`.

Skipped: rule 8 of `read_board` (waits on `exists_white_move` / `get_black_move`). Risk: `hive.py` / `test_hive.py` have no git — the desktop's copies are now newer than the laptop's, so copy those two files over before working on `spaghetti` next time.

---
---


**Where we are: about two days behind the original plan, on the revised target.**

| Planned (re-plan 15/12, shifted 20/12) | Actual |
|---|---|
| Sun 13 – Wed 16: `rel2coords`, `coords2rel`, `is_surrounded`, `can_step`, `move_to`, `conf2str`, `save_board` | ✅ all done |
| Thu 17: `read_board` + `is_one_hive` | 🟡 `read_board` rules 1–7 of 8, `is_one_hive` + tests — finished **20/12**, not 17th |
| Sat 19: `Queen.can_follow_steps`, `Queen.generate_move`, `Spider.can_follow_steps` | 🟡 worksheet 15 built, blanks answered, not typed |
| Sun 20: `Spider.generate_move`, `exists_white_move`, `get_black_move`, `endgame` | ❌ not started |
| Mon 21: `main` + all scenarios + final commit | ❌ |

**Function list (18 items):** 12 done, 1 in progress (`Queen.can_follow_steps`), 1 partial (`read_board` — only rule 8 left), 4 not started.

**What's left**
- `Queen.can_follow_steps` (type it + its 5 tests) and `Spider.can_follow_steps` — same method, different Rule 3/4.
- `Queen.generate_move`, `Spider.generate_move` (the brief calls the spider one the hard part).
- `exists_white_move`, `get_black_move`, `endgame`, `main`.
- `read_board` rule 8 (needs the two move functions).
- 7 more test blocks at the brief's "5 tests per function".

**Verdict:** the original "finish by Mon 21" is gone; the 20/12 decision moved the target to **Wed 23 / Thu 24**, with the 3 Jan due date and revision from 22 Dec untouched. Against that: three evenings (Mon 21, Tue 22, Wed 23) for the 6 remaining rows, ~2 per evening at the cut-depth pace. Tight but doable — the risk is `Spider.generate_move` taking a full session by itself, which would push the finish to Thu 24.

Skipped: no estimate of hours, just session counts. Risk: `hive.py` and `test_hive.py` still aren't in git, so progress lives on this desktop only until you copy them to the laptop.

---
---


Estimated from the lines your own functions came out at (e.g. `can_step` 20, `is_one_hive` 13, `read_board` 32) — these are my guesses, nothing in the brief says.

| Next function | Est. lines in `hive.py` | Why that size | Est. session time |
|---|---|---|---|
| `Spider.can_follow_steps` | ~15–18 | loop over `S`, `can_step` on each, cells all different and never the start cell (Rule 4), then `is_one_hive` (Rule 2) — Queen's was 8 | 30–45 min |
| `Queen.generate_move` | ~6–8 | one loop over the 6 neighbours, ask `can_follow_steps`, return `[step]` or `None` | 15–25 min |
| `Spider.generate_move` | ~25–35 | the brief's 1-step → 2-step → 3-step expansion (6 → 36 → 216 paths), then pick one the spider can follow | 45–75 min (the hard one) |
| `exists_white_move` | ~6–8 | loop white pieces, call `generate_move`, first non-`None` wins | 15–25 min |
| `get_black_move` | ~8–10 | same for black pieces, return `(piece, steps)` or `None` | 15–25 min |
| `endgame` | ~10–15 | three helpers called, return `(bool, str)` | 20–30 min |
| `main` | ~35–45 | file prompt, move loop, QUIT/PASS, `try`/`except` | 45–60 min |

**Code:** ~110–140 new lines in `hive.py`.
**Tests:** another ~120–150 lines in `test_hive.py` (7 blocks × 5 asserts).
**Time:** roughly 3–4 short evenings total at the cut-depth pace, with `Spider.generate_move` able to eat a whole one.

Skipped: exact timings from past sessions (I can't time them). Risk: if `Spider.generate_move` needs a paper trace of the path expansion, add one evening.

---
---


Recorded in `project-2.md` and pushed (`0708386`): target **finish before Wed 23**, Mon 21 and Tue 22 as the two working evenings, Wed 23 the buffer.

Next session starts at Worksheet 15 — type `can_follow_steps` (the code is already in §3), then its 5 expected values.

Skipped: nothing else committed; the 7 pre-existing uncommitted notes still untouched. Risk: Tue 22 is ~3 h of work at the cut-depth pace, and `Spider.generate_move` is the one item that can overrun.

---
---


Recorded (`c8b7b3d`):

- **Mon 21 — very long evening:** `Queen.can_follow_steps` (type + 5 tests), `Spider.can_follow_steps` + tests, `Queen.generate_move` + tests, `Spider.generate_move` + tests.
- **Tue 22 — shorter:** `exists_white_move`, `get_black_move`, `endgame`, `main`, then run every scenario.
- **Wed 23:** buffer.

Skipped: nothing else changed. Risk: four functions with tests in one evening is the most packed session so far — if `Spider.generate_move` overruns, it can slide to Tue because Tue still has slack.

---
---


Laptop `spaghetti` is now at the same state as the desktop.

**Notes (`C:\Users\suraj\ai-tutor`)**
- Was on `f6876c7`, now fast-forwarded to **`c8b7b3d`** — same `HEAD` as the desktop. Sent the 3 missing commits as a local git bundle (9.8 KB) because the laptop can't fetch GitHub non-interactively; bundle and temp scripts deleted afterwards.
- Worksheet 15 appears; Worksheet 13, 14, `00 Progress.md`, `project-2.md` updated. Verified Worksheet 14 matches the desktop byte-for-byte after stripping CRLF (Windows line endings differ, expected).
- **One thing I changed on the laptop:** Worksheet 14 had 40 uncommitted lines from your laptop session's closing chat, which would have blocked the merge. I saved that version to `C:\Users\suraj\Documents\ws14-laptop-append-2026-12-20.md` before resetting the file to `HEAD`, so nothing is lost.
- The 15 modified notes there (CRLF noise, plus Worksheet 03's 18 lines from 11/12) were left alone, as before.

**Hive code (`C:\Users\suraj\Documents\project-ii`)**
- `hive.py` and `test_hive.py` copied from the desktop; SHA256 matches both ends (`50d57a60…`, `efeb1f42…`). Old copies kept as `hive.py.bak-2026-12-20`, `test_hive.py.bak-2026-12-20`.
- `python -m pytest` on the laptop: **11 passed**.

Skipped: the desktop's uncommitted local notes (worksheets 06, 07, 09, 05, 29, two practice papers, `.obsidian/`, `practice/29_*`) are still desktop-only — never committed, so they weren't sent. Risk: if you work on the laptop, those edits aren't there; nothing in git is missing.

---
---


Worksheet 15 is linked — open `Hive/Worksheet 15 can_follow_steps.md` in Obsidian.

**Where we are:** `Queen.can_follow_steps` is typed in `hive.py` (lines 153–160) and `pytest` still shows 11 passed. Its tests aren't in `test_hive.py` yet.

**§4 — the tests.** Board `B1` for reference: `wq1` at `(-1,0)` (white queen), `ws1` at `(-1,-1)`, `ws2` at `(0,0)`, `bs1` at `(0,1)`, `bq1` at `(1,1)`. Board `B4`: `wq4` at `(0,0)`, `ws4a` at `(-1,1)`, `ws4b` at `(1,0)`, `bs4` at `(0,1)`.

| #   | call                                        | expected                     |
| --- | ------------------------------------------- | ---------------------------- |
| 1   | `wq4.can_follow_steps([(-1,0)], B4)`        | True (the worked case in §2) |
| 2   | `wq1.can_follow_steps([(0,-1)], B1)`        | False                        |
| 3   | `wq1.can_follow_steps([(-1,1)], B1)`        | ?                            |
| 4   | `wq4.can_follow_steps([(-1,0),(0,-1)], B4)` | ?                            |
| 5   | `wq1.can_follow_steps([], B1)`              | ?                            |

**Question 1 — row 2:** `wq1` is at `(-1,0)` and the step is `(0,-1)`, so the target cell is `(-1,-1)`. Look up what sits at `(-1,-1)` on `B1`: what does `can_follow_steps` return, True or False?

Note: `ai-tutor` still has 7 notes with uncommitted changes from before (`Worksheet 05 functions`, `Worksheet 29`, Hive 06/07/09/15, two AFDS practice papers) plus `.obsidian/` and `practice/29_*`. I'll leave them alone unless you tell me to commit them.

Skipped: I didn't type anything into `test_hive.py`. Risk: none — worst case a wrong expected value gets caught when you run `pytest`.

---
---


Right — row 2 is **False**: `(-1,-1)` holds `ws1`, so the target cell is occupied (`can_step` rejects it).

**Question 2 — row 3:** `wq1` at `(-1,0)`, step `(-1,1)` → target cell `(-2,1)`. List the six neighbours of `(-2,1)`: which of them holds a piece on `B1` that is **not** the queen itself?

(`B1`: `ws1` `(-1,-1)`, `ws2` `(0,0)`, `bs1` `(0,1)`, `bq1` `(1,1)`, `wq1` `(-1,0)`.)

---
---


Not `ws1` — `ws1` sits at `(-1,-1)`, which is two rows away from `(-2,1)`. The six cells that touch `(-2,1)` are:

```
(-3,2)  (-2,2)  (-1,2)     all empty
(-3,1) [-2,1]   (-1,1)     all empty
(-3,0)  (-2,0)  (-1,0)     (-1,0) = wq1 (the queen itself)
```

So the only occupied neighbour of the target is the queen's own square, and `can_step` ignores `self` — `touching` stays False, so row 3 is **False** (it fails at `can_step`, never reaching `is_one_hive`).

**Question 3 — rows 4 and 5:** `wq4.can_follow_steps([(-1,0),(0,-1)], B4)` and `wq1.can_follow_steps([], B1)`. What does each return?

---
---


Both are **False**. Rows 4 and 5 never reach `can_step` — the first line of the function catches them:

```python
if len(S) != 1:
    return False
```

Row 4's list has 2 steps, row 5's has 0; a queen's list is exactly one step (Rule 3).

**§4 filled in:**

| # | call | expected |
|---|---|---|
| 1 | `wq4.can_follow_steps([(-1,0)], B4)` | True |
| 2 | `wq1.can_follow_steps([(0,-1)], B1)` | False |
| 3 | `wq1.can_follow_steps([(-1,1)], B1)` | False |
| 4 | `wq4.can_follow_steps([(-1,0),(0,-1)], B4)` | False |
| 5 | `wq1.can_follow_steps([], B1)` | False |

**Next:** type `test_can_follow_steps` into `test_hive.py` with those 5 asserts — set up `B4` (`wq4`, `ws4a`, `ws4b`, `bs4`) and `B1` the same way as in `test_is_one_hive`, then run `python -m pytest`. Tell me when it's in and I'll check the file.

The worksheet is updated in Obsidian (I left the appended chat rows alone).

Skipped: I didn't write the test function. Risk: none — pytest will flag any expected value that disagrees with the code.

---
---


Yes — rows 2 and 3 fail at `can_step`, rows 4 and 5 at `len(S) != 1`, and only row 1 gets as far as `is_one_hive`.

Go ahead and type `test_can_follow_steps` into `test_hive.py` (boards `B4` and `B1`, the 5 asserts above), run `python -m pytest`, and tell me when it's done.

Skipped: nothing new. Risk: none.

---
---


Yes — `B4` isn't in the test file yet. Add these lines at the top of `test_can_follow_steps`:

```python
wq4 = Queen(0,0,True)
ws4a = Spider(-1,1,True)
ws4b = Spider(1,0,True)
bs4 = Spider(0,1,False)
B4 = [wq4, ws4a, ws4b, bs4]
```

`wq4` is the white queen at `(0,0)`, and it's the piece `wq4.can_follow_steps(...)` is called on. Same pattern as `B1` in `test_is_one_hive`.

Skipped: nothing. Risk: none.

---
---


Right — `B1`'s pieces go in the same test:

```python
ws1 = Spider(-1,-1,True)
wq1 = Queen(-1,0,True)
ws2 = Spider(0,0,True)
bs1 = Spider(0,1,False)
bq1 = Queen(1,1,False)
B1 = [ws1, bq1, ws2, bs1, wq1]
```

That's the same `B1` as in `test_is_one_hive`. Then the five asserts go below both boards.

Skipped: nothing. Risk: none.

---
---


All green: `python -m pytest` → **12 passed**. Worksheet 15 is updated.

**Line by line**

| line | what it does |
|---|---|
| `ws1 = Spider(-1,-1,True)` | white spider at `(-1,-1)`; the `True` is `side` (white) |
| `wq1 = Queen(-1,0,True)` | white queen at `(-1,0)` — the piece rows 2, 3 and 5 call the method on |
| `ws2 = Spider(0,0,True)` | white spider at `(0,0)` |
| `bs1 = Spider(0,1,False)` | black spider at `(0,1)`; `False` = black |
| `bq1 = Queen(1,1,False)` | black queen at `(1,1)` |
| `B1 = [ws1, bq1, ws2, bs1, wq1]` | the board is a list of those pieces; order doesn't matter, `piece_at` scans by coordinates |
| `wq4 = Queen(0,0,True)` | white queen at `(0,0)` — the piece rows 1 and 4 call |
| `ws4a = Spider(-1,1,True)` / `ws4b = Spider(1,0,True)` | the two white spiders on `B4` |
| `bs4 = Spider(0,1,False)` | black spider at `(0,1)` |
| `B4 = [wq4, ws4a, ws4b, bs4]` | `B4` as a list |
| `assert wq4.can_follow_steps([(-1,0)], B4) == True` | one west step; all four checks pass → True |
| `assert wq1.can_follow_steps([(0,-1)], B1) == False` | target `(-1,-1)` holds `ws1` → `can_step` fails → False |
| `assert wq1.can_follow_steps([(-1,1)], B1) == False` | target `(-2,1)` touches only `wq1` itself → `can_step` fails → False |
| `assert wq4.can_follow_steps([(-1,0),(0,-1)], B4) == False` | 2 steps → `len(S) != 1` → False straight away |
| `assert wq1.can_follow_steps([], B1) == False` | 0 steps → same `len(S) != 1` → False |

Each `assert` calls the method with that board, compares the returned bool to the expected one, and pytest reports the exact line if it ever disagrees.

**Next on the plan:** `Spider.can_follow_steps` — same method name, different rule (Rule 4: exactly 3 steps). Say the word and I'll build its worksheet with the skeleton.

Skipped: no new tests written by me. Risk: none.

---
---
