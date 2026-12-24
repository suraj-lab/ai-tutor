---
topic: "Hive project — exists_white_move"
lecture: "Brief hint: use `generate_move`; [[43 Polymorphism]] (call `generate_move` on any piece without checking its type); loops [[04 Loops]]; `None` as 'no value' [[44 Extra features of classes]] (00:08:05)"
source: "Project brief: exists_white_move"
format: "cut depth (project-2 Schedule): one case → skeleton → tests table"
---
# Worksheet 19 — exists_white_move
Back to [[project-2]] · previous: [[Worksheet 18 spider_generate_move]]
## 1. The contract in one line
```python
def exists_white_move(B: Board) -> bool:
    '''checks if White has a legal move'''
```
**Plain words:** go through the pieces on the board. For each **white** one, ask it for a move (`generate_move`). The moment one of them has a move, the answer is `True`. If you get to the end with none, the answer is `False`.

The point of [[43 Polymorphism]]: `p.generate_move(B)` works the same whether `p` is a `Queen` or a `Spider`, so there is no `if type(p) == ...` check.
## 2. One case
Board `B1`, `B1 = [ws1, bq1, ws2, bs1, wq1]`:
| piece | white? | `generate_move(B1)` |
|---|---|---|
| `ws1` | yes | `[(0,-1),(1,-1),(1,0)]` — a move, so stop: answer `True` |
| `bq1` | no | skipped |
| ... | | not reached |
## 3. Skeleton — fill the `?` in `hive.py` (replace the stub)
```python
def exists_white_move(B: Board) -> bool:
  for p in B:
    if p.side == ?1 and p.generate_move(B) != ?2:
      return ?3
  return ?4
```
- `p.side` is `True` for White (brief).
- `generate_move` returns **either** a list of steps **or** a "no move" value (Worksheet 17/18).
- The first `return` is inside the loop and ends the whole function at once. The last `return` is reached only if the loop ran out.
## 4. Tests — the calls are picked, you fill "expected" and type them
Pieces as before (`ws1`, `wq1`, `ws2`, `bs1`, `bq1`); the other boards are built inside the test.
| # | call | expected |
|---|---|---|
| 1 | `exists_white_move([ws1, bq1, ws2, bs1, wq1])` (the brief's `B1`) | ? |
| 2 | `exists_white_move([wq1, bq1, ws2, bs1, ws1])` (same pieces, stuck white pieces first) | ? |
| 3 | `exists_white_move(ring)`, `ring = [Queen(0,0,True)]` + six black spiders at `(1,0), (0,1), (-1,1), (-1,0), (0,-1), (1,-1)` (white queen surrounded) | ? |
| 4 | `exists_white_move([Queen(0,0,False), Spider(1,0,False)])` (no white pieces at all) | ? |
| 5 | `exists_white_move([s, Queen(1,0,False), Queen(-1,0,False)])`, `s = Spider(0,0,True)` (white spider is the link between two black queens) | ? |
## Done
- 24/12: worksheet built (cut depth). Blanks `?1 = True`, `?2 = None`, `?3 = True`, `?4 = False` — all right first time. Function typed in `hive.py`, tutor-run check: `B1` → True, no white pieces → False.
- 24/12: §4 expected values: rows 1–4 right first time; row 5 first said `True` (forgot that lifting the white spider splits the hive — same board as row 4 of `test_spider_generate_move`), corrected after a pointer back to that test. `test_exists_white_move` typed (5 asserts); tutor added one-line comments at the learner's request. `python -m pytest`: **16 passed**.


Welcome back. We're straight into `exists_white_move`, and Worksheet 19 is linked: open `Hive/Worksheet 19 exists_white_move.md`.

**The contract:** `exists_white_move(B)` returns `True` if White has a legal move.

**In plain words:** go through the pieces. For each white one, ask it for a move with `generate_move`. As soon as one has a move, the answer is `True`. If the loop ends with none, it's `False`. `generate_move` works the same on a `Queen` and a `Spider`, so you never check the piece's type.

**One case:** on `B1`, the first piece is `ws1`. Its `generate_move` returns `[(0,-1),(1,-1),(1,0)]`, a move, so the answer is `True` straight away.

**Skeleton to type into `hive.py`, replacing the stub:**

```python
def exists_white_move(B: Board) -> bool:
  for p in B:
    if p.side == ?1 and p.generate_move(B) != ?2:
      return ?3
  return ?4
```

**Question 1:** `p.side` is `True` for White and `False` for Black. What goes in `?1`, so the `if` looks only at white pieces?

---
---


Both are right: `?1 = True` and `?2 = None`. `generate_move(B) != None` means the piece has a move.

```python
def exists_white_move(B: Board) -> bool:
  for p in B:
    if p.side == True and p.generate_move(B) != None:
      return ?3
  return ?4
```

**Question 2:** the first `return` runs when a white piece has a move. The last `return` runs when the loop finishes with none found. What goes in `?3` and `?4`?

---
---


Right: `?3 = True` and `?4 = False`.

```python
def exists_white_move(B: Board) -> bool:
  for p in B:
    if p.side == True and p.generate_move(B) != None:
      return True
  return False
```

Type it into `hive.py`, replacing the stub. Tell me when it's in and I'll run a check.

---
---


It's correct. On `B1` it returns `True`, and on a board with no white pieces it returns `False`. `python -m pytest` still gives 15 passed.

Now the tests. The calls are picked in §4 of the worksheet. You fill in the expected values and type them.

| #   | call                                                                                                           | expected |
| --- | -------------------------------------------------------------------------------------------------------------- | -------- |
| 1   | `exists_white_move([ws1, bq1, ws2, bs1, wq1])`, the brief's `B1`                                               | True     |
| 2   | `exists_white_move([wq1, bq1, ws2, bs1, ws1])`, same pieces, stuck white pieces first                          | True     |
| 3   | `exists_white_move(ring)`, where `ring` is a white queen at `(0,0)` with six black spiders around it           | False    |
| 4   | `exists_white_move([Queen(0,0,False), Spider(1,0,False)])`, no white pieces                                    | False    |
| 5   | `exists_white_move([s, Queen(1,0,False), Queen(-1,0,False)])`, `s = Spider(0,0,True)` between two black queens | False    |
|     |                                                                                                                |          |

**Question 3:** what is the expected value for row 1?

---
---


Here is the function, with the checks we ran:

```python
def exists_white_move(B: Board) -> bool:
  for p in B:
    if p.side == True and p.generate_move(B) != None:
      return True
  return False
```

| Line | What it does |
|---|---|
| `def exists_white_move(B: Board) -> bool:` | It takes the board, a list of pieces. It answers yes or no, so it returns a `bool`. |
| `for p in B:` | Visit every piece on the board, one at a time, in list order. `p` is the current piece. |
| `if p.side == True and ...` | The left half skips Black. `p.side` is `True` for White, so a black piece makes this half `False` and the whole `if` is false. `and` only checks its right half when the left half is `True`, so `generate_move` is never called on a black piece. |
| `... and p.generate_move(B) != None` | The right half asks the piece for a move. `generate_move` returns a list of steps or `None`. `!= None` means it has a move. A `Queen` and a `Spider` both have this method, so you never check which kind `p` is (lecture 43). |
| `return True` | A white piece has a move, so stop and answer `True`. A `return` ends the whole function, so the loop doesn't look at the other pieces. |
| `return False` | This line is outside the loop, so it only runs when the loop visits every piece without hitting `return True`. |

**On `B1`:**
- `B1 = [ws1, bq1, ws2, bs1, wq1]`.
- `ws1` is white, and `ws1.generate_move(B1)` returns a path. That is not `None`, so the function returns `True` immediately.
- It never looks at the other four pieces.

**Two things to notice:**
- `return False` is not inside an `else`. It comes after the loop, so it is only reached if no white piece had a move. This is why row 2 matters. There the stuck white pieces come first, so the loop must carry on past them to reach `ws1`.
- Black pieces never get their `generate_move` called here. That saves work, and it avoids any side effects from them.

**Question 3:** what is the expected value for row 1, `exists_white_move([ws1, bq1, ws2, bs1, wq1])`?

---
---


Right, `True`. `ws1` has a move, and the function stops at the first piece that does.

**Row 2:** `exists_white_move([wq1, bq1, ws2, bs1, ws1])`. These are the same five pieces, with the stuck white pieces first. The loop visits `wq1`, then `bq1`, then `ws2`, `bs1`, `ws1`.

What is the expected value? Say what happens at each white piece.

---
---


Rows 1 to 4 are right. Row 5 is wrong.

That board is the one from row 4 of `test_spider_generate_move`: `s` at `(0,0)` between queens at `(1,0)` and `(-1,0)`. There, `s.generate_move(...)` returned `None`, because lifting `s` splits the two queens.

```
 y=0   q  S  q
      x=-1 0  1
```

The only white piece is `s`. In `exists_white_move`, what does `s.generate_move(...)` return here, and so what does the function return?

---
---


Row 5 is now `False`, which is right. `s` is the only white piece, `s.generate_move(...)` returns `None` because lifting it splits the hive, and the loop finishes, so the function returns `False`.

The table has a stray empty row at the bottom, and it's harmless.

Now type `test_exists_white_move` into `test_hive.py`. It follows the same pattern as before:
- Build `ws1`, `wq1`, `ws2`, `bs1`, `bq1` inside the test, as in `test_spider_generate_move`.
- Rows 3 and 5 each need their own board. For row 3, build `ring` with the white queen `q` and six black spiders `r1` to `r6`, as in `test_is_surrounded`. For row 5, make `s = Spider(0,0,True)`.
- Use `== True` and `== False`, as your other tests do. Write a one-line comment above each assert if you want one.

Tell me when it's typed and I'll run `python -m pytest`.

---
---


Yes. `ring` is only a name I used in the table. Each test function starts empty, so `ring` doesn't exist until you build it.

Build it like the ring in `test_queen_generate_move` (the board called `B2` there). The white queen goes in the list first, then the six black spiders:

```python
    q = Queen(0, 0, True)
    r1 = Spider(1, 0, False)
    r2 = Spider(0, 1, False)
    r3 = Spider(-1, 1, False)
    r4 = Spider(-1, 0, False)
    r5 = Spider(0, -1, False)
    r6 = Spider(1, -1, False)
    ring = [q, r1, r2, r3, r4, r5, r6]
```

You can copy those lines from `test_queen_generate_move`. Then row 3 is `exists_white_move(ring) == False`.

---
---
