---
topic: "Hive project — Piece.can_step"
lecture: "[[03 Conditions]] (if, and, not); [[10 Codio - cross_check]] (loop + return); [[01 Simple data types]] (`%` remainder, 00:11:17–00:11:28); uses piece_at; rules from [[Worksheet 00 the game]] Parts 3a–3b"
source: "Project brief: Rule0, Rule1 (Freedom to Move), Piece.can_step"
format: "cut depth (project-2 Schedule): one case → skeleton → tests table"
---
# Worksheet 09 — Piece.can_step

Back to [[project-2]] · previous: [[Worksheet 08 is_surrounded]]

## 1. The contract in one line

```python
def can_step(self, from_x, from_y, to_x, to_y, B) -> bool:
    '''checks if this piece could make a step to the cell (to_x, to_y)
    if it was in the cell (from_x, from_y) on B instead of where it is now,
    respecting Rule0 and Rule1'''
```

**Plain words:** one step from `from` to `to` is allowed when all four hold:

| check | from | in plain words |
|---|---|---|
| a | Rule0 | `to` is empty |
| b | Rule0 | some piece **other than this one** touches `to` (this piece is lifted, so it doesn't count) |
| c | step | `to` is one of the six neighbours of `from` |
| d | Rule1 | the two "gate posts" (the cells touching both `from` and `to`) are not **both** occupied by other pieces |

Gate posts ([[Worksheet 00 the game]] Part 3b): list the six directions **going round** — E, NE, NW, W, SW, SE. The posts of a step are the two directions **either side** of it in that list. Brief: *"cannot step to the west if … north west and south west are occupied"* — W sits between NW and SW.

## 2. One case (the only question before the code)

```
  . s q      ← y = 1
 Q S .       ← y = 0
S . .        ← y = -1
```

Can `bq1` step from `(1, 1)` to `(2, 1)` (east)? Which of checks a–d fails? **b** ✅ — the only piece touching `(2, 1)` is `bq1` itself at `(1, 1)`, and it is lifted, so it doesn't count.

## 3. Skeleton — fill the `?` in `hive.py`

```python
  def can_step(self, from_x : int, from_y : int, to_x : int, to_y : int, B: Board) -> bool:
    dirs = [(1,0), (0,1), (-1,1), (-1,0), (0,-1), (1,-1)]
    # a: to is empty
    t = piece_at(to_x, to_y, B)
    if t != None and t != ?:
      return False
    # b: another piece touches to
    touching = False
    for d in dirs:
      p = piece_at(to_x + d[0], to_y + d[1], B)
      if p != None and p != ?:
        touching = ?
    if not touching:
      return False
    # c + d: find the step's direction, then its two posts
    for i in range(6):
      if dirs[i] == (to_x - from_x, to_y - from_y):
        a = piece_at(from_x + dirs[i-1][0], from_y + dirs[i-1][1], B)
        b = piece_at(from_x + dirs[(i+1) % 6][0], from_y + dirs[(i+1) % 6][1], B)
        if a != None and a != self and b != None and b != self:
          return ?
        return ?
    return ?        # c failed: to is not a neighbour of from
```

**Typed into `hive.py` (15/12), two typos found on review:** line 24 used `from_x/from_y` instead of `to_x/to_y` (check b must look around `to`); line 31 used `dirs[i+1][0]` instead of `dirs[i-1][0]` (wrong post, and `IndexError` at `i = 5`).

**Blanks (15/12):** `?1 self` ✅ · `?2 self` ✅ · `?3 True` (first said False; fixed after seeing `touching` starts False) · `?4 False` ✅ · `?5 True` ✅ · `?6 False` ✅

Why `dirs[i-1]` and `dirs[(i+1) % 6]`: the posts are the list neighbours either side. For `i = 0` (E), `i-1` is `-1` → the last item (SE); for `i = 5` (SE), `(5+1) % 6` is `0` → back to E. Negative index: [[07 Lists and sets]]; `%`: [[01 Simple data types]].

> [!note] Not from the lecture
> `t != self` in check a lets a piece "step" onto its own real cell, which only matters for the Spider later. The brief doesn't say; it is my reading of "instead of where it is now".

## 4. Tests — the calls are picked, you fill "expected" and type them

Board B3 is the brief's Rule1 example; the mover `m = Spider(-1,0,True)` and five more white spiders at (-1,1), (0,1), (1,0), (0,-1), (1,-1).

| # | call | expected |
|---|---|---|
| 1 | `bq1.can_step(1, 1, 1, 0, B1)` | True — a–d all pass |
| 2 | `bq1.can_step(1, 1, 2, 1, B1)` | False — b fails (§2) |
| 3 | `bq1.can_step(1, 1, 0, 1, B1)` | False — a fails, `bs1` on (0,1) (first guessed True) |
| 4 | `bq1.can_step(1, 1, 3, 1, B1)` | False — b fails, nothing touches (3,1) |
| 5 | `m.can_step(-1, 0, 0, 0, B3)` | False — d fails, both posts (-1,1) and (0,-1) occupied |


I ran it myself and got **6 passed**. Your test matches the table, and `B3` correctly leaves out `r1`. Worksheet 08 is done, and I've marked it ✅ in `project-2.md`.

Next is **Worksheet 09 `can_step`**. I've linked it, so open **Learning/Principles of Programming/Hive/Worksheet 09 can_step** in Obsidian.

**The contract:** one step from `from` to `to` is allowed only when all four checks pass:

| check | in plain words |
|---|---|
| a | `to` is empty |
| b | some piece **other than this one** touches `to` |
| c | `to` is one of the six neighbours of `from` |
| d | the two "gate posts" (the cells touching both `from` and `to`) are not **both** occupied |

```
  . s q      ← y = 1
 Q S .       ← y = 0
S . .        ← y = -1
```

**Can `bq1` step from `(1, 1)` to `(2, 1)` (east)? Which of checks a–d fails?**


## Done (15/12)

`can_step` in `Piece`, `test_can_step` typed (5 asserts). `python -m pytest`: **7 passed** (tutor-run).

---
I haven't committed anything yet. I'll commit and push the notes at the end of the session, leaving out the older uncommitted worksheet changes.

---
---


Correct, it fails check b. The only piece next to `(2, 1)` is `bq1` itself at `(1, 1)`. It's the piece being lifted, so it doesn't count. That's why the code has to skip `self`.

Here's the skeleton. I've numbered the blanks, and some can be filled from your answer above:

```python
  def can_step(self, from_x : int, from_y : int, to_x : int, to_y : int, B: Board) -> bool:
    dirs = [(1,0), (0,1), (-1,1), (-1,0), (0,-1), (1,-1)]
    # a: to is empty
    t = piece_at(to_x, to_y, B)
    if t != None and t != ?1:
      return False
    # b: another piece touches to
    touching = False
    for d in dirs:
      p = piece_at(to_x + d[0], to_y + d[1], B)
      if p != None and p != ?2:
        touching = ?3
    if not touching:
      return False
    # c + d: find the step's direction, then its two posts
    for i in range(6):
      if dirs[i] == (to_x - from_x, to_y - from_y):
        a = piece_at(from_x + dirs[i-1][0], from_y + dirs[i-1][1], B)
        b = piece_at(from_x + dirs[(i+1) % 6][0], from_y + dirs[(i+1) % 6][1], B)
        if a != None and a != self and b != None and b != self:
          return ?4
        return ?5
    return ?6        # c failed: to is not a neighbour of from
```

**Start with checks a and b: what goes in `?1`, `?2` and `?3`?**

---
---


`?1 = self` and `?2 = self` are right. Both skip the piece that is moving.

`?3` isn't right yet. Look at how `touching` is used:

```python
    touching = False
    for d in dirs:
      p = piece_at(to_x + d[0], to_y + d[1], B)
      if p != None and p != self:
        touching = ?3
    if not touching:
      return False
```

`touching` already starts as `False`. The `if` line runs when the loop finds a real piece that isn't `self` next to `to`.

**When that happens, what should `touching` become?**

---
---


Yes, `True`. Once one other piece touches `to`, check b passes. Checks a and b are now done:

```python
    if t != None and t != self:
      return False
    ...
      if p != None and p != self:
        touching = True
```

Now the last part, checks c and d:

```python
    for i in range(6):
      if dirs[i] == (to_x - from_x, to_y - from_y):   # c: the step is one of the six directions
        a = piece_at(... post on one side ...)
        b = piece_at(... post on the other side ...)
        if a != None and a != self and b != None and b != self:
          return ?4    # both gate posts occupied
        return ?5      # passed c and d
    return ?6          # c failed: to is not a neighbour of from
```

**What goes in `?4`, `?5` and `?6`?**

---
---


All three are right:
- `?4 = False`: both gate posts are occupied, so the piece can't squeeze through.
- `?5 = True`: the step passed every check.
- `?6 = False`: the loop never matched a direction, so `to` isn't next to `from`.

Here's the full method with the blanks filled:

```python
  def can_step(self, from_x : int, from_y : int, to_x : int, to_y : int, B: Board) -> bool:
    dirs = [(1,0), (0,1), (-1,1), (-1,0), (0,-1), (1,-1)]
    t = piece_at(to_x, to_y, B)
    if t != None and t != self:
      return False
    touching = False
    for d in dirs:
      p = piece_at(to_x + d[0], to_y + d[1], B)
      if p != None and p != self:
        touching = True
    if not touching:
      return False
    for i in range(6):
      if dirs[i] == (to_x - from_x, to_y - from_y):
        a = piece_at(from_x + dirs[i-1][0], from_y + dirs[i-1][1], B)
        b = piece_at(from_x + dirs[(i+1) % 6][0], from_y + dirs[(i+1) % 6][1], B)
        if a != None and a != self and b != None and b != self:
          return False
        return True
    return False
```

It goes in `Piece`, replacing the `'''implement according to specification'''` line under `def can_step`.

**Type it into `hive.py` and tell me when it's in.** I'll check it, and then we'll do the tests table.

---
The lecture doesn't cover the `t != self` part of check a. It's my reading of "instead of where it is now" in the brief, and the worksheet marks it that way.

---
---


I read your `hive.py`. Here's the explanation line by line, using your line numbers. Two lines don't match the skeleton, and I've marked them ⚠️.

**Setup**
- **18** `dirs = [...]`: the six directions in order going round: E, NE, NW, W, SW, SE. Their order matters for check d.

**Check a: `to` must be empty**
- **19** `t = piece_at(to_x, to_y, B)`: whatever is on the target cell, or `None`.
- **20–21** If there's a piece there and it isn't this one, the step is blocked: `return False`.

**Check b: something else must touch `to`**
- **22** `touching = False`: assume nothing touches until a piece is found.
- **23–24** Loop over the six neighbours **of `to`**.
  ⚠️ Your line 24 has `from_x + d[0], from_y + d[1]`. That looks around `from`, not `to`.
- **25–26** If a real piece other than `self` is found, set `touching = True`.
- **27–28** If none was found after the loop, the piece would be floating: `return False`.

**Check c: `to` must be one step from `from`**
- **29–30** `(to_x - from_x, to_y - from_y)` is the step as an `(x, y)` change. If it equals `dirs[i]`, then `i` is the step's direction.

**Check d: the gate posts**
- **31** `a` = the post one place **before** `i` in the list: `dirs[i-1]`. When `i = 0`, `-1` gives the last item (lecture 07).
  ⚠️ Your line 31 has `dirs[i+1][0]` for x and `dirs[i-1][1]` for y. That mixes the two posts, and when `i = 5` the index `dirs[6]` crashes.
- **32** `b` = the post one place **after** `i`. `% 6` wraps 6 back to 0 (lecture 01).
- **33–34** If both posts hold other pieces, the gap is too narrow: `return False`.
- **35** Otherwise the step passed every check: `return True`.
- **36** The loop never matched a direction, so `to` isn't a neighbour of `from`: `return False`.

`pytest` still says 6 passed, because nothing tests `can_step` yet. That's what the tests table is for.

**Fix lines 24 and 31 so they match the explanation above, and tell me when they're done.**

---
---


Both lines are fixed now:

```python
      p = piece_at(to_x + d[0], to_y + d[1] , B)                  # 24 ✅ looks around `to`
        a = piece_at(from_x + dirs[i-1][0], from_y +dirs[i-1][1], B)   # 31 ✅ both use i-1
```

Now the tests (§4 of the worksheet). The board is the same:

```
  . s q      ← y = 1
 Q S .       ← y = 0
S . .        ← y = -1
```

| #   | call                           | expected |
| --- | ------------------------------ | -------- |
| 1   | `bq1.can_step(1, 1, 1, 0, B1)` | True     |
| 2   | `bq1.can_step(1, 1, 2, 1, B1)` | ?        |
| 3   | `bq1.can_step(1, 1, 0, 1, B1)` | ?        |
| 4   | `bq1.can_step(1, 1, 3, 1, B1)` | ?        |
| 5   | `m.can_step(-1, 0, 0, 0, B3)`  | ?        |

**Row 1: `bq1` steps from `(1, 1)` to `(1, 0)` (south-west). True or False?** Go through checks a to d. The gate posts are W and SE of `(1, 1)`.

---
---


No need to apologise. Here it is again from a different angle: first the big picture, then each block, then your own case traced through it.

**Big picture.** The method is four checks in a row. Each one can stop the function early with `return False`. `return True` only runs if the step gets through all of them. It's the same idea as `is_surrounded`: return the moment something fails.

```
from ──► a: to empty? ──► b: something else touches to? ──► c: one step away? ──► d: gate open? ──► True
              │ no                    │ no                         │ no                │ no
            False                   False                        False               False
```

**Block a (lines 19–21).** Look at the target cell. If another piece is sitting there, the move is blocked.

**Block b (lines 22–28).** Look at the six cells around `to`. If at least one holds a piece that isn't the mover, the piece stays attached to the hive. The mover is skipped because it has been lifted off the board.

**Blocks c + d (lines 29–36).** `(to_x - from_x, to_y - from_y)` is the step written as a direction, for example `(1, 0)` for east. The loop looks for that direction in `dirs`:
- If it's not found, `to` isn't a neighbour, so the function reaches line 36 and returns `False` (check c).
- If it is found at position `i`, the two gate posts are the directions on either side of it in the list, `dirs[i-1]` and `dirs[i+1]`. They're the two cells that touch both `from` and `to`:

```
      post         ← dirs[i-1] from `from`
  from    to       ← dirs[i]
      post         ← dirs[i+1] from `from`
```

  If both posts are occupied, the piece can't squeeze between them, so it returns `False` (check d). Otherwise it returns `True`.

**Trace on your earlier case:** `bq1` from `(1, 1)` to `(2, 1)`.

| block | what it checks | result |
|---|---|---|
| a | `piece_at(2, 1)` | `None`, so it passes |
| b | the six cells around `(2, 1)` | only `(1, 1)` has a piece, and that's `bq1` itself, so `touching` stays `False` |
| b | `if not touching` | `return False`, and the function stops here |

Blocks c and d never run for this case.

**Which part is still unclear: block b, or the gate posts in c + d?** If it all makes sense now, say so and we'll start row 1.

---
---


Here it is line by line. Where a line runs on your earlier case (`bq1` from `(1, 1)` to `(2, 1)` on B1), I've put its actual value in brackets.

```python
17  def can_step(self, from_x, from_y, to_x, to_y, B) -> bool:
```
The method takes the cell the piece starts from, the cell it wants to reach, and the board. `self` is the piece that's moving. [`self` = `bq1`, from `(1,1)`, to `(2,1)`]

```python
18    dirs = [(1,0), (0,1), (-1,1), (-1,0), (0,-1), (1,-1)]
```
The six directions in order going round: E, NE, NW, W, SW, SE.

```python
19    t = piece_at(to_x, to_y, B)
```
Gets whatever piece is on the target cell, or `None` if it's empty. [`t = None`]

```python
20    if t != None and t != self:
21      return False
```
**Check a.** If there's a piece on the target and it isn't the mover, stop with `False`. [`t` is `None`, so it carries on]

```python
22    touching = False
```
**Check b starts.** Assume nothing touches the target until we find something.

```python
23    for d in dirs:
```
Takes each of the six directions in turn.

```python
24      p = piece_at(to_x + d[0], to_y + d[1], B)
```
Gets the piece on one neighbour **of the target**. [the six neighbours of `(2,1)`: only `(1,1)` has a piece, `bq1`]

```python
25      if p != None and p != self:
26        touching = True
```
If that neighbour holds a piece that isn't the mover, the target is attached to the hive. [`p` is `bq1` = `self`, so it's skipped. `touching` stays `False`]

