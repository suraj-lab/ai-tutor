---
topic: "Hive project — Queen.is_surrounded"
lecture: "[[10 Codio - cross_check]] (return False inside the loop, True after it); [[08 Dictionaries, tuples and strings]] (tuple indexing `d[0]`); uses piece_at ([[Worksheet 03 piece_at]])"
source: "Project brief: Endgame (definition of surrounded); Queen.is_surrounded"
format: "cut depth (project-2 Schedule): one case → skeleton → tests table"
---
# Worksheet 08 — Queen.is_surrounded

Back to [[project-2]] · previous: [[Worksheet 07 coords2rel]]

## 1. The contract in one line

Brief, "Endgame": *"the queen of a side is surrounded if it has some piece (either of the same side or the opposite) in all the cells adjacent to its location."*

**Plain words:** all six neighbours of the queen are occupied → `True`. One empty neighbour is enough for `False`.

## 2. One case (the only question before the code)

```
  . s q      ← y = 1
 Q S .       ← y = 0
S . .        ← y = -1
```

`bq1` is at `(1, 1)`. Is it surrounded? Name one empty neighbour. **No — `(1, 0)` is empty** ✅ (matches `piece_at(1,0,B1) == None` in `test_piece_at`)

## 3. Skeleton — fill the `?` in `hive.py`

The six neighbour changes are the ones from [[Worksheet 01 directions]]. The loop shape is `cross_check`'s: **return `False` the moment something fails, `True` only after the loop** ([[10 Codio - cross_check]]).

```python
  def is_surrounded(self, B: Board) -> bool:
    for d in [(1,0), (0,1), (-1,1), (-1,0), (0,-1), (1,-1)]:
      if piece_at(self.x + ?, self.y + ?, B) == ?:
        return ?
    return ?
```

`d` is one tuple, e.g. `(1, 0)`; `d[0]` is its x change, `d[1]` its y change.

**Written in `hive.py` (15/12) ✅**

```python
  def is_surrounded(self, B: Board) -> bool:
    for d in [(1,0), (0,1), (-1,1), (-1,0), (0,-1), (1,-1)]:
      if piece_at(self.x + d[0], self.y+d[1],B) == None:
        return False
    return True
```

Trace, `bq1` at `(1, 1)` on B1:

| step | `d` | cell checked | `piece_at` | result |
|---|---|---|---|---|
| 1 | `(1,0)` | `(2, 1)` | `None` | `return False` — loop stops |

For `True`, all six rounds must find a piece; only then does the loop end and `return True` run.

## 4. Tests — the calls are picked, you fill "expected" and type them

Extra board for a surrounded queen (type it in the test):

| name | piece | position |
|---|---|---|
| `q` | `Queen(..., True)` | (0, 0) |
| ring | six `Spider(..., False)` | (1,0), (0,1), (-1,1), (-1,0), (0,-1), (1,-1) |

`B2 = [q]` + the six spiders.

| #   | call                                                      | expected |
| --- | --------------------------------------------------------- | -------- |
| 1   | `bq1.is_surrounded(B1)`                                   | False    |
| 2   | `wq1.is_surrounded(B1)`                                   | False    |
| 3   | `q.is_surrounded(B2)`                                     | True     |
| 4   | `q.is_surrounded(B2` with the spider at (1,0) left out`)` | False    |
| 5   | `q.is_surrounded([q])`                                    | False    |

Write each as `assert ... == True` / `== False`, then `python -m pytest`.

`B3 = [q, r2, r3, r4, r5, r6]` — B2 without `r1`, the spider at `(1,0)`. (First guess was r1–r5; corrected after looking at `r1 = Spider(1, 0, False)`.)


The plan is in `project-2.md`. Today is **Tue 15**: work through Worksheet 08 `is_surrounded`, then Worksheet 09 `can_step`, using the cut-depth format. After those come `move_to`, `conf2str` and `save_board` if there's time. If not, they move to Wed. So far `hive.py` has everything up to `coords2rel`, and `pytest` showed 5 passed.

