---
topic: "Hive project — Spider.can_follow_steps"
lecture: "Rules 0, 1, 2 and 4 from [[Worksheet 00 the game]]; brief hint: use `can_step`, `is_one_hive`; [[43 Polymorphism]] (same method name on both piece classes); [[07 Lists and sets]] (`set` for repeated cells)"
source: "Project brief: Spider.can_follow_steps"
format: "cut depth (project-2 Schedule): one case → skeleton → tests table"
---
# Worksheet 16 — Spider.can_follow_steps
Back to [[project-2]] · previous: [[Worksheet 15 can_follow_steps]]
## 1. The contract in one line
```python
def can_follow_steps(self, S : Steps, B: Board) -> bool:
    '''checks if this spider can move from its current cell
    in the sequence of steps S on B
    respecting Rule0, Rule1, Rule2, and Rule4'''
```
`Steps = list[tuple[int,int]]`, and the sequence **does not include** the piece's starting cell.

**Plain words:** the move is legal when all of these hold:
| check | rule | in plain words |
|---|---|---|
| a | Rule 4 | the list `S` has **exactly 3** steps (a spider always takes three) |
| b | Rule 4 | the 3 cells in `S` are all different, and none of them is the spider's current cell `(self.x, self.y)` |
| c | Rule 0 + 1 | every step is legal: step 1 `can_step(self.x, self.y, …)`, step 2 `can_step` from cell 1 to cell 2, step 3 from cell 2 to cell 3 |
| d | Rule 2 | after **lifting** this spider off the board, the pieces that remain are still one hive |
| e | — | `True` only if a, b, c and d all pass |

The brief's hint for both `can_follow_steps` methods is the same: **use `can_step` and `is_one_hive`**.
> [!note] Not from the lecture
> `can_step` ignores `self`, so it will happily accept a step **back onto the spider's own cell** or onto a cell already visited. That is why check (b) is written out by hand: `cells = [(self.x, self.y)] + S`, then `len(set(cells)) != 4` catches both.
## 2. One case (the only question before the code)
Board `B1` — the brief's board (same one as in `test_is_one_hive`; here `ws1` is the spider that moves):

```
 .  s  q     ← y = 1     bs1 at (0,1),  bq1 at (1,1)
 Q  S  .     ← y = 0     wq1 at (-1,0), ws2 at (0,0)
 S  .  .     ← y = -1    ws1 at (-1,-1)
          x = -1  0  1
```
Move `S = [(0,-1), (1,-1), (1,0)]`.