```python
27    if not touching:
28      return False
```
After all six neighbours, if nothing else touched the target, stop with `False`. [this is where your case stops]

```python
29    for i in range(6):
```
**Checks c + d.** `i` goes 0 to 5, one position in `dirs` at a time.

```python
30      if dirs[i] == (to_x - from_x, to_y - from_y):
```
`(to_x - from_x, to_y - from_y)` is the step as a direction. This line asks whether direction number `i` is that step. [it would be `(1, 0)`, which matches `i = 0`, east]

```python
31        a = piece_at(from_x + dirs[i-1][0], from_y + dirs[i-1][1], B)
```
The first gate post: the cell in the direction **just before** `i` in the list, measured from `from`. [`i-1 = -1`, which is the last item, SE `(1,-1)`, so the cell is `(2, 0)`]

```python
32        b = piece_at(from_x + dirs[(i+1) % 6][0], from_y + dirs[(i+1) % 6][1], B)
```
The second gate post: the direction **just after** `i`. The `% 6` makes `i = 5` wrap round to 0. [`i+1 = 1`, NE `(0,1)`, so the cell is `(1, 2)`]

```python
33        if a != None and a != self and b != None and b != self:
34          return False
```
**Check d.** If both posts hold pieces that aren't the mover, the gap is too narrow, so `False`.

