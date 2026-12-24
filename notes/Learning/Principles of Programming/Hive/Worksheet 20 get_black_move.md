---
topic: "Hive project — get_black_move"
lecture: "Brief hint: use `generate_move`; [[43 Polymorphism]]; tuples [[08 Dictionaries, tuples and strings]]; `None` as 'no value' [[44 Extra features of classes]] (00:08:05)"
source: "Project brief: get_black_move"
format: "cut depth (project-2 Schedule): one case → skeleton → tests table"
---
# Worksheet 20 — get_black_move
Back to [[project-2]] · previous: [[Worksheet 19 exists_white_move]]
## 1. The contract in one line
```python
def get_black_move(B: Board) -> tuple[Piece, Steps] | None:
    '''finds a black piece that has a legal move and the steps of the move'''
```
**Plain words:** the same loop as `exists_white_move`, with two differences: it looks at **black** pieces, and instead of `True` it hands back **which piece moves and its steps**, as a pair `(piece, steps)`. If no black piece has a move, it returns `None`.

The brief's own example: `get_black_move(B1) in [(bq1, [(0,2)]), (bq1, [(1,0)])]`.
## 2. One case
Board `B1 = [ws1, bq1, ws2, bs1, wq1]`:
| piece | black? | `generate_move(B1)` |
|---|---|---|
| `ws1` | no | skipped |
| `bq1` | yes | `[(0,2)]` — a move, so stop and return the pair `(bq1, [(0,2)])` |
## 3. Skeleton — fill the `?` in `hive.py` (replace the stub)
```python
def get_black_move(B: Board) -> tuple[Piece, Steps] | None:
  for p in B:
    if p.side == ?1:
      steps = p.generate_move(B)
      if steps != ?2:
        return (?3, ?4)
  return None
```
- `generate_move` is called **once** per piece and its answer is stored in `steps`. Calling it again to get the steps would repeat the whole search (Battleships checklist: store a repeated result).
- The return value is a tuple of two things: the piece, then its steps.
## 4. Tests — the calls are picked, you fill "expected" and type them
Pieces as before (`ws1`, `wq1`, `ws2`, `bs1`, `bq1`); the other boards are built inside the test.
| # | call | expected |
|---|---|---|
| 1 | `get_black_move([ws1, bq1, ws2, bs1, wq1])` (the brief's `B1`) | `in [(bq1, [(0,2)]), (bq1, [(1,0)])]` (the brief's own assert) |
| 2 | `get_black_move([ws1, bs1, bq1, ws2, wq1])` (black spider first: it is stuck, so the loop must go on to `bq1`) | ? |
| 3 | `get_black_move(ring2)`, `ring2 = [Queen(0,0,False)]` + six **white** spiders at `(1,0), (0,1), (-1,1), (-1,0), (0,-1), (1,-1)` (black queen surrounded) | ? |
| 4 | `get_black_move([Queen(0,0,True), Spider(1,0,True)])` (no black pieces) | ? |
| 5 | `get_black_move([s, Queen(1,0,True)])`, `s = Spider(0,0,False)` (a black spider next to a white queen) | `in [(s, [(0,1),(1,1),(2,0)]), (s, [(1,-1),(2,-1),(2,0)])]` |
## Done
- 24/12: worksheet built (cut depth). Blanks `?1 = False`, `?2 = None`, `?3 = p`; `?4` first said `S` twice (not a name in this function), fixed by pointing at `steps = ...` on the line above. Function typed; tutor-run check: `B1` → `(bq1, [(0,2)])`, no black pieces → `None`.
- 24/12: `test_get_black_move` typed (5 asserts). Slips: row 3 ring copied with the sides unflipped (black spiders could move, test failed correctly) and an edit not saved on the first retry; row 2 own board `[bs1, wq1, ws2, ws1, bq1]` (fine). Comments updated by tutor. `python -m pytest`: **17 passed**.


I added comments above each assert in `test_exists_white_move`. `python -m pytest` still gives 16 passed.

Next is `get_black_move`. Worksheet 20 is linked: open `Hive/Worksheet 20 get_black_move.md`.

**The contract:** `get_black_move(B)` returns a pair `(piece, steps)`: a black piece that has a legal move, and that move. If no black piece has one, it returns `None`.

**In plain words:** it is the same loop as `exists_white_move`, with two differences. It looks at the **black** pieces, and instead of `True` it hands back the piece together with its steps.

**One case:** on `B1`, `ws1` is white, so skip it. `bq1` is black and `bq1.generate_move(B1)` returns `[(0,2)]`, so the answer is `(bq1, [(0,2)])`. That is the brief's own example.

**Skeleton to type into `hive.py`, replacing the stub:**

