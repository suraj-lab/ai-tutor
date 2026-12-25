---
topic: Principles of Programming (BUCI063H7), Codio project 2 — Hive
lecture: "Course-wide: recordings 01–48 (notes in this folder). Project-specific weight on 25, 28–32, 36–44."
source: "Project brief.docx and hive.py skeleton in C:/Users/suraj/Documents/project-ii"
---
# Codio: Hive (project 2)

**The question:** how do I build the required Hive game myself, using only the Python I've been taught in this module?

**My answer:** one function at a time, in dependency order. For each one: read its contract in the brief, work a concrete board by hand, write my own tests first (TDD, [[31 Unit tests and test driven development]]), then write the function.

> [!tip] The one idea
> The board is just a **list of Piece objects**. Every rule (adjacent, gap, one hive, surrounded) is a question about which `(x, y)` cells are occupied in that list.

> [!warning] Rules from the brief that decide the mark
> - Working in **VS Code** is fine: the lecturer confirmed it. Code pasted from anywhere else still needs a citation.
> - The AI-generated-code policy applies. The tutor explains and checks. **You write every line of `hive.py` and `test_hive.py`.**
> - Function/class names, argument types and return types are **mandatory**. Keep `if __name__ == '__main__': main()` at the bottom.
> - The program must **never crash** on any input (nonsense moves, missing files, bad files).
> - Required functions must pass tests **without global or class-wide variables** set up.
> - Not auto-marked. Marked by reading and running `hive.py` + `test_hive.py`. Earlier versions are reviewed too, so commit history counts.

## Marking

| Category | Weight | What it checks |
|---|---|---|
| Requirements | 40% | The program responds correctly to every use scenario (prompts, QUIT, PASS, illegal moves, endgame) |
| Specification | 35% | Every required class/function is present, correct, with the right types |
| Validation | 25% | `test_hive.py`: **at least 5 tests per function/method**, separate tests for `Queen` and `Spider` versions, all passing, varied scenarios |

Exempt from testing: constructors, `save_board`, `main`.

## The game in plain words

- **Board:** an endless honeycomb. Each cell has 6 neighbours: north-west, west, south-west, south-east, east, north-east.
- **Coordinates:** `(x, y)`. The brief gives two directions outright: `(x+1, y)` is **east**, `(x, y+1)` is **north-east**. You'll work out the other four (worksheet 00).
- **Pieces:** `Q`/`q` = White/Black queen (exactly one each). `S`/`s` = White/Black spiders (any number). No new pieces are added. You only move the ones already on the board.
- **A move:** lift one piece, take one or more steps, put it down.
- **You** play White by typing moves. **The computer** plays Black.

| Rule | In plain words |
|---|---|
| Rule 0 | Each step lands on an **empty** cell that touches **some other piece** |
| Rule 1 (freedom to move) | The piece must physically **fit through the gap**. If both cells on either side of the gap are occupied, it can't pass |
| Rule 2 (one hive) | After lifting, the remaining pieces must still be **one connected group** |
| Rule 3 | Queen: exactly **1 step** |
| Rule 4 | Spider: exactly **3 steps**, all different cells, never back on its start cell, each step next to the last |

**End of game:** one queen surrounded on all 6 sides → that side loses. Both queens surrounded → draw. Neither side can move → draw.