```python
35        return True
```
The step direction was found and the gate is open: every check passed.

```python
36    return False
```
The loop went through all six directions without a match, so `to` isn't next to `from`. **Check c** fails.

**Which line, if any, is still unclear?** If none are, say "go" and we'll start row 1 of the tests.

---
---


Row 1. Here's the board again:

```
  . s q      ← y = 1
 Q S .       ← y = 0
S . .        ← y = -1
```

B1 pieces: `ws1 (-1,-1)`, `wq1 (-1,0)`, `ws2 (0,0)`, `bs1 (0,1)`, `bq1 (1,1)`

| # | call | expected |
|---|---|---|
| 1 | `bq1.can_step(1, 1, 1, 0, B1)` | ? |
| 2 | `bq1.can_step(1, 1, 2, 1, B1)` | ? |
| 3 | `bq1.can_step(1, 1, 0, 1, B1)` | ? |
| 4 | `bq1.can_step(1, 1, 3, 1, B1)` | ? |
| 5 | `m.can_step(-1, 0, 0, 0, B3)` | ? |

**Row 1: `bq1` from `(1, 1)` to `(1, 0)`. True or False?** Take the checks one at a time:
- a: is `(1, 0)` empty?
- b: does anything other than `bq1` touch `(1, 0)`?
- c: the step is `(0, -1)`. Is it in `dirs`?
- d: the gate posts are W `(0, 1)` and SE `(2, 0)`. Are both occupied?