- a: `len(S)` is 3 ✅
- b: the four cells `(-1,-1), (0,-1), (1,-1), (1,0)` are all different, and none repeats the start ✅
- c: (0,-1) touches `ws2`, (1,-1) touches `ws2`, (1,0) touches `bq1` and `bs1`; gaps clear ✅
- d: lift `ws1` → `wq1`, `ws2`, `bs1`, `bq1` still touch in a chain ✅
- e: all pass → **True**
## 3. Skeleton — fill the `?` in `hive.py`
```python
  def can_follow_steps(self, S: Steps, B: Board) -> bool:
    if len(S) != ?1:
      return False
    cells = [(self.x, self.y)] + S
    if len(set(cells)) != ?2:
      return False
    for i in range(?3):
      x, y = cells[i]
      nx, ny = cells[i + 1]
      if not self.can_step(x, y, nx, ny, B):
        return False
    rest = [p for p in B if p != self]
    return is_one_hive(rest)
```
- `cells` is the start cell followed by the 3 steps — the 4 cells the spider visits, in order (`+` on lists joins them).
- `set(cells)` drops repeats, so `len(set(cells)) == 4` means all four are different.
- `for i in range(?3)` walks the three steps: cell `i` to cell `i + 1`.
## 4. Tests — the calls are picked, you fill "expected" and type them
Same `B1` as in `test_can_follow_steps`; `ws1` is the white spider at `(-1,-1)`.
| # | call | expected |
|---|---|---|
| 1 | `ws1.can_follow_steps([(0,-1),(1,-1),(1,0)], B1)` | ? |
| 2 | `ws1.can_follow_steps([(0,-1),(1,-1)], B1)` | ? |
| 3 | `ws1.can_follow_steps([(0,-1),(1,-1),(1,0),(2,0)], B1)` | ? |
| 4 | `ws1.can_follow_steps([(0,-1),(1,-1),(0,-1)], B1)` | ? |
| 5 | `ws1.can_follow_steps([(0,-1),(-1,-1),(0,-1)], B1)` | ? |
| 6 | `ws1.can_follow_steps([(-1,0),(0,-1),(1,-1)], B1)` | False — `(-1,0)` holds `wq1` (occupied target, Rule 0) |
## Done
- 21/12: worksheet built (cut depth).
- 21/12, blanks: `?1 = 3` (learner first said 5), `?2 = 4` (learner first said `len(S)`), `?3 = 3`. §4 expected values not answered yet; `Spider.can_follow_steps` not typed yet.
- 21/12: line-by-line explanation of the function given on request before the §4 values.
- 21/12: §4 done — row 1 True, rows 2–6 False (rows 2–5 filled by the learner, all right; row 6 right answer, reason said "adjacent pieces" — actually the target `(-1,0)` is occupied by `wq1`). `test_spider_can_follow_steps` not typed yet.
- 21/12: `Spider.can_follow_steps` typed in `hive.py`; `test_spider_can_follow_steps` typed (6 asserts, B1 rebuilt inside the test); `python -m pytest`: **13 passed** (tutor-run). Tutor added one-line comments on each assert saying what it tests, at the learner's request.


Worksheet 16 is linked — open `Hive/Worksheet 16 spider_can_follow_steps.md` in Obsidian.

**The contract (brief):** `Spider.can_follow_steps(S: Steps, B: Board) -> bool` — the spider can move from its cell following the steps `S`, respecting Rules 0, 1, 2 and 4. Brief hint: use `can_step` and `is_one_hive`.