```python
def get_black_move(B: Board) -> tuple[Piece, Steps] | None:
  for p in B:
    if p.side == ?1:
      steps = p.generate_move(B)
      if steps != ?2:
        return (?3, ?4)
  return None
```

`steps` stores the answer so `generate_move` runs only once per piece.

**Question 1:** `p.side` is `True` for White. What goes in `?1` so the loop looks only at black pieces, and what goes in `?2`?

---
---


Yes, `?1 = False`.

```python
    if p.side == False:
      steps = p.generate_move(B)
      if steps != ?2:
        return (?3, ?4)
```

You haven't answered `?2` yet. `steps` holds what `generate_move` returned, which is either a list of steps or a "no move" value. What goes in `?2` so the `if` is true only when the piece has a move?

---
---


`?2 = None` is right, and so is `?3 = p`, the black piece that has the move.

`?4` isn't `S`. In this function the variable that holds the steps is the one on the line above, `steps = p.generate_move(B)`. There is no variable called `S` here, so Python would raise a `NameError`. `S` is the parameter name inside `can_follow_steps`.

```python
        return (p, ?4)
```

Which variable name goes in `?4`?

---
---


Not quite, and I think my wording was the problem. Here is the function with the line numbered, so you can pick the name from it:

```python
1  def get_black_move(B: Board) -> tuple[Piece, Steps] | None:
2    for p in B:
3      if p.side == False:
4        steps = p.generate_move(B)
5        if steps != None:
6          return (p, ?4)
7    return None
```

Line 4 gives a name to the answer of `generate_move`: the name on the **left** of the `=`. Line 3 names the piece `p`. Python only knows names that were created earlier in the function: `B`, `p` and one more.

Trace for `B1`: when `p` is `bq1`, line 4 stores `[(0,2)]` under a name. Line 6 must return `(bq1, [(0,2)])`.

Look at the left of the `=` on line 4. What is the name there?

---
---


Yes, `?4 = steps`, the name on the left of the `=` on line 4.

```python
def get_black_move(B: Board) -> tuple[Piece, Steps] | None:
  for p in B:
    if p.side == False:
      steps = p.generate_move(B)
      if steps != None:
        return (p, steps)
  return None
```

Type it into `hive.py`, replacing the stub. Tell me when it's in and I'll run a check.

---
---


The function is correct. On `B1` it returns `(bq1, [(0,2)])`, which is the brief's example. With no black pieces it returns `None`. `python -m pytest` still gives 16 passed.

Now the tests. The calls are in §4 of Worksheet 20. Rows 1 and 5 are already given as two-answer asserts, so you fill in rows 2, 3 and 4.