Open in Obsidian: **Learning/Principles of Programming/Hive/Worksheet 08 is_surrounded** (it's linked now).

**The contract:** the queen is surrounded only when all six neighbours are occupied. If even one neighbour is empty, it isn't.

```
  . s q      ← y = 1
 Q S .       ← y = 0
S . .        ← y = -1
```

`bq1` is at `(1, 1)` on B1. **Is it surrounded? Name one empty neighbour as `(x, y)`.**

Once you answer, we go straight to the skeleton with blanks.

---
`git pull` was clean. Six worksheet notes in `ai-tutor` still have uncommitted changes from earlier sessions. Most of it is text the tool appended to the linked notes, and `Worksheet 29` has 355 new lines. These aren't from this session, so I'll leave them out of today's commit unless you tell me to include them. `project-ii` still has no git commits.

---
---


That's correct. `(1, 0)` is empty, and your `test_piece_at` already checks that: `piece_at(1,0,B1) == None`. One empty neighbour is enough for `False`.

Now the skeleton. The loop has the same shape as `cross_check` ([[10 Codio - cross_check]]): return `False` the moment one check fails, and return `True` only after the loop has finished.

```python
  def is_surrounded(self, B: Board) -> bool:
    for d in [(1,0), (0,1), (-1,1), (-1,0), (0,-1), (1,-1)]:
      if piece_at(self.x + ?, self.y + ?, B) == ?:
        return ?
    return ?
```

`d` is a single tuple such as `(1, 0)`. `d[0]` is the x change and `d[1]` is the y change.

**Fill the five `?`s in order** (you can just reply with the five values, or send the lines with `/sd`).

---
I didn't check today whether `Queen` stores its position as `self.x` / `self.y`. The skeleton assumes those names from the constructor worksheet.

---
---


Yes, it's correct. Here's what's in `hive.py`:

```python
  def is_surrounded(self, B: Board) -> bool:
    for d in [(1,0), (0,1), (-1,1), (-1,0), (0,-1), (1,-1)]:
      if piece_at(self.x + d[0], self.y+d[1],B) == None:
        return False
    return True
```

**What each line does:**
- **`for d in [...]`**: `d` takes each of the six direction tuples from Worksheet 01 in turn.
- **`self.x + d[0], self.y + d[1]`**: this gives one neighbour's cell. You add the queen's position to the direction's x and y changes. Getting `d[0]` out of a tuple by index is from lecture 08.
- **`piece_at(...) == None`**: this asks whether the cell is empty. It reuses your Worksheet 03 function.
- **`return False` inside the loop**: one empty neighbour settles it, so the function exits straight away and the rest of the loop never runs.
- **`return True` after the loop**: this line only runs if all six checks found a piece.

These last two lines follow the pattern from `cross_check` (Codio 10).

**Trace on your case:** `bq1` is at `(1, 1)`. The first direction is `(1,0)`, so it checks `(2, 1)`. Nothing is there, so it returns `False` after one round. (`(1, 0)`, the cell you named, is the 5th direction. The loop never gets to it.)

I've added the trace to §3 of the worksheet.

Now the tests (§4). Here's the same board:

```
  . s q      ← y = 1
 Q S .       ← y = 0
S . .        ← y = -1
```

`wq1` is at `(-1, 0)`. **Row 2: what does `wq1.is_surrounded(B1)` return?** (Row 1, `bq1`, is `False` from your answer above.)

---
I checked the code by reading it, not by running it. Your tests in §4 will run it. Small style point I left alone: the spacing around `+` and `,B` isn't consistent.

---
---


Yes, it's `False`, and you've already put it in row 2. Here's why:

`wq1` is at `(-1, 0)`. The loop checks:
1. `(1,0)` gives `(0, 0)`. `ws2` is there, so the loop keeps going.
2. `(0,1)` gives `(-1, 1)`. That cell is empty, so it returns `False`.

The tests table so far:

| # | call | expected |
|---|---|---|
| 1 | `bq1.is_surrounded(B1)` | False |
| 2 | `wq1.is_surrounded(B1)` | False |
| 3 | `q.is_surrounded(B2)` | ? |
| 4 | `q.is_surrounded(B2` without the spider at (1,0)`)` | ? |
| 5 | `q.is_surrounded([q])` | ? |

`B2` is `q = Queen(0, 0, True)` with six black spiders at `(1,0), (0,1), (-1,1), (-1,0), (0,-1), (1,-1)`.

**Row 3: what does `q.is_surrounded(B2)` return?**

---
---


That's correct: `True`. All six neighbours of `(0, 0)` have a spider, so none of the six checks returns `False`. The loop finishes and `return True` runs. This is the only row where that last line is reached.

| # | call | expected |
|---|---|---|
| 1 | `bq1.is_surrounded(B1)` | False |
| 2 | `wq1.is_surrounded(B1)` | False |
| 3 | `q.is_surrounded(B2)` | True |
| 4 | `q.is_surrounded(B2` without the spider at (1,0)`)` | ? |
| 5 | `q.is_surrounded([q])` | ? |

**Row 4: the same ring, but the spider at `(1, 0)` is removed. What does it return?**

---
---


That's correct: `False`. `(1, 0)` is the first direction checked, so it's empty in round 1 and the function returns straight away. This row shows that one empty cell is enough to make it `False`.

| # | call | expected |
|---|---|---|
| 1 | `bq1.is_surrounded(B1)` | False |
| 2 | `wq1.is_surrounded(B1)` | False |
| 3 | `q.is_surrounded(B2)` | True |
| 4 | `q.is_surrounded(B2` without the spider at (1,0)`)` | False |
| 5 | `q.is_surrounded([q])` | ? |

**Row 5: the queen is alone on the board, `[q]`. What does it return?**

---
---


That's correct: `False`. The queen's own cell doesn't count, and all six neighbours are empty, so it returns `False` in round 1. All five expected values are done.

Now type `test_is_surrounded` in `test_hive.py`. It has the same shape as your other tests: build the pieces first, then the asserts.

```python
def test_is_surrounded():
    # B1: same five pieces as test_piece_at
    ...
    B1 = [ws1, bq1, ws2, bs1, wq1]
    # B2: queen at (0,0) + six black spiders in the ring
    q = Queen(0, 0, True)
    r1 = Spider(1, 0, False)
    ...                      # r2..r6 at (0,1), (-1,1), (-1,0), (0,-1), (1,-1)
    B2 = [q, r1, r2, r3, r4, r5, r6]
    B3 = [q, ?, ?, ?, ?, ?]  # B2 without the spider at (1,0)

    assert bq1.is_surrounded(B1) == False
    assert wq1.is_surrounded(B1) == False
    assert q.is_surrounded(B2) == True
    assert q.is_surrounded(B3) == False
    assert q.is_surrounded([q]) == False
```

**Fill the `?`s in `B3`, type the test, run `python -m pytest`, and tell me how many passed.**

---
---


No. Each `?` stands for the name of a piece variable, like `r1`.

`B3` is the ring with one spider removed, the one at `(1, 0)`. You named that spider `r1`. So `B3` holds `q` plus the other five spiders.

```python
    B2 = [q, r1, r2, r3, r4, r5, r6]
    B3 = [q, ?, ?, ?, ?, ?]  # B2 without the spider at (1,0)
```

**Which five names go in the `?` slots?**

---
---


Not quite. Look at the line that creates `r1`:

```python
    r1 = Spider(1, 0, False)
```

`B3` is meant to be the board **without** the spider at `(1, 0)`.

**Should `r1` be in `B3`, and if not, which five names are left?**

---
---


That's right: `B3 = [q, r2, r3, r4, r5, r6]`.

**Now type `test_is_surrounded` into `test_hive.py`, run `python -m pytest`, and tell me how many passed.** It should say **6 passed**: your 5 earlier tests plus this one.

---
---


You're right, they aren't defined yet. You type them yourself inside the test. The skeleton only showed `r1`, and the `...` line stood for the other five:

```python
    r1 = Spider(1, 0, False)
    ...                      # r2..r6 at (0,1), (-1,1), (-1,0), (0,-1), (1,-1)
```

Each one follows the same pattern as `r1`, using the next position from the comment.

**What's the line for `r2`?**

---
---


That's the right position. The full line is:

```python
    r2 = Spider(0, 1, False)
```

`r3` to `r6` follow the same pattern with `(-1,1)`, `(-1,0)`, `(0,-1)` and `(1,-1)`. They're all `False` because they're black spiders.

**Type all six, then `B2`, `B3` and the 5 asserts. Run `python -m pytest` and tell me how many passed.**

---
---

## Done (15/12)

`test_is_surrounded` typed (5 asserts). `python -m pytest`: **6 passed** (tutor-run).