**One case.** Board `B1` (the brief's board), `ws1` at `(-1,-1)`:

```
 .  s  q     ← y = 1     bs1 (0,1),  bq1 (1,1)
 Q  S  .     ← y = 0     wq1 (-1,0), ws2 (0,0)
 S  .  .     ← y = -1    ws1 (-1,-1)
          x = -1  0  1
```
Move `S = [(0,-1), (1,-1), (1,0)]`: three steps, four different cells, every step legal, and after lifting `ws1` the other four pieces are still one hive → `True`.

**Skeleton** — fill the `?` and type it into `hive.py` (inside `class Spider`):

```python
  def can_follow_steps(self, S: Steps, B: Board) -> bool:
    if len(S) != ?1:
      return False
    cells = [(self.x, self.y)] + S
    if len(set(cells)) != ?2:
      return False
    for i in range(?3):
      x, y = cells[i]
      nx, ny = cells[i + 1]
      if not self.can_step(x, y, nx, ny, B):
        return False
    rest = [p for p in B if p != self]
    return is_one_hive(rest)
```

**Question 1:** what goes in `?1` — how many steps does a spider always take (Rule 4)?

Skipped: none of the expected values in §4 are filled yet. Risk: none.

---
---


No — **3**. Rule 4 says the spider moves **exactly three steps** ("the first visited cell is adjacent to the start, the second adjacent to the first, and the third adjacent to the second"). The spider therefore visits 3 new cells, and with its start cell that's 4 cells in total.

So `?1 = 3`.

**Question 2:** `cells = [(self.x, self.y)] + S` holds those 4 cells, so `set(cells)` never has more than 4 entries. Rule 4 says all visited cells are different and none is the start cell — what number goes in `?2`?

Skipped: nothing. Risk: none.

---
---


Close but not quite — `len(S)` is 3, and there are **4** cells in `cells` because the start cell is included.

```python
cells = [(self.x, self.y)] + S     # 4 cells: start + 3 steps
```
With the worked case `cells = [(-1,-1), (0,-1), (1,-1), (1,0)]`, `len(set(cells))` is 4. With row 4's repeat `[(-1,-1), (0,-1), (1,-1), (0,-1)]`, the set shrinks to 3 → `!= 4` → `return False`.

So `?2 = 4`.

**Question 3:** you're on the last blank. `for i in range(?3)` walks the steps and checks `can_step(cells[i] → cells[i + 1])`. `cells` has 4 entries. What number goes in `?3` so every step gets checked and `cells[i + 1]` never runs off the end?

Skipped: nothing. Risk: none.

---
---


`?1 = 3` — Rule 4: a spider moves **exactly three steps**, so any list that isn't length 3 returns `False` straight away.

```python
    if len(S) != 3:
      return False
```

So far: `?1 = 3`, `?2 = 4`, `?3` still open.

**Question 3 again:** `cells` has 4 entries (start + 3 steps). `for i in range(?3)` calls `can_step(cells[i], cells[i + 1])`. What number goes in `?3` so all three steps are checked (start→cell1, cell1→cell2, cell2→cell3)?

Skipped: nothing. Risk: none.

---
---


Worksheet updated. Here's the function with the blanks filled — type it into `hive.py` (inside `class Spider`, replacing the stub at line 176):

```python
  def can_follow_steps(self, S: Steps, B: Board) -> bool:
    if len(S) != 3:
      return False
    cells = [(self.x, self.y)] + S
    if len(set(cells)) != 4:
      return False
    for i in range(3):
      x, y = cells[i]
      nx, ny = cells[i + 1]
      if not self.can_step(x, y, nx, ny, B):
        return False
    rest = [p for p in B if p != self]
    return is_one_hive(rest)
```

**§4 — the tests** (`B1` and `ws1` as in `test_can_follow_steps`):

| #   | call                                                    | expected       |
| --- | ------------------------------------------------------- | -------------- |
| 1   | `ws1.can_follow_steps([(0,-1),(1,-1),(1,0)], B1)`       | True (§2 case) |
| 2   | `ws1.can_follow_steps([(0,-1),(1,-1)], B1)`             | False          |
| 3   | `ws1.can_follow_steps([(0,-1),(1,-1),(1,0),(2,0)], B1)` | False          |
| 4   | `ws1.can_follow_steps([(0,-1),(1,-1),(0,-1)], B1)`      | False          |
| 5   | `ws1.can_follow_steps([(0,-1),(-1,-1),(0,-1)], B1)`     | False          |
| 6   | `ws1.can_follow_steps([(-1,0),(0,-1),(1,-1)], B1)`      | False          |

**Question:** row 2 — `ws1.can_follow_steps([(0,-1),(1,-1)], B1)` has only 2 steps. What does it return?

Skipped: nothing. Risk: none.

---
---


**`Spider.can_follow_steps` line by line**

| line | what it does |
|---|---|
| `def can_follow_steps(self, S, B) -> bool:` | the method on the spider object; `S` is the list of steps (each a `(x, y)` cell, **not** an offset), `B` the board list; returns True or False |
| `if len(S) != 3:` / `return False` | Rule 4: a spider takes **exactly 3** steps — a list of any other length is not a legal spider move |
| `cells = [(self.x, self.y)] + S` | the 4 cells the spider would visit, in order: its own cell first, then the 3 steps; `+` joins two lists into a new one |
| `if len(set(cells)) != 4:` / `return False` | Rule 4's "all different, none the starting cell": `set` drops duplicates, so 4 distinct entries means no cell is repeated and the start isn't revisited |
| `for i in range(3):` | `i` = 0, 1, 2 — one turn per step |
| `x, y = cells[i]` | the cell this step starts from (step 1 starts at the spider's own cell) |
| `nx, ny = cells[i + 1]` | the cell this step goes to |
| `if not self.can_step(x, y, nx, ny, B):` / `return False` | Rules 0 + 1: empty target, touches a piece, adjacent, gap clear — the same check the queen uses; `can_step` ignores `self`, which is right because the spider is lifted |
| `rest = [p for p in B if p != self]` | the pieces still standing after this spider is lifted off the board |
| `return is_one_hive(rest)` | Rule 2: True if those remaining pieces are still connected — and that bool is the method's answer |

Two things worth noticing: the `len(S) != 3` check runs **first**, so rows 2 and 3 never touch `can_step`; and `set(cells)` is what catches rows 4 and 5, because `can_step` alone would let the spider step back onto its own cell.

**Back to §4, row 2:** `ws1.can_follow_steps([(0,-1),(1,-1)], B1)` has 2 steps — what does it return?

Skipped: nothing. Risk: none.

---
---


Row 2 filled as **False** — correct: 2 steps, so `len(S) != 3` returns `False` on the first check.

**Row 3:** `ws1.can_follow_steps([(0,-1),(1,-1),(1,0),(2,0)], B1)` — that list has 4 steps. What does it return?

Skipped: nothing. Risk: none.

---
---


Row 3 = **False** — correct: 4 steps, `len(S) != 3` rejects it before anything else.

**Row 4:** `ws1.can_follow_steps([(0,-1),(1,-1),(0,-1)], B1)` — 3 steps, but the last one goes back to `(0,-1)`. What does it return, and which check catches it?

Skipped: nothing. Risk: none.

---
---


Row 4 = **False** — correct. `can_step` would pass all three steps (each target is empty and touches `ws2`), but `cells` = `[(-1,-1), (0,-1), (1,-1), (0,-1)]` has only 3 distinct entries, so `len(set(cells)) != 4` returns False.

**Row 5:** `ws1.can_follow_steps([(0,-1),(-1,-1),(0,-1)], B1)` — the spider steps out, back onto its own start cell, then out again. What does it return, and which check catches it?

Skipped: nothing. Risk: none.

---
---


Row 5 = **False** — correct. `cells` = `[(-1,-1), (0,-1), (-1,-1), (0,-1)]`: the start cell appears again at step 2, so `set(cells)` has only 2 entries → `len(set(cells)) != 4` → False. (`can_step` itself would pass all three — the gap is clear and `(-1,-1)` only touches the spider itself.)

**Row 6:** `ws1.can_follow_steps([(-1,0),(0,-1),(1,-1)], B1)` — the first step goes to `(-1,0)`. What does it return, and which check catches it?

Skipped: nothing. Risk: none.

---
---


Worksheet updated. **Next:** type `test_spider_can_follow_steps` into `test_hive.py` — set up `B1` (same five pieces as in `test_can_follow_steps`, `ws1` included) and add the 6 asserts from §4, then run `python -m pytest`. Tell me when it's in and I'll check it.

Skipped: I didn't write the test. Risk: none.

---
---


Yes. Each test function is its own little scope — the `B1` pieces defined inside `test_can_follow_steps` don't exist in `test_spider_can_follow_steps`, so define them there again:

```python
ws1 = Spider(-1,-1,True)
wq1 = Queen(-1,0,True)
ws2 = Spider(0,0,True)
bs1 = Spider(0,1,False)
bq1 = Queen(1,1,False)
B1 = [ws1, bq1, ws2, bs1, wq1]
```

Same pattern as `test_is_one_hive` and `test_can_follow_steps` — every test builds its own board. `ws1` is the white spider at `(-1,-1)`, the piece all six calls use.

Skipped: nothing. Risk: none.

---
---


Two ways, and both matter:

1. **Who you call the method on.** `wq1.can_follow_steps(...)` runs `Queen.can_follow_steps`; `ws1.can_follow_steps(...)` runs `Spider.can_follow_steps`. Python picks the version from the object's class, so the piece you call on *is* the test.
2. **The test function's name.** Put the spider asserts in their own `def test_spider_can_follow_steps():` — separate from the queen's `test_can_follow_steps`. The brief asks for separate tests for the two classes, and the name is how a marker sees it.

So in `test_spider_can_follow_steps`, all six asserts start with `ws1.can_follow_steps(...)` on `B1`, and none use `wq1`. (In the queen test, `wq1`/`wq4` — the queen — is always the one called.)

Skipped: nothing. Risk: none.

---
---


Done — one-line comments added above each assert in `test_spider_can_follow_steps`, and `python -m pytest` → **13 passed**. The worksheet and `project-2.md` are updated.

`Queen.can_follow_steps` and `Spider.can_follow_steps` are both done and tested. Next on the plan is **`Queen.generate_move`** — say the word and I'll build its worksheet.

Skipped: I left `test_can_follow_steps` (the queen's) without comments — say if you want those too. Risk: nothing committed yet this session; I'll commit and push when you want to stop.

---
---


Local passes with the same board, so the failure is inside Codio's `hive.py` — the version of `Spider.can_follow_steps` (or of `can_step` / `is_one_hive`) there must differ from what's on the desktop. Returning `False` (not `None`) means the method ran and one of the four checks failed.

To pin it down: paste your Codio `Spider.can_follow_steps` here, and tell me whether `test_can_follow_steps` (the queen's one) passes in Codio.

Skipped: I can't see the Codio copy from here. Risk: guessing at the cause would waste a round-trip.

---
---


Found it — the loop passes the **start cell** every time instead of the current cell:

```python
      if not self.can_step(self.x, self.y, nx, ny, B):
```

should be

```python
      if not self.can_step(x, y, nx, ny, B):
```

With `self.x, self.y`, step 2 is checked as `(-1,-1) → (1,-1)`, which aren't adjacent, so `can_step` fails and the legal move returns False. `x, y` is set two lines above for exactly this reason. (The desktop copy already has `x, y` — so Codio has the older line.)

One other thing in the Codio test, row 5: you typed `(-1, 1)` where the worksheet has `(-1, -1)`. It returns False either way, but with `(-1, 1)` the step isn't adjacent to `(0,-1)`, so it doesn't test "back to the starting cell" any more. Change it to `(-1, -1)`.

Fix both and rerun `pytest` in Codio.

Skipped: I can't run Codio from here. Risk: none once those two lines are changed.

---
---


Not much — **two functions left for today**: `Queen.generate_move` and `Spider.generate_move`, each with its 5+ tests. Today's original list was four (`can_follow_steps` ×2 + these two) and you've done both `can_follow_steps` ones, so you're halfway.

Where the whole project stands (18 list items): 11 done, +`save_board`/`conf2str` done, `read_board` at 7 of 8 rules. Left overall:

| item | what's left | planned |
|---|---|---|
| 12 | `Queen.generate_move` + tests | today |
| 12 | `Spider.generate_move` + tests | today (the hard one — can slide to Tue) |
| 13 | `read_board` rule 8 (needs `exists_white_move` / `get_black_move`) | Tue |
| 16 | `exists_white_move`, `get_black_move` | Tue |
| 17 | `endgame` | Tue |
| 18 | `main` + run every scenario | Tue |
| — | Wed 23 = buffer | — |

`Spider.generate_move` is the one item that can eat a whole evening by itself, so if it overruns it slides to Tue (Tue still has slack), per the 20/12 plan.

**Next:** `Queen.generate_move` — ready to build its worksheet?

Skipped: I haven't changed the schedule note. Risk: `Spider.generate_move` overrunning today pushes the finish to Wed, still before the 3 Jan due date.

---
---