| #   | call                                                                                                          | expected |
| --- | ------------------------------------------------------------------------------------------------------------- | -------- |
| 2   | `get_black_move([ws1, bs1, bq1, ws2, wq1])`, black spider first (it's stuck, so the loop must go on to `bq1`) | ?        |
| 3   | `get_black_move(ring2)`, a black queen at `(0,0)` with six **white** spiders around it                        | ?        |
| 4   | `get_black_move([Queen(0,0,True), Spider(1,0,True)])`, no black pieces                                        | ?        |

**Question 2:** what is the expected value for row 4, where there are no black pieces?

---
---


Here is the function:

```python
def get_black_move(B: Board) -> tuple[Piece, Steps] | None:
  for p in B:
    if p.side == False:
      steps = p.generate_move(B)
      if steps != None:
        return (p, steps)
  return None
```

| Line | What it does |
|---|---|
| `def get_black_move(B: Board) -> tuple[Piece, Steps] | None:` | It takes the board. The return type says it gives back either a pair (a `Piece` and its `Steps`) or `None`. |
| `for p in B:` | Visit every piece in list order. `p` is the current piece. |
| `if p.side == False:` | Skip White. `p.side` is `False` for Black, so only black pieces go inside the `if`. |
| `steps = p.generate_move(B)` | Ask the piece for a move and store the answer under the name `steps`. The answer is a list of steps, or `None`. Storing it means `generate_move` runs once per piece. Without the name, you'd have to call it again on the `return` line to get the steps, and the whole search would repeat. |
| `if steps != None:` | `None` means no move, so `!= None` means the piece has one. |
| `return (p, steps)` | Stop the whole function and hand back a **tuple**: the piece first, then its steps. `main` needs both, to know which piece to move and where. |
| `return None` | This line is outside the loop, so it runs only when no black piece had a move. |

**On `B1`:**
- `ws1` is white, so skip it.
- `bq1` is black, and `steps` becomes `[(0,2)]`. That isn't `None`, so the function returns `(bq1, [(0,2)])`.

**Differences from `exists_white_move`:**

| | `exists_white_move` | `get_black_move` |
|---|---|---|
| looks at | White (`side == True`) | Black (`side == False`) |
| stores the answer? | no, only checks `!= None` | yes, in `steps`, because it must return it |
| returns | `True` / `False` | `(piece, steps)` / `None` |

The tuple comes from lecture 08 (tuples). `==` on a tuple compares each part, so `(bq1, [(0,2)]) == (bq1, [(0,2)])` is `True`. That is how the brief's assert works. Two different pieces would only match if they were the same object.

**Question 2:** what is the expected value for row 4, `get_black_move([Queen(0,0,True), Spider(1,0,True)])`, where there are no black pieces?

---
---


Yes, the idea is the same as `test_exists_white_move`, and the boards are mostly reused. The difference is that the expected values are the `(piece, steps)` pair or `None`, instead of `True` or `False`.

| `exists_white_move` row | `get_black_move` row |
|---|---|
| 1. `B1`, `ws1` has a move → `True` | 1. `B1`, `bq1` has a move → the pair `(bq1, [(0,2)])` or `(bq1, [(1,0)])` |
| 2. stuck pieces first → `True` | 2. black spider first, stuck → the pair for `bq1` |
| 3. surrounded white queen → `False` | 3. surrounded black queen → `None` |
| 4. no white pieces → `False` | 4. no black pieces → `None` |
| 5. white spider is the link → `False` | 5. a black spider next to a white queen → a pair with `s` |

- **Rows 1, 2 and 5** return a pair, so you assert with `in [(...), (...)]`, as the brief does. Row 2 has the same two answers as row 1.
- **Rows 3 and 4** return `None`, so you assert with `is None`, as in `test_spider_generate_move`.
- **Row 3** needs its own board `ring2`: a black queen at `(0,0)` with six white spiders around it. Copy the ring from your last test and flip the sides: `Queen(0,0,False)` and six `Spider(...,True)`.
- **Row 5** needs `s = Spider(0,0,False)`. Then `s` is black, and the expected pair is `(s, [...])`.

**Question 2:** what is the expected value for row 4, `get_black_move([Queen(0,0,True), Spider(1,0,True)])`, where there are no black pieces?

---
---


It's going well, and the file runs: `python -m pytest` gives 17 passed. Here is what I see in the test so far:

| line | status |
|---|---|
| 337 (row 1) | Right. It is the brief's own assert. |
| 339 (row 2) | Right. Your own order, `bs1` first and `bq1` last, tests the same thing as my row 2 (the loop must go on past a stuck black spider). |
| 340–348 (the `ring` board) | This is the wrong ring for `get_black_move`. It is a **white** queen with **black** spiders, copied from `exists_white_move`. Row 3 needs the reverse: a **black** queen at `(0,0)` with six **white** spiders. |
| 349–350 | The comment says "black queen is surrounded", but the assert is my row 2 again (`[ws1, bs1, bq1, ws2, wq1]`). It repeats line 339 and doesn't test row 3. |
| rows 4 and 5 | Not typed yet. |

To fix row 3, change the ring so the queen is `Queen(0, 0, False)` and the six spiders are `Spider(..., True)`. Then replace line 350 with an assert that this board gives `None`:

```python
    assert get_black_move(B2) is None
```

Then type rows 4 and 5:
- **Row 4:** no black pieces. The expected value is `None`, so `is None`.
- **Row 5:** `s = Spider(0,0,False)`, board `[s, Queen(1,0,True)]`, expected `in [(s, [(0,1),(1,1),(2,0)]), (s, [(1,-1),(2,-1),(2,0)])]`.

Tell me when it's typed.

---
---


The test failed, and that is correct: it caught a mistake in the test board. Pytest shows that a black spider found a move, `(1,1), (0,2), (-1,2)`. Here is what's wrong:

| line | problem | fix |
|---|---|---|
| 340–348 | The ring is still a white queen with black spiders, so the black spiders can move and `get_black_move` finds one. | Flip the sides. `q` becomes `Queen(0, 0, False)`, and `r1` to `r6` become `Spider(..., True)`. Then no black piece can move. |
| 340, 349 | The comments describe the old ring. | Say a black queen surrounded by six white spiders, so Black has no move. |
| 351–353 | This is row 5, and the assert is right. The comment on line 352 is stale. It describes the spider linking two queens, which is a different test. | Change it to: the black spider is next to a white queen, so it can walk round it either way. |
| (missing) | Row 4, with no black pieces, is not typed yet. | `assert get_black_move([Queen(0,0,True), Spider(1,0,True)]) is None` |

After the fixes the test should have five asserts:
1. `B1`
2. black spider first
3. surrounded black queen
4. no black pieces
5. black spider next to a white queen

Fix the ring first. Tell me when it's done and I'll run `python -m pytest`.

---
---


Lines 341 to 347 in `test_hive.py`.

| line | now | change to |
|---|---|---|
| 341 | `q = Queen(0, 0, True)` | `q = Queen(0, 0, False)` |
| 342 | `r1 = Spider(1, 0, False)` | `r1 = Spider(1, 0, True)` |
| 343 | `r2 = Spider(0, 1, False)` | `r2 = Spider(0, 1, True)` |
| 344 | `r3 = Spider(-1, 1, False)` | `r3 = Spider(-1, 1, True)` |
| 345 | `r4 = Spider(-1, 0, False)` | `r4 = Spider(-1, 0, True)` |
| 346 | `r5 = Spider(0,-1 ,False)` | `r5 = Spider(0,-1 ,True)` |
| 347 | `r6 = Spider(1, -1, False)` | `r6 = Spider(1, -1, True)` |

The last argument is the side. `True` is White and `False` is Black, so every `True` becomes `False` and every `False` becomes `True`.

Lines 340 and 349 are comments. Update them to say it's a black queen surrounded by six white spiders.

After that, add row 4 after line 350:

```python
    assert get_black_move([Queen(0,0,True), Spider(1,0,True)]) is None
```

Tell me when it's done.

---
---


Row 4 is in, but lines 341 to 347 on disk are unchanged. The ring still reads:

```python
    q = Queen(0, 0, True)
    r1 = Spider(1, 0, False)
    ...
    r6 = Spider(1, -1, False)
```

That is still a white queen with black spiders, so `get_black_move(B2)` still finds a black spider that can move. It's the same failure as before.

Two possible causes:
- You made the flip in the editor but didn't save. Press Ctrl+S.
- You edited a different copy, such as the Codio one.

The version I'm running is `C:\Users\suraj\Documents\project-ii\test_hive.py`.

Check lines 341 to 347 in that file. They should look like this:

```python
    q = Queen(0, 0, False)
    r1 = Spider(1, 0, True)
    r2 = Spider(0, 1, True)
    r3 = Spider(-1, 1, True)
    r4 = Spider(-1, 0, True)
    r5 = Spider(0,-1 ,True)
    r6 = Spider(1, -1, True)
```

Tell me when they do and I'll run `python -m pytest`.

---
---


Pytest prints the source it ran, and your paste shows the ring unchanged:

```
q = Queen(0, 0, True)
r1 = Spider(1, 0, False)
```

So the flip is still not in the file. Here is a number check that shows why it matters:
- Right now the queen is `True`, which is White. The six spiders are `False`, which is Black.
- `get_black_move` looks at the black pieces, and those are the six spiders.
- One of them has a legal move, `(1,1), (0,2), (-1,2)`, so the function returns it and not `None`.
- For `None`, **no black piece may have a move**. The black piece must be the surrounded queen, and the spiders must be white.

Only the last argument in each line changes, and `True` and `False` swap:

```
q  = Queen(0, 0, True)      →  Queen(0, 0, False)
r1 = Spider(1, 0, False)    →  Spider(1, 0, True)
```

Do the same for `r2` to `r6`. The coordinates stay as they are.

Make the seven edits, press Ctrl+S, and run `python -m pytest`. If it still fails, paste the output and I'll look again.

---
---


Rule 8 of `read_board` is small, but it has a catch.

**The rule (brief):** a file is invalid if neither White nor Black has a legal move. `read_board` must then raise `IOError`.

**Skeleton.** Put it in `read_board` after the `is_one_hive` check and before `return B`:

```python
  if not exists_white_move(B) and get_black_move(B) == ?1:
    raise IOError("neither side has a legal move")
```

**Question 1:** what goes in `?1`? Remember what `get_black_move` returns when Black has no move.

**The catch:** I tried to build a file that is valid for rules 1 to 7 and that fails only rule 8. I couldn't find one. I checked every layout on a small board of up to 19 cells and tried 250,000 random layouts on larger boards. In every one, some piece could still move.

Rule 8 is still in the spec, so we write it. I don't expect to be able to write a file that triggers it. If that's right, `test_read_board` has nothing to add for it. It already has 9 rows, and the brief needs at least 5.

---
---


Right, `?1 = None`.

```python
  if not exists_white_move(B) and get_black_move(B) == None:
    raise IOError("neither side has a legal move")
```

This goes in `read_board`, after the `is_one_hive` check and before `return B`. The order matters: rule 8 calls the move functions, and they only make sense on a board that is already one hive.

Type it in and tell me when it's done. I'll then run `python -m pytest` to check that all 17 tests still pass, including `test_read_board`.

---
---
