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
| 1 | `wq4.can_follow_steps([(-1,0)], B4)` | ? |
| 2 | `wq1.can_follow_steps([(0,-1)], B1)` | ? |
| 3 | `wq1.can_follow_steps([(-1,1)], B1)` | ? |
| 4 | `wq4.can_follow_steps([(-1,0),(0,-1)], B4)` | ? |
| 5 | `wq1.can_follow_steps([], B1)` | ? |
## Done
- 20/12 evening: worksheet built (cut depth) and linked. Blanks answered: `?1 = 1` (Rule 3), `?2 = self` (the piece lifted), `?3 = rest` — all first try. Line-by-line explanation given on request. Function **not typed yet**; §4 expected values not filled.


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