---
---


That's right. `(2, 0)` is empty, so the two gate posts aren't both occupied and **d passes**. The other three pass as well:

| check | cell(s) | result |
|---|---|---|
| a | `(1, 0)` | empty ✅ |
| b | neighbours of `(1, 0)` | `bs1` at `(0, 1)` touches it ✅ |
| c | step `(0, -1)` | in `dirs` (SW) ✅ |
| d | posts `(0, 1)` and `(2, 0)` | only `(0, 1)` is occupied ✅ |

**So what does row 1 return, `True` or `False`?**

---
---


Correct, it's `True`, because all four checks pass.

You already answered row 2 at the start (`(2, 1)` fails check b), so it's `False`. I've filled in both rows in §4.

```
  . s q      ← y = 1
 Q S .       ← y = 0
S . .        ← y = -1
```

B1: `ws1 (-1,-1)`, `wq1 (-1,0)`, `ws2 (0,0)`, `bs1 (0,1)`, `bq1 (1,1)`

| # | call | expected |
|---|---|---|
| 1 | `bq1.can_step(1, 1, 1, 0, B1)` | True |
| 2 | `bq1.can_step(1, 1, 2, 1, B1)` | False |
| 3 | `bq1.can_step(1, 1, 0, 1, B1)` | ? |
| 4 | `bq1.can_step(1, 1, 3, 1, B1)` | ? |
| 5 | `m.can_step(-1, 0, 0, 0, B3)` | ? |

