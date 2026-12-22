---
topic: "Hive project — Queen.generate_move"
lecture: "Rules 0–3 from [[Worksheet 00 the game]]; [[Worksheet 15 can_follow_steps]] (reused for the check); brief hint: use `can_step`, `is_one_hive`"
source: "Project brief: Queen.generate_move"
format: "cut depth (project-2 Schedule): one case → skeleton → tests table"
---
# Worksheet 17 — Queen.generate_move
Back to [[project-2]] · previous: [[Worksheet 16 spider_can_follow_steps]]
## 1. The contract in one line
```python
def generate_move(self, B: Board) -> Steps | None:
    '''returns steps corresponding to a legal move of this queen
    if no legal move available, returns None'''
```
**Plain words:** try the queen's six neighbour cells one at a time; the **first** one that is a legal move comes back as a one-step list `[(x, y)]`; if none works, return `None`.

A legal move of this queen is exactly what `can_follow_steps` checks for a 1-step list (Rules 0, 1, 2, 3 — the worked function from [[Worksheet 15 can_follow_steps]]), so the loop just asks it.
> [!note] Not from the lecture
> The brief's hint says "use `can_step`, `is_one_hive`". Calling `can_follow_steps([(x, y)], B)` wraps both calls in one check — same result, one line. The brief says hints may be ignored.
## 2. One case (the brief's own example)
Board `B1`, black queen `bq1` at `(1,1)`:

```
 .  s  q     ← y = 1     bs1 (0,1),  bq1 (1,1)
 Q  S  .     ← y = 0     wq1 (-1,0), ws2 (0,0)
 S  .  .     ← y = -1    ws1 (-1,-1)
          x = -1  0  1
```
Neighbours of `(1,1)` in the `dirs` order `(1,0), (0,1), (-1,1), (-1,0), (0,-1), (1,-1)`:
| cell | result |
|---|---|
| `(2,1)` | empty, but touches no piece → `can_step` fails |
| `(1,2)` | same → fails |
| `(0,2)` | empty, touches `bs1` at `(0,1)`, gap clear, lifting `bq1` leaves one hive → **legal** |
The loop returns `[(0,2)]`. The brief accepts `[(0,2)]` or `[(1,0)]` — either legal move is fine.
## 3. Skeleton — fill the `?` in `hive.py`
```python
  def generate_move(self, B: Board) -> Steps | None:
    for d in [(1,0), (0,1), (-1,1), (-1,0), (0,-1), (1,-1)]:
      x = self.x + d[0]
      y = self.y + d[1]
      if self.can_follow_steps([(?1, ?2)], B):
        return [(?1, ?2)]
    return ?3
```
- The `for` tries the six neighbour cells in turn; the `return` on success stops the loop at the **first** legal one.
- `?3` is the answer when the loop finishes with no legal cell (the type hint says `Steps | None`).
## 4. Tests — the calls are picked, you fill "expected" and type them
Boards: `B1` and `B4` as in the earlier tests; `B6 = [Queen(0,0,True), Spider(5,5,False)]` (a lone queen, far from the spider); `B2` = the surrounded-queen board from `test_is_surrounded` (`q = Queen(0,0,True)` with six black spiders in the six cells around it: `r1 (1,0), r2 (0,1), r3 (-1,1), r4 (-1,0), r5 (0,-1), r6 (1,-1)`).
| # | call | expected |
|---|---|---|
| 1 | `bq1.generate_move(B1)` | `[(0,2)]` **or** `[(1,0)]` — assert with `in [[(0,2)], [(1,0)]]` (brief's own style) |
| 2 | `wq1.generate_move(B1)` | `None` — no legal cell |
| 3 | `wq4.generate_move(B4)` | `[(-1, 0)]` **or** `[(1,-1)]` — assert with `in [[(-1,0)], [(1,-1)]]` |
| 4 | `B6[0].generate_move(B6)` | `None` — lone queen, no neighbour touches anything |
| 5 | `q.generate_move(B2)` | `None` — surrounded, every neighbour occupied |
## Done
- 21/12: worksheet built (cut depth). Blanks `?1 = x`, `?2 = y`, `?3 = None` (answered as the skeleton was typed, no slips). `Queen.generate_move` typed in `hive.py`; first version returned `[(self.x, self.y), (x, y)]` — the start cell is not part of `Steps` (brief), corrected to `[(x, y)]`. §4 expected values not answered yet.
- 21/12: fixed `return [(x, y)]`. §4 done in chat: row 1 `[(0,2)]`, rows 2, 4, 5 `None`, row 3 `[(-1, 0)]` (learner first said `(-1,0)` and `(0,-1)` — `(0,-1)` is not legal and only the first legal cell is returned). `test_generate_move` not typed yet.
- 21/12: `test_queen_generate_move` typed (B1, B4, B6, B7 rebuilt inside the test; 5 asserts, `is None` for the None rows); `python -m pytest`: **14 passed** (tutor-run). Tutor added one-line comments on each assert, at the learner's request.
- 21/12: row 5 switched from `B7` to the `B2` ring board copied from `test_is_surrounded` (tutor edit at the learner's request): `q.generate_move(B2)` → None. `python -m pytest`: 14 passed.
- 21/12: Codio AI review — rows 1 and 3 were tied to the `dirs` search order. Both asserts changed to `in [[...], [...]]` (all legal moves), the brief's own example style. `python -m pytest`: 14 passed. Same change needed in the Codio copy.


Worksheet 17 is linked — open `Hive/Worksheet 17 queen_generate_move.md` in Obsidian.

**The contract (brief):** `Queen.generate_move(B: Board) -> Steps | None` — returns the steps of a legal move for this queen, or `None` if it has none.

**Plain words:** try the queen's six neighbour cells one at a time; the first one that is a legal move comes back as `[(x, y)]`, otherwise `None`. A legal queen move is exactly what `can_follow_steps` checks for a 1-step list, so the loop just asks it.

**One case** — the brief's own example, `bq1` at `(1,1)` on `B1`:

```
 .  s  q     ← y = 1     bs1 (0,1),  bq1 (1,1)
 Q  S  .     ← y = 0     wq1 (-1,0), ws2 (0,0)
 S  .  .     ← y = -1    ws1 (-1,-1)
          x = -1  0  1
```
In `dirs` order the neighbours are `(2,1)`, `(1,2)`, `(0,2)`, … — `(2,1)` and `(1,2)` touch no piece so `can_step` fails; `(0,2)` touches `bs1`, gap clear, hive stays whole → `[(0,2)]`.

**Skeleton** — fill the `?` and type it into `hive.py` (inside `class Queen`):

```python
  def generate_move(self, B: Board) -> Steps | None:
    for d in [(1,0), (0,1), (-1,1), (-1,0), (0,-1), (1,-1)]:
      x = self.x + d[0]
      y = self.y + d[1]
      if self.can_follow_steps([(?1, ?2)], B):
        return [(?1, ?2)]
    return ?3
```

**Question 1:** `x` and `y` are the neighbour cell being tried. What goes in `?1` and `?2`?

Skipped: none of the expected values in §4 are filled yet. Risk: none.

---
---


The loop and the blanks are right (`x`, `y`, `None`), but line 174 has one thing wrong:

```python
        return [(self.x,self.y),(x,y)]
```

`Steps` **does not include the piece's starting cell** — the brief says so, and `can_follow_steps` relies on it (`len(S) != 1` would reject a 2-cell list). The brief's example expects `bq1.generate_move(B1)` to be `[(0,2)]` or `[(1,0)]`, not a 2-cell list.

Change it to:

```python
        return [(x, y)]
```

That's the only fix — everything else in the function is correct. Fix it, then we'll do the §4 expected values.

Skipped: nothing. Risk: none.

---
---


Almost — line 174 now has the right cell twice:

```python
        return [(x,y),(x,y)]
```

It has to be a list with **one** step:

```python
        return [(x, y)]
```

A queen's move is a 1-step list, and a repeated cell would fail Rule 4-style uniqueness anyway — plus the brief's example expects `[(0,2)]`.

Skipped: nothing. Risk: none.

---
---


Right now — `bq1.generate_move(B1)` → `[(0, 2)]` (the brief's example), `wq1.generate_move(B1)` → `None`, pytest 13 passed.

**§4 — the tests** (`B1`, `B4` as before; `B6 = [Queen(0,0,True), Spider(5,5,False)]`; `B7` = black queen `bq7 = Queen(0,0,False)` + six white spiders at `(1,0), (1,-1), (0,-1), (-1,0), (-1,1), (0,1)`):

| #   | call                      | expected                      |
| --- | ------------------------- | ----------------------------- |
| 1   | `bq1.generate_move(B1)`   | `[(0,2)]` (§2, brief example) |
| 2   | `wq1.generate_move(B1)`   | ([-1, 1])                     |
| 3   | `wq4.generate_move(B4)`   | ([-1, 0])                     |
| 4   | `B6[0].generate_move(B6)` | None                          |
| 5   | `bq7.generate_move(B7)`   | None                          |

**Row 2:** `wq1` sits at `(-1,0)` on `B1`. Its neighbour `(-1,1)` is empty and touches `bs1`… but lifting `wq1` leaves `ws1` at `(-1,-1)` touching nothing. Its neighbour `(0,-1)` is blocked through the gap. What does `wq1.generate_move(B1)` return?

Skipped: nothing. Risk: none.

---
---


Row 2 = **None** — correct. `(-1,1)` fails Rule 2 (lifting `wq1` cuts `ws1` off), `(0,-1)` is blocked through the gap, and everything else is occupied or touches nothing, so the loop ends with no legal cell.

**Row 3:** on `B4` — `wq4` at `(0,0)`, `ws4a` at `(-1,1)`, `ws4b` at `(1,0)`, `bs4` at `(0,1)`:

```
 .  S  s     ← y = 1     ws4a (-1,1), bs4 (0,1)
 .  Q  S     ← y = 0     wq4 (0,0),   ws4b (1,0)
 .  .  .     ← y = -1
```
In `dirs` order the neighbours are `(1,0)`, `(0,1)`, `(-1,1)`, `(-1,0)`, `(0,-1)`, `(1,-1)`. Three are occupied; what does `wq4.generate_move(B4)` return?

Skipped: nothing. Risk: none.

---
---


Not quite — the answer is just `[(-1, 0)]`, one cell. Two things:

- `(0, -1)` isn't legal: no piece touches it except `wq4` itself, so `can_step` fails there. (The other legal cell is `(1,-1)`, touching `ws4b`.)
- Even so, `generate_move` `return`s the **first** legal cell and stops — `(-1,0)` comes before `(1,-1)` in the `dirs` order.

So row 3 = `[(-1, 0)]`.

**Row 4:** `B6 = [Queen(0,0,True), Spider(5,5,False)]`, and the call is `B6[0].generate_move(B6)` — the queen at `(0,0)`, with the black spider far away at `(5,5)`. What does it return?

Skipped: nothing. Risk: none.

---
---


Yes, row 4 = **None** — every neighbour of `(0,0)` touches no piece (the only other piece is at `(5,5)`), so `can_step` fails six times and the loop ends with `None`.

**Row 5:** `bq7 = Queen(0,0,False)` with white spiders at all six neighbouring cells `(1,0), (1,-1), (0,-1), (-1,0), (-1,1), (0,1)`. What does `bq7.generate_move(B7)` return?

Skipped: nothing. Risk: none.

---
---


Row 5 = **None** — correct: all six neighbours are occupied, so `can_step` fails on every one.

One formatting catch: in row 3 you wrote `([-1, 0])` — that's a list of two ints. The expected value is **`[(-1, 0)]`**: a list holding one tuple. `[(-1,0)] == [-1,0]` is False in Python, so the assert would fail.

The §4 table in the worksheet body is now filled in:

| #   | call                      | expected    |
| --- | ------------------------- | ----------- |
| 1   | `bq1.generate_move(B1)`   | `[(0,2)]`   |
| 2   | `wq1.generate_move(B1)`   | `None`      |
| 3   | `wq4.generate_move(B4)`   | `[(-1, 0)]` |
| 4   | `B6[0].generate_move(B6)` | `None`      |
| 5   | `bq7.generate_move(B7)`   | `None`      |

**Next:** type `test_generate_move` into `test_hive.py` — `B1` and `B4` as before, plus `B6` (lone queen + spawn at `(5,5)`) and `B7` (black queen + six white spiders around it) — the 5 asserts above, then `python -m pytest`. Tell me when it's in.

Skipped: I didn't write the test. Risk: none — pytest flags any mismatch.

---
---


Yes — each test function stands alone, so `test_generate_move` needs all four boards it calls on:

```python
ws1 = Spider(-1,-1,True)
wq1 = Queen(-1,0,True)
ws2 = Spider(0,0,True)
bs1 = Spider(0,1,False)
bq1 = Queen(1,1,False)
B1 = [ws1, bq1, ws2, bs1, wq1]

wq4 = Queen(0,0,True)
ws4a = Spider(-1,1,True)
ws4b = Spider(1,0,True)
bs4 = Spider(0,1,False)
B4 = [wq4, ws4a, ws4b, bs4]

B6 = [Queen(0,0,True), Spider(5,5,False)]

bq7 = Queen(0,0,False)
B7 = [bq7, Spider(1,0,True), Spider(1,-1,True), Spider(0,-1,True),
      Spider(-1,0,True), Spider(-1,1,True), Spider(0,1,True)]
```

`B6[0]` is the white queen at `(0,0)` — the first item of that list. In `B7`, `bq7` is surrounded by the six spiders. Then the five asserts below them — and remember row 3 is `[(-1, 0)]`.

Skipped: nothing. Risk: none.

---
---


Comments added above each of the five asserts in `test_queen_generate_move`, and `python -m pytest` → **14 passed**.

| assert | comment |
|---|---|
| `bq1.generate_move(B1) == [(0, 2)]` | brief example: first legal neighbour in `dirs` order |
| `wq1.generate_move(B1) is None` | no legal move: empty neighbours cut the hive off or are blocked |
| `wq4.generate_move(B4) == [(-1, 0)]` | three occupied, first legal cell is `(-1,0)` |
| `B6[0].generate_move(B6) is None` | lone queen, no neighbour touches any piece |
| `bq7.generate_move(B7) is None` | surrounded queen, all six neighbours occupied |

That's today's target done: both `can_follow_steps` and `Queen.generate_move`, all tested. `Spider.generate_move` is tomorrow's first item (the hard one), then `exists_white_move`, `get_black_move`, `endgame`, `main`.

Want me to commit and push the notes now (`2026-12-21 progress: Hive can_follow_steps ×2, Queen.generate_move`)?

Skipped: nothing else staged; the 7 older uncommitted notes stay untouched unless you say otherwise. Risk: none.

---
---


**`Queen.generate_move` line by line**

```python
  def generate_move(self, B: Board) -> Steps | None:
    for d in [(1,0), (0,1), (-1,1), (-1,0), (0,-1), (1,-1)]:
      x = self.x + d[0]
      y = self.y + d[1]
      if self.can_follow_steps([(x,y)], B):
        return [(x,y)]
    return None
```

| line | what it does |
|---|---|
| `def generate_move(self, B: Board) -> Steps | None:` | the method on the queen; `B` is the board; the answer is a `Steps` list or `None` |
| `for d in [(1,0), (0,1), …]:` | try the six neighbour directions one at a time, in this fixed order; `d` is the change `(dx, dy)` for this turn |
| `x = self.x + d[0]` / `y = self.y + d[1]` | the neighbour cell being tested: the queen's own cell shifted by `d` |
| `if self.can_follow_steps([(x,y)], B):` | ask whether the 1-step move to `(x,y)` is legal — `[(x,y)]` is a list holding one tuple, the step sequence; inside, `can_follow_steps` checks Rules 0, 1, 2 and 3 |
| `return [(x,y)]` | if it is legal, hand back that step and **stop** — the first legal cell wins, the rest of the loop never runs |
| `return None` | the loop finished with no legal neighbour, so this queen has no move (the brief's "returns None") |

The two key ideas: a move is just `[cell]` because a queen takes one step, and `return` inside the loop exits the whole method at the first hit.

I left `hive.py` uncommented (you only have 2 `#` in the file) — say if you'd rather have comments in the code itself.

Skipped: nothing. Risk: none.

---
---


No — the asserts are only 5 lines; the length is the board setup repeated in every test (`B1` is 6 lines every time). The brief doesn't mandate how tests are organised, just at least 5 tests per function and separate ones for Queen and Spider. Yours meet that.

If you want it shorter, the one safe change is a module-level helper that returns a **fresh** board:

```python
def make_B1():
    return [Spider(-1,-1,True), Queen(-1,0,True), Spider(0,0,True), Spider(0,1,False), Queen(1,1,False)]
```

then each test does `B1 = make_B1()`. Fresh pieces every call, so no test can affect another. The catch: pieces are reached by position (`B1[0]` is `ws1`), which makes the asserts harder to read than `ws1.can_follow_steps(...)`.

My advice: leave it as it is. The repetition costs nothing at marking and the named pieces keep the asserts obvious. You're short on evenings — this isn't where to spend one.

Skipped: I didn't refactor the test file. Risk: none either way.

---
---


Not as written — `B1` and its pieces are local variables inside each `test_...` function, so another test can't see them.

You can share them by defining the boards **once, at module level** (top of `test_hive.py`, after the imports):

```python
ws1 = Spider(-1,-1,True)
wq1 = Queen(-1,0,True)
ws2 = Spider(0,0,True)
bs1 = Spider(0,1,False)
bq1 = Queen(1,1,False)
B1 = [ws1, bq1, ws2, bs1, wq1]
```

Then every test can use `B1`, `ws1`, `bq1` without redefining them — the names are visible to all functions in the file. (Pytest just imports the module once, so this works.)

One condition: no test may mutate a shared board or move a shared piece, or later tests would see the change. Your functions are read-only on `B` (`move_to` returns a new board), so this is safe for now — but it is the reason the repeated-inside-the-test style is the safer default.

If you do it, it's a one-off edit: move each board's setup lines to the top, delete them from the tests, run pytest. Want to do that now or leave it?

Skipped: I didn't move anything. Risk: if a future test mutates a shared board, later tests fail in confusing ways.

---
---


Yes — `B2` works for row 5 too. `q` is a white queen at `(0,0)` ringed by six black spiders; `B7` was the same shape with the colours swapped. `generate_move` only looks at occupied cells and the hive, not at sides, and I just ran it: `q.generate_move(B2)` → `None`.

So the row 5 assert can be:

```python
assert q.generate_move(B2) is None
```

using the `q` and `B2` from `test_is_surrounded` — but only if they're defined at module level (visible in every test). Otherwise you still need the 7 lines inside `test_queen_generate_move`, and then `B2` saves nothing over `B7` except that the name is already familiar.

One naming warning if you share boards: `test_can_step` has its own `B3`, `test_is_surrounded` has a different `B3`, and `test_queen_generate_move` uses `B4`, `B6`, `B7`. If the boards go module-level, give each shape one name (B1, B2, B3, B4) so no two tests mean different things by the same name.

Skipped: I didn't edit the test file. Risk: none.

---
---


As the file stands, yes. `q` and `B2` are local to `test_is_surrounded` — nothing outside that function can see them, so `test_queen_generate_move` has to define its own surrounded board (copy those 7 lines) or use `B7` as you already have it.

The only way to skip the re-definition is the module-level move we just talked about: define the boards once at the top of `test_hive.py`, delete the local copies, and every test sees the same names.

Skipped: nothing. Risk: none.

---
---


Done. In `test_queen_generate_move` I replaced the `bq7`/`B7` lines with the `B2` ring copied from `test_is_surrounded` (same names: `q`, `r1`–`r6`, `B2`), and the assert is now:

```python
    # surrounded queen: all six neighbours occupied, so no move
    assert q.generate_move(B2) is None
```

`python -m pytest` → **14 passed**. Worksheet 17 §4 updated to match.

Skipped: the `B2` lines are still local to this test (copied, not shared) — that's the same-file copy you asked for. Risk: none.

---
---


Fair point from Codio AI — the brief's own example uses `in` for exactly this reason. Changed both asserts on the desktop copy:

```python
    # brief example: bq1 has two legal moves, either [(0,2)] or [(1,0)] is fine
    assert bq1.generate_move(B1) in [[(0, 2)], [(1, 0)]]
    ...
    # wq4: three neighbours occupied, the legal moves are (-1,0) and (1,-1)
    assert wq4.generate_move(B4) in [[(-1, 0)], [(1, -1)]]
```

`python -m pytest` → **14 passed**. The `None` asserts are unchanged — there's only one possible answer for those.

Make the same two-line change in your Codio copy of `test_hive.py` (I can only edit the desktop one). Worksheet 17 §4 is updated.

Skipped: nothing else. Risk: none — any other legal move the tests don't list would fail, but those two boards have only two legal cells each.

---
---