**Move notation (brief's own examples):** `q1 S1\` = the black queen moves to the cell south-east of White spider 1. `s1 \s2 s2/ S2/` = Black spider 1 moves north-west of s2, then north-east of s2, then north-east of S2. Spiders are numbered bottom row first, left to right.

## Functions and the lectures behind them

Order follows the "Hints: use …" lines in the brief: each function only uses ones above it.

| # | Function | Returns | Lecture methods it draws on |
|---|---|---|---|
| 1 | `Piece.__init__`, `Queen.__init__`, `Spider.__init__` | — | [[37 Constructors and self]]; `super().__init__(...)` from [[42 Inheritance]] (00:08:35) |
| 2 | `piece_at` | `Piece` or `None` | loops [[04 Loops]]; `None` as "no value" [[44 Extra features of classes]] (00:08:05) |
| 3 | `get_piece` (`'s2'` → piece) | `Piece` or `None` | strings/indexing [[08 Dictionaries, tuples and strings]]; type conversion [[01 Simple data types]] |
| 4 | `piece2repr` (piece → `'s2'`) | `str` | the same numbering rule run in reverse |
| 5 | `rel2coords` (`'\S2'` → `(x, y)`) | tuple or `None` | string slicing [[07 Lists and sets]]; uses `get_piece` |
| 6 | `coords2rel` | `str` | uses `piece_at`, `piece2repr` |
| 7 | `is_one_hive` | `bool` | sets [[07 Lists and sets]]; the brief's "grow the reachable collection until nothing new is added" hint |
| 8 | `Piece.can_step` | `bool` | Rules 0 and 1; conditions [[03 Conditions]] |
| 9 | `Piece.move_to` | new `Board` | **must leave `B` unchanged**: [[25 Aliasing, copy and deep copy]], [[26 Functions and memory]] |
| 10 | `Queen.is_surrounded` | `bool` | neighbours + `piece_at` |
| 11 | `Queen.can_follow_steps` / `Spider.can_follow_steps` | `bool` | Rules 0–4; same method name, different classes: [[43 Polymorphism]] |
| 12 | `Queen.generate_move` / `Spider.generate_move` | `Steps` or `None` | spider: the brief's "1-step paths → 2-step → 3-step" hint; [[45 Functional programming and comprehensions]] may tidy it |
| 13 | `read_board` | `Board`, or **raises `IOError`** | [[28 Files]]; `raise` from [[29 Modules and exceptions]] |
| 14 | `save_board` | `None` | [[28 Files]] (writing, closing) |
| 15 | `conf2str` | `str` | loops, f-strings/formatting [[28 Files]] (00:18:46) |
| 16 | `exists_white_move`, `get_black_move` | `bool` / tuple or `None` | polymorphism: call `generate_move` on any piece without checking its type |
| 17 | `endgame` | `(bool, str)` | tuples [[08 Dictionaries, tuples and strings]] |
| 18 | `main` | — | input loops [[04 Loops]]; `try`/`except` so nothing crashes [[29 Modules and exceptions]] |
| — | `test_hive.py` | — | `assert`, `test_` names, test first [[31 Unit tests and test driven development]], [[32 Pytest and TDD demo]] |

### Every hint in the brief (checked 13/12)

The brief: "Instructions marked with Hint or Hints are not the part of the specification and may be ignored without effect on your mark." We follow them anyway.

| Function | Brief's hint | Status |
|---|---|---|
| `rel2coords` | use `get_piece` | planned (next) |
| `coords2rel` | use `piece_at`, `piece2repr` | planned |
| `Queen.can_follow_steps`, `Spider.can_follow_steps` | use `can_step`, `is_one_hive` | planned |
| `Queen.generate_move` | use `can_step`, `is_one_hive` | planned |
| `Spider.generate_move` | use `can_step`, `is_one_hive`; Additional hints: 1-step paths → 2-step (6×6) → 3-step, then pick one the spider can follow | planned |
| `is_one_hive` | Additional hints: start from any piece, grow the reachable collection one step at a time, stop when nothing new is added, compare with all pieces | planned |
| `exists_white_move`, `get_black_move` | use `generate_move` | planned |
| `endgame` | use `is_surrounded`, `exists_white_move`, `get_black_move` | planned |
| `main` | start with `filename = input("File name for initial configuration: ")` | planned |
| tests | several correct answers → `assert result in [...]` | planned |

`get_piece`, `piece2repr`, `piece_at`, `is_surrounded`, `can_step`, `move_to`, `read_board`, `save_board`, `conf2str` have no hint in the brief.

Type hints such as `Piece | None` and `list[tuple[int,int]]` are explained in [[30 Type hints basics]].

> [!note] Not from the lecture
> - Two **public** attributes `x`, `y`, `side`: the spec requires them, so don't rename them `_x` as [[38 Encapsulation]] would suggest.
> - The skeleton is indented with **2 spaces** (Codio `tab_size = 2`). The Battleships checklist said 4. Pick one and stick to it in the whole file. Python only requires consistency.
> - `hive.py` already has `import copy`. Whether `move_to` needs `copy.copy`, `copy.deepcopy`, or neither is a design question for worksheet 09. Lecture 25 warns against deep copying "to be safe".

## Priorities

1. **Pass 1 — make it work.** Meet the specification and the requirements: every function present with the right types, and the game runs end to end without crashing. A quick `assert` or two while building is enough.
2. **Pass 2 — tests.** Bring `test_hive.py` up to at least 5 varied tests per function (plan below).
3. **Pass 3 — clean up.** Apply the Battleships checklist.

The code isn't expected to be perfect first time. Rough is fine in pass 1.

### Shorter expressions: use them from pass 1

Wherever a taught expression replaces a loop, use it.

| Taught tool | Lecture | Typical use in Hive |
|---|---|---|
| List / set comprehension, with `if` filter | [[45 Functional programming and comprehensions]] (00:04:57, 00:09:38, 00:10:27) | the 6 neighbour cells; the occupied cells as a set; the pieces of one side |
| Nested comprehension (two `for`s) | 45 (00:11:23) | extend every path by every direction (spider) |
| `in` on a set/dict | [[07 Lists and sets]], [[08 Dictionaries, tuples and strings]] | "is this cell occupied?" |
| `map`, `filter` | [[48 Map filter and built-in functions]] (00:00:01, 00:05:08) | converting `'1'` to `1` when reading a file |
| `enumerate`, `zip`, `sorted` | 48 (00:07:20, 00:08:39, 00:11:26) | numbering spiders; ordering them bottom row first |
| `sum`, `len`, `min`, `max` | 45 / 48 | counting occupied neighbours; the board's edges in `conf2str` |
| Function as a parameter | [[46 Higher-order functions]] | sharing one search loop between pieces |

> [!note] Not in the recordings I have
> `any(...)`, `all(...)`, `lambda`, and `sorted(..., key=...)` would shorten some functions, but no lecture teaches them (lecture 49 prep explicitly excludes them). If one would really help, we'll mark it "not from the lecture" and you decide.

## Testing plan (25% of the mark, pass 2)

From [[31 Unit tests and test driven development]] and [[32 Pytest and TDD demo]]:
- Each test is input, expected result, then `assert`. Pass 1 can just reuse the brief's examples. The lecture's test-first habit returns in pass 2.
- At least 5 per function, and **varied**: a normal case, an edge case (board edge, a piece not found, `None`), and a case where the rule says *no*.
- Where several answers are correct (`generate_move`, `get_black_move`), use the brief's pattern: `assert result in [answer1, answer2]`.
- The brief's own examples are free tests: `rel2coords('\\S2', B1) == (-1, 1)`, `conf2str(B1) == "  . s q\n Q S .\nS . .\n"`, `bq1.generate_move(B1) in [[(0,2)], [(1,0)]]`.
- `read_board` invalid files: one test per invalid-file bullet in the brief (8 kinds). Checking that a function raises needs `pytest.raises`. **That isn't in the recordings I have**, so we'll mark it when we reach it.

## Battleships checklist, carried forward (pass 3)

From [[Battleships feedback - next-project checklist]]. That feedback was on project 1, and its own note says to bring it to the next project, so we don't repeat points that were picked up last time. It only matters in pass 3.
- [ ] **Reuse helpers.** `piece_at` and a single neighbours idea should serve Rule 0, Rule 1, `is_surrounded` and `is_one_hive`. Don't repeat the six offsets in five places.
- [ ] **Prediction vs mutation.** `move_to` and `can_follow_steps` must not change the real board.
- [ ] **Store a repeated result.** For example, call `get_black_move` once in `main` and reuse what it returns.
- [ ] **Names for roles.** `start_x`, `neighbour`, `reached` rather than `a`, `t`, `h`.
- [ ] **Comments say why**, not development history.
- [ ] **Short *and* readable.** Use a comprehension when it says the rule in one line. Split it up if you can't read it back aloud. Lecture 25: copy only what you need.

## How we will work

1. One function per session, each with its own worksheet (`Hive/Worksheet NN <function>.md`), created before we start.
2. A concrete board drawn first (the brief's `B1` is the default), then a prediction from you, then your code, then a quick check against the brief's example.
3. Hints only. I only give an answer if you're properly stuck or nearly there.
4. You run `pytest` and the program yourself. I read the result rather than trusting "it passed".

## Schedule (made Sun 13/12)

Due **Wed 7 Jan** (corrected 24/12; earlier notes said Sun 3 Jan). Sun 3 Jan is the learner's **data analytics exam** (open book: any resources allowed, not the whole laptop). Decision (13/12): **finish by Sun 20 Dec, cut depth**, so 21 Dec – 2 Jan is exam revision (week after Christmas is off work).

**Cut depth means:** short functions skip the hand-traced paper item unless something goes wrong; the tutor gives a skeleton with blanks sooner (after one hint, not three); pass 3 tidy is minimal. **Not cut:** you type every line of `hive.py` and `test_hive.py` (AI policy), 5 tests per function, never-crash in `main`.

**Cut depth, step by step (written 14/12 because the 14/12 session didn't follow it):**
1. The contract in one plain line, plus one concrete B1 case (one question).
2. Straight away: a skeleton in the worksheet with `?` blanks; you fill them in `hive.py`.
3. Tutor runs a quick check; a paper table or picture **only** if a blank goes wrong twice or you say "not sure".
4. Tests: tutor picks the 5 calls; you fill in the expected values and type the asserts.

14/12 went the slow way (six one-row questions on a reversed table before any code): about 1 h 45 for `coords2rel` + 2 test rows. Target with cut depth: about 45 min per short function.

**Re-plan (made Mon 14/12, one evening behind):**

| When | Target |
|---|---|
| ~~Sun 13~~ / Mon 14 | ✅ `rel2coords`, ✅ `coords2rel` + all 5 tests (pytest 5 passed) |
| Tue 15 evening | `is_surrounded` ([[Worksheet 08 is_surrounded]]), `can_step` ([[Worksheet 09 can_step]]) — both pre-built in cut-depth format; then `move_to`, `conf2str`, `save_board` if time allows (else Wed) |
| Wed 16 evening | `move_to`, `conf2str`, `save_board` |
| Thu 17 (day off) | `read_board` (+ bad-file tests), `is_one_hive` |
| Fri 18 | **off — Dune 3** (re-planned 15/12) |
| Sat 19 | `Queen.can_follow_steps`, `Queen.generate_move`, `Spider.can_follow_steps` |
| Sun 20 | `Spider.generate_move` (hardest part), `exists_white_move`, `get_black_move`, `endgame` |
| Mon 21 | `main`, run every scenario, final commit |
| 22 Dec – 2 Jan | exam revision |

Re-planned 15/12 for Fri off: no spare day left. Any slip from Sat on runs into revision time (22 Dec+), so say so the same day. Sun is the heaviest day.

## Current state and next step

- `hive.py`: constructors and `piece_at` done. `test_hive.py`: `test_piece_at` (5 asserts).
- ✅ [[Worksheet 00 the game]] — rules understood on real boards (10 checks).
- ✅ [[Worksheet 01 directions]] — the six neighbours as `(x, y)` changes.
- ✅ [[Worksheet 02 constructors]] — `Piece`, `Queen`, `Spider` constructors written and run.
- ✅ [[Worksheet 03 piece_at]] — written, plus 5 tests in `test_hive.py` (passing). Decision: write each function's tests straight after it (TDD habit).
- ✅ [[Worksheet 04 get_piece]] — written + `test_get_piece` (5 asserts). Uses `sorted(..., key=lambda ...)`: **not from the lecture**, revisit.
- ✅ [[Worksheet 05 piece2repr]] — written + `test_piece2repr` (5 asserts).
- ✅ [[Worksheet 06 rel2coords]] — written + `test_rel2coords` (5 asserts). `python -m pytest`: 4 passed (13/12, tutor-run).
- ✅ [[Worksheet 07 coords2rel]] — function written + `test_coords2rel` (5 asserts, rows 3–5 answers given by tutor). `python -m pytest`: **5 passed** (14/12, tutor-run).
- ✅ [[Worksheet 08 is_surrounded]] — written + `test_is_surrounded` (5 asserts). `python -m pytest`: **6 passed** (15/12, tutor-run).
- ✅ [[Worksheet 09 can_step]] — written + `test_can_step` (5 asserts). `python -m pytest`: **7 passed** (15/12, tutor-run). Two typos on first entry (from/to on line 24, `i+1`/`i-1` on line 31), fixed after review.
- ✅ [[Worksheet 10 move_to]] — `Piece.move_to` (deepcopy, lookup at `self.x, self.y`). Test 3 (`B1` unchanged) rules out `copy.copy`. 18/12, tutor-run: `python -m pytest` **8 passed**.
- ✅ [[Worksheet 11 conf2str]] — written + `test_conf2str` (5 asserts, row 1 = brief example). 18/12, tutor-run: `python -m pytest` **9 passed**.
- ✅ [[Worksheet 12 save_board]] — written; exempt from tests. File for `B1` matches the expected string (18/12, tutor-run). First try had `piece2repr` without `[0]` and no space between `x` and `y`.
- 🟡 [[Worksheet 13 read_board]] — rules 1–5 typed and checked (19/12, tutor-run): brief example → 5 pieces, `conf2str` matches; duplicate cell, missing/two queens, bad letter, bad int, short line all raise `IOError`. `python -m pytest`: 9 passed. **Left:** `test_read_board` (§4, paused 19/12 at `?1`) and rules 6–8 (rule 6 ready via `is_surrounded`; rules 7–8 wait on `is_one_hive` and `exists_white_move`).
- ✅ Worksheet 13 read_board rules 1–6 + `test_read_board` (8 rows) — 20/12, tutor-run: `python -m pytest` **10 passed**. Rule 7 added 20/12 evening with test row 9 (mutation-checked). Only rule 8 waits on `exists_white_move` / `get_black_move`.
- ✅ [[Worksheet 14 is_one_hive]] — `test_is_one_hive` typed 20/12 evening (5 expected values all right first time); `python -m pytest` **11 passed** (tutor-run).
- ✅ [[Worksheet 15 can_follow_steps]] — `Queen.can_follow_steps` typed in `hive.py`; §4 expected values filled (row 1 True, rows 2–5 False); `test_can_follow_steps` typed with 5 asserts — `python -m pytest` **12 passed** (21/12, tutor-run).
- ✅ [[Worksheet 16 spider_can_follow_steps]] — `Spider.can_follow_steps` typed in `hive.py`; §4 values filled (row 1 True, rows 2–6 False); `test_spider_can_follow_steps` typed (6 asserts) — `python -m pytest` **13 passed** (21/12, tutor-run). One-line comments on each assert added by tutor. Codio copy had `self.x, self.y` instead of `x, y` in the loop — fixed there; Codio all green.
- ✅ [[Worksheet 17 queen_generate_move]] — `Queen.generate_move` typed in `hive.py` (first versions returned the start cell in `Steps`, then the cell twice; both fixed); §4 values filled (`[(0,2)]`, `None`, `[(-1, 0)]`, `None`, `None`); `test_queen_generate_move` typed (5 asserts) — `python -m pytest` **14 passed** (21/12, tutor-run).
- ✅ [[Worksheet 18 spider_generate_move]] — `Spider.generate_move` typed (blanks all right first time; nested comprehension from the brief's 1→2→3-step hint); `test_spider_generate_move` typed (5 asserts) — `python -m pytest` **15 passed** (24/12, tutor-run). Test slips: see the worksheet.
- ✅ [[Worksheet 19 exists_white_move]] — typed (blanks all right first time); `test_exists_white_move` typed (5 asserts). Row 5 expected value initially wrong (`True`) because the spider lifting splits the hive was forgotten; corrected. `python -m pytest`: **16 passed** (24/12, tutor-run).
- ✅ [[Worksheet 20 get_black_move]] — typed (blanks right except `?4`, said `S` twice instead of `steps`; fixed by pointing at the assignment line above); `test_get_black_move` typed. Slips: row 3 ring copied with sides unflipped, and one edit not saved on a retry. `python -m pytest`: **17 passed** (24/12, tutor-run).
- ✅ [[Worksheet 21 endgame]] — typed; logic right first time. Messages written as `"Game over: Draw"` instead of the brief's `"Game over. Draw."`; three rounds to get both full stops on all four strings. `test_endgame`: rows 1–3 and 5 typed by learner, row 4 (`B4`) typed by tutor at the learner's request (policy says learner types every line). `python -m pytest`: **18 passed** (24/12, tutor-run).
- ✅ `read_board` rule 8 — `if not exists_white_move(B) and get_black_move(B) == None: raise IOError(...)`, after the `is_one_hive` check. No test row added: no legal board found where neither side can move (every layout on a 19-cell board, plus 250k random larger ones). **Lecturer's message (24/12):** such a draw looks impossible; tests for it are not required and marks are not reduced without them.
- **Status 24/12 evening:** every function in the brief is written and tested except `main`. `python -m pytest`: **18 passed**. Remaining: `main` (input loop, move parsing, PASS, QUIT, saving, never crash — ~1.5–2 h), run every scenario in the brief including bad inputs, copy to Codio and confirm green, pass-3 tidy (`self.x +d[0]` missing space at `hive.py` line 197).
- **Status 19/12:** `read_board` rules 1–5 done; paused before its tests. Behind the plan by about two days of items (`read_board` tests + rules 6–8, `is_one_hive`). Still to do after those: `Queen.can_follow_steps`, `Spider.can_follow_steps`, `Queen.generate_move`, `Spider.generate_move`, `exists_white_move`, `get_black_move`, `endgame`, `main`.
- **Decision (20/12):** target finish is now **Wed 23 or Thu 24 Dec** (due date is 7 Jan; 3 Jan is the exam). Revision starts after that; any slip past Thu 24 eats into 25 Dec – 2 Jan. **20/12 evening: aiming to finish before Wed**, with **Mon 21 as the very long evening**: `can_follow_steps` ×2, `Queen.generate_move`, `Spider.generate_move` (+ their 5 tests each). **Tue 22 (shorter):** `exists_white_move`, `get_black_move`, `endgame`, `main`, run every scenario. **Wed 23** is the buffer.
- **Paused 24/12 afternoon (learner eating, finishing the same day):** next is `exists_white_move` (own worksheet 19, not built yet), then `get_black_move`, `read_board` rule 8, `endgame`, `main`, scenarios, Codio copy. Question 1 was open: which white pieces to ask and what to do with each answer. Estimated ~4–5 h left.
- **Hint for `main` (from the module, pasted by learner 24/12):** "Probably your longest function so far, but most of the difficult game logic is already written. `main` mainly coordinates your existing functions. Stages: (1) load and display the initial board; (2) handle White's input: move, PASS, or QUIT; (3) find and display Black's move, or pass; (4) check for game over after moves; (5) repeat. You may add helper functions so it doesn't become one enormous block, e.g. save-and-quit as a separate responsibility." Plan: build `main` in those five stages, one stage per worksheet step, with helpers (save-and-quit, parse a move).
- ✅ [[Worksheet 22 main]] (in progress) — `parse_move` helper typed + 2 extra checks from review (self-reference, malformed names via `get_piece`); `python -m pytest` **19 passed** (24/12, tutor-run). `main` Block 1 (load and display) typed and tested by hand. **Paused 24/12 late evening; resume Friday 25/12 morning** at Block 2 (White's turn, skeleton in the worksheet §5, first blank `?1`). Then Block 3 (Black's turn, game-over, pass rules), run the brief's example and bad inputs, copy to Codio, add `-> None` to `def main()`, pass-3 tidy. Estimate ~1.5 h left. No `save_and_quit` helper (dropped).
- ✅ **`main` done 25/12** (Blocks 1–3, [[Worksheet 22 main]]): brief's example matches, win case works, garbage inputs never crash, `python -m pytest` 19 passed. **Left:** Codio copy and green check, desktop sync (unreachable 25/12), final read-through. Then revision for the data analytics exam (Sun 3 Jan).
- **Deadline correction (24/12):** coursework due **Wed 7 Jan**, not 3 Jan. Learner still wants `main` done **Fri 25/12** so 26 Dec – 2 Jan is revision for the data analytics exam on Sun 3 Jan (open book: printed notes allowed, not the laptop). Remaining Hive work after Fri: only Codio copy and final check; anything left slips to 4–6 Jan.
- **Resume (next session, 21/12, done):** type `can_follow_steps` into `hive.py` (Worksheet 15 §3), then fill the 5 expected values in §4 and type `test_can_follow_steps`; then `Spider.can_follow_steps` (own worksheet). Rule 8 of `read_board` waits on `exists_white_move` / `get_black_move`. Laptop and desktop `hive.py`/`test_hive.py` are in sync (hash match 20/12).
- Open: malformed names (`''`, `'Sx'`) crash `get_piece`; decide the guard when writing `main`.
- **Files:** Linux `~/Projects/project-ii`, Windows `C:\Users\suraj\Documents\project-ii`. Git repo on `main`, no commits and no remote yet (13/12).


I've rewritten `project-2.md` in Obsidian, so it's ready if you refresh the note.

**What's in it now:**
- **Marking scheme:** Requirements 40%, Specification 35%, Tests 25%. Each needs at least 5 tests, and the Queen and Spider versions need separate tests.
- **A table of all 18 parts** in the order they depend on each other. Each row links to the lecture note it uses, with timestamps where there's a key moment:
  - inheritance and `super()` (42)
  - one method name working differently on Queen and Spider (43)
  - `None` (44)
  - copy and deep copy for `move_to` (25)
  - files and `raise` (28, 29)
  - type hints (30)
  - testing (31, 32)
- **A testing plan** taken from lectures 31 and 32. It reuses the brief's own examples as ready-made tests.
- **Your Battleships feedback checklist**, applied to Hive. The "most efficient code" points are there, and lecture 25's rule stands out: don't copy data you don't need to copy.
- **Things the lectures don't cover**, marked as such. For example, checking that a function raises an error needs `pytest.raises`, and that's not in the recordings I have.
- **No answers.** The six hex directions are now your first worksheet, not something I hand you.

**Three things to flag:**
1. **The brief says to develop "entirely inside this Codio project"** and that outside editors are "not permitted". Project 1 was built locally in VS Code. Please check with your module before working that way again, because your earlier versions are reviewed too.
2. My notes only go up to **lecture 48 (map/filter)**. If lectures after that are taught during the project, add them to `lectures/` and I'll fold them in.
3. My first attempt left a temporary file `ai-tutor/tmp_project_brief.txt` (the brief as plain text) and an empty `C:\Users\suraj\notes` folder. Should I delete both, or keep the text copy as a quick reference?

When you're ready, we start with Worksheet 00, the coordinate system. The brief tells you that `(x+1, y)` is **east** and `(x, y+1)` is **north-east**. From that, what do you think `(x-1, y)` is?

---
---


I've updated the note:

- **VS Code:** the Codio warning is gone. It now says the lecturer confirmed VS Code is fine.
- **New "Priorities" section:**
  1. **Make it work.** Every required function exists with the right types, and the game runs start to finish without crashing. A couple of quick checks using the brief's own examples is enough for now.
  2. **Tests.** Build up to at least 5 varied tests per function, which is 25% of the mark.
  3. **Clean up.** Apply your Battleships feedback checklist.
- The testing plan and the checklist are now labelled as steps 2 and 3, so they don't get in the way now.

One question from before is still open: should I delete the leftover `tmp_project_brief.txt` and the empty `C:\Users\suraj\notes` folder?

**First step: the coordinate system.** Every rule in the game depends on knowing a cell's six neighbours. The brief tells you two of them:

| Change | Direction |
|---|---|
| `(x+1, y)` | east |
| `(x, y+1)` | north-east |

East and west are opposites. What do you think `(x-1, y)` is?

---
---