**Row 3: `bq1` from `(1, 1)` to `(0, 1)`. True or False, and which check decides it?**

---
---


Not quite. Start with check a and look at the list of B1 pieces:

B1: `ws1 (-1,-1)`, `wq1 (-1,0)`, `ws2 (0,0)`, `bs1 (0,1)`, `bq1 (1,1)`

```python
    t = piece_at(to_x, to_y, B)      # to = (0, 1)
    if t != None and t != self:
      return False
```

**What does `piece_at(0, 1, B1)` return, and what happens on the next line?**

---
---


Right. `bs1` is on `(0, 1)`, so `t` is `bs1`, which isn't `self`, and check a returns `False` straight away.

| # | call | expected |
|---|---|---|
| 1 | `bq1.can_step(1, 1, 1, 0, B1)` | True |
| 2 | `bq1.can_step(1, 1, 2, 1, B1)` | False |
| 3 | `bq1.can_step(1, 1, 0, 1, B1)` | False |
| 4 | `bq1.can_step(1, 1, 3, 1, B1)` | ? |
| 5 | `m.can_step(-1, 0, 0, 0, B3)` | ? |

```
  . s q      ← y = 1
 Q S .       ← y = 0
S . .        ← y = -1
```

**Row 4: `bq1` from `(1, 1)` to `(3, 1)`, two cells east. True or False, and which check stops it first?**

---
---


Correct, it's `False`. `(3, 1)` has no piece next to it at all, so **check b** stops it. Check c would fail too (two cells isn't one step), but b runs first.

Row 5 uses a new board, `B3`. It's the brief's Rule1 example: the mover `m = Spider(-1, 0, True)` plus five more white spiders.

```
  s s .      ← y = 1     (-1,1) (0,1) (1,1)
 m . s       ← y = 0     (-1,0) (0,0) (1,0)
. s s        ← y = -1    (-1,-1) (0,-1) (1,-1)
```

| # | call | expected |
|---|---|---|
| 1 | `bq1.can_step(1, 1, 1, 0, B1)` | True |
| 2 | `bq1.can_step(1, 1, 2, 1, B1)` | False |
| 3 | `bq1.can_step(1, 1, 0, 1, B1)` | False |
| 4 | `bq1.can_step(1, 1, 3, 1, B1)` | False |
| 5 | `m.can_step(-1, 0, 0, 0, B3)` | ? |

**Row 5: `m` steps east from `(-1, 0)` to `(0, 0)`. Its gate posts are NE `(-1, 1)` and SE `(0, -1)`. True or False?**

---
---


Correct: `False`. Checks a, b and c all pass, but both gate posts hold spiders, so **check d** blocks it. This is the only row that tests the gate rule.

You've now covered every check:

| # | call | expected | decided by |
|---|---|---|---|
| 1 | `bq1.can_step(1, 1, 1, 0, B1)` | True | all pass |
| 2 | `bq1.can_step(1, 1, 2, 1, B1)` | False | b |
| 3 | `bq1.can_step(1, 1, 0, 1, B1)` | False | a |
| 4 | `bq1.can_step(1, 1, 3, 1, B1)` | False | b |
| 5 | `m.can_step(-1, 0, 0, 0, B3)` | False | d |

Now type `test_can_step` in `test_hive.py`:

```python
def test_can_step():
    # B1: same five pieces as test_piece_at
    ...
    B1 = [ws1, bq1, ws2, bs1, wq1]
    # B3: the brief's Rule1 board
    m = Spider(-1, 0, True)
    s1 = Spider(-1, 1, True)
    ...                      # s2..s5 at (0,1), (1,0), (0,-1), (1,-1)
    B3 = [m, s1, s2, s3, s4, s5]

    assert bq1.can_step(1, 1, 1, 0, B1) == True
    ...                      # rows 2–5 from the table
```

**Type it, run `python -m pytest`, and tell me how many passed.**

---
---


I ran it as well and got **7 passed**. Your test has all 5 rows and the B3 board is correct. Worksheet 09 is done, and `project-2.md` is updated.

Tonight's plan is finished: `is_surrounded` and `can_step` are both written and tested. The plan said to do `move_to`, `conf2str` and `save_board` next if there's time, otherwise move them to Wed. They don't have worksheets yet, so I'd build one before we start.

**Carry on with `move_to` now, or stop here?** If you stop, I'll write up the session rating and commit and push the notes.

---
---


Good place to stop. You're on track: tonight's two functions are done, and `move_to`, `conf2str` and `save_board` were always planned for Wed if tonight ran short.

**Tonight:**
- `is_surrounded` and `can_step` are written, each with 5 tests. I ran `pytest` myself and got **7 passed**.
- The session rating in `00 Progress.md` is honest. You typed `is_surrounded` correctly first time, and you got rows 4–5 of `can_step` right with the correct reasons. But you needed a lot of help:
  - I gave you the full `can_step` block to type.
  - I gave you all five asserts for `is_surrounded`.
  - I explained `can_step` three times.
  - Your typed `can_step` had two typos (`from`/`to` and `i+1`/`i-1`). Neither you nor pytest caught them; I found them when I read the code.

**Next session (Wed 16):** `move_to`, then `conf2str` and `save_board`. I'll build their worksheets in the same cut-depth format when we start.

The notes are committed and pushed (`d746312`). I left out the older uncommitted changes: Worksheets 05, 06, 07, 29 and the two Data Science practice papers.

---
This closing message gets appended to Worksheet 09 after the commit, so that file will show one small uncommitted change. `project-ii` still has no git commits, so `hive.py` exists only on this disk. I'd make a first commit there soon.

---
---
