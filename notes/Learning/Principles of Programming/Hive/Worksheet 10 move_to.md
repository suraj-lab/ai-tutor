---
topic: "Hive project — Piece.move_to"
lecture: "[[25 Aliasing, copy and deep copy]] (`import copy` 00:09:17; deep copy for a complete copy 00:14:43–00:16:09); [[26 Functions and memory]]; uses `piece_at` from [[Worksheet 03 piece_at]]"
source: "Project brief: Piece.move_to — returns a new board, leaves B unchanged, assumes the move is legal"
format: "cut depth (project-2 Schedule): one case → skeleton → tests table"
---
# Worksheet 10 — Piece.move_to

Back to [[project-2]] · previous: [[Worksheet 09 can_step]]

## 1. The contract in one line

```python
def move_to(self, x : int, y : int, B: Board) -> Board:
    '''returns a new board with this piece moved to (x, y);
    leaves B unchanged; assumes the move is legal'''
```

**Plain words:** the old board must stay exactly as it was. You get back a second board where only this piece has moved.

**Method (lecture 25, 00:16:00–00:16:09):** "Do you need a copy of the data? … if you need a complete copy, use the deep copy." Earlier, 00:14:43: a deep copy "recurses down through the levels of nesting."

> [!note] Not from the lecture
> The lecture only shows lists of lists. That a `Piece` object is one of the "levels" that the deep copy must copy is our reading of it. Test 3 in §4 checks it.

## 2. One case (the only question before the code)

```
  . s q      ← y = 1
 Q S .       ← y = 0
S . .        ← y = -1
```

This is `B1`. The white spider `ws2` is at `(0, 0)`.

Call: `new = ws2.move_to(1, 0, B1)`

**Question:** after this call, which cell still holds `ws2` in `B1`: `(0, 0)` or `(1, 0)`?

Your answer: ______

## 3. Skeleton — replace the stub body in `hive.py`

```python
  def move_to(self, x : int, y : int, B: Board) -> Board:
    new_B = copy.?1(B)
    p = piece_at(?2, ?3, new_B)
    p.x = ?4
    p.y = ?5
    return ?6
```

| blank | what goes there |
|---|---|
| ?1 | the copy method from lecture 25: `copy` or `deepcopy`. This is the design choice; §2 tells you what the other one does |
| ?2, ?3 | where this piece is now |
| ?4, ?5 | where it goes (`x`, `y`) |
| ?6 | the new board |

## 4. Tests — the calls are picked, you fill "expected" and type them

Use `B1` as in `test_piece_at`. Put these in `test_hive.py` as `test_move_to`.

Rows 1 and 5 check positions and types, not identity. A copied piece is a different object, so `== ws2` would be `False` even when the move is right.

| #   | call                                                     | expected |
| --- | -------------------------------------------------------- | -------- |
| 1   | `piece_at(1, 0, ws2.move_to(1, 0, B1)) is not None`      | True     |
| 2   | `piece_at(0, 0, ws2.move_to(1, 0, B1)) == None`          | True     |
| 3   | `piece_at(0, 0, B1) == ws2` (B1 unchanged)               | True     |
| 4   | `len(wq1.move_to(-2, 0, B1)) == len(B1)`                 | True     |
| 5   | `type(piece_at(-2, 0, wq1.move_to(-2, 0, B1))) == Queen` | True     |

## Done

18/12, learner-typed: the skeleton with `copy.deepcopy` and `piece_at(self.x, self.y, new_B)` (first try used `x, y`, which is the destination and is empty, so `p` was `None`). Rows 1–5 typed as `test_move_to` with plain asserts (a first try with `is not None == True` was a chained comparison and failed). `python -m pytest` → **8 passed** (tutor-run, 18/12). Test 3 (`B1` unchanged) is the one that rules out `copy.copy`.


Hive is the topic. The worksheet is linked: open **Learning/Principles of Programming/Hive/Worksheet 10 move_to** in Obsidian.

**Where we are:** 9 of the Hive functions are done, and the last pytest run was 7 passed (15/12). Today's work is `Piece.move_to`. `conf2str` and `save_board` come after it, and they were Wednesday's target.

**Method (lecture 25, Aliasing, copy and deep copy, 00:16:00–00:16:09):** "if you need a complete copy, use the deep copy." The lecture shows lists of lists only. Treating each `Piece` object as a level to copy is my reading, not the lecture's, and the note marks it that way.

**Contract:** `move_to` returns a new board with this piece moved. `B` must not change.

**The board (B1):**
```
  . s q      ← y = 1
 Q S .       ← y = 0
S . .        ← y = -1
```

**Question:** after `new = ws2.move_to(1, 0, B1)`, which cell still holds `ws2` in `B1`: `(0, 0)` or `(1, 0)`?

The skeleton with blanks is in §3 of the worksheet. Type it into `hive.py` once you've answered.

Skipped today: `conf2str` and `save_board`, since `move_to` comes first. Risk: the blank `?1` (`copy` or `deepcopy`) decides whether `B1` gets changed. Test 3 in §4 catches that.

---
---


Kept Mon 21 Dec. I'll record that in the Hive plan when we close the session.

Current state, for the question we left open:

```
  . s q      ← y = 1
 Q S .       ← y = 0
S . .        ← y = -1
```

After `new = ws2.move_to(1, 0, B1)`, which cell still holds `ws2` in `B1`: `(0, 0)` or `(1, 0)`? The skeleton is in §3 of the worksheet, to type into `hive.py` once you've answered.

Skipped: the alternate finish date. Risk: Mon 21 has no slack. Saturday's three items, and Sunday's four, each have to land on time.

---
---


Not quite. `ws2` stays at `(0, 0)` in `B1`. The function returns a new board, and `B1` is left alone.

```
before:  B1 : ws2 at (0, 0)
after:   B1 : ws2 at (0, 0)     ← must not change
         new: ws2 at (1, 0)     ← the board move_to returns
```

That's why blank ?1 matters. `copy.copy(B)` gives a new list, but the list holds the same `Piece` objects as `B1`. Then `p.x = 1` changes the object that `B1` also points to.

**Question:** with `copy.copy(B)`, after `p.x = 1` runs on the copied piece, where is `ws2` in `B1`: `(0, 0)` or `(1, 0)`?

Skipped: the copy call's full behaviour, which we check with test 3. Risk: `copy.copy` passes most of the tests, so only test 3 catches the bug.

---
---


I asked about `copy.copy`, and for that the answer is `(1, 0)`. I ran both copies to check:

```
copy.copy      -> B1 ws at (1, 0)   new piece at (1, 0)   ← shared object, B1 changed
copy.deepcopy  -> B1 ws at (0, 0)   new piece at (1, 0)   ← B1 untouched
```

Your `(0, 0)` is right only for `deepcopy`. Maybe you were picturing that one. The `copy.copy` case is the trap: the list is new, but the piece inside is not.

**Question:** for blank ?1 in the skeleton, which call keeps `B1` unchanged: `copy.copy` or `copy.deepcopy`?

Skipped: running the skeleton in `hive.py`, which waits for this answer. Risk: `copy.copy` passes tests 1, 2, 4 and 5. Only test 3 (`piece_at(0, 0, B1) == ws2`) fails.

---
---


That's the wrong one for this skeleton. `copy.copy` shares the piece objects with `B1`, so `B1` changes. Lecture 25 (00:16:00–00:16:09) says to use the deep copy when you need a complete copy, and here you do.

**Question:** with `copy.copy` in ?1, does test 3 (`piece_at(0, 0, B1) == ws2`) pass or fail, and why?

Skipped: the other tests, which I haven't run yet. Risk: `copy.copy` passes tests 1, 2, 4 and 5, so test 3 is the only one that catches this.

---
---


You're right that it's the same object. That is the bug, though, not a pass. The test finds the piece by position, not by identity.

```
copy.copy:  ws2 moves to (1, 0) in the shared object
            piece_at(0, 0, B1) -> None
            None == ws2        -> False   ← test 3 FAILS
```

I ran this with a stand-in for the Hive classes, and the result was `False`.

**Next step:** in `hive.py`, type the skeleton from §3 with `copy.deepcopy` in ?1, fill in the other blanks, and run `python -m pytest`. Then tell me the result. I'll check it by rerunning.

Skipped: the other four tests for `move_to`, which are still to write. Risk: a passing run with `copy.copy` would be a false pass, so check test 3 by name in the output.

---
---


The copy is right. `copy.deepcopy` leaves `B` alone. The lookup is wrong.

`piece_at(x, y, new_B)` looks for a piece at the destination `(x, y)`. Before the move, that cell is empty, so `p` is `None` and `p.x = x` crashes. I reproduced it:

```
AttributeError: 'NoneType' object has no attribute 'x'
```

**Hint:** at the point of the lookup, where is the piece still standing? Those are the coordinates `piece_at` needs.

Fix that line in `hive.py`, rerun `python -m pytest`, and tell me the result. Skipped: the other tests for `move_to`. Risk: a fix that only passes test 1 could still leave test 3 failing, so check test 3 by name.

---
---


Switching to a picture, since "not sure" means the wording isn't working.

```
move_to(1, 0, B1)      ws2 starts at (0, 0)

step 1  copy the board      new_B: ws2 still at (0, 0)
step 2  find ws2 in new_B   look at the cell ws2 stands on NOW
step 3  set p.x, p.y        ws2 goes to (1, 0)
```

| line | cell it looks at | what's there | result |
|---|---|---|---|
| yours (line 16) | (1, 0), the destination | empty | `None` → crash |
| fixed | (0, 0), where ws2 stands | ws2 | ws2 found |

**Question:** before the move, which cell is ws2 on: `(1, 0)` or `(0, 0)`?

Skipped: the other `move_to` tests. Risk: if the lookup uses the destination, the crash shows up on every call, so the fix will be easy to confirm.

---
---


Right, `(0, 0)` is where `ws2` stands before the move.

**Question:** rewrite line 16 in `hive.py` so `piece_at` looks at that cell, then run `python -m pytest`. What did you write, and what does the run say?

Skipped: the other `move_to` tests, which we haven't written. Risk: test 1 can pass while test 3 still fails, so read the output for test 3 specifically.

---
---


`x, y` is the destination, so it can't find the piece. Where the piece is now is stored on the piece itself, so look at `self`. Type that line yourself, then run `python -m pytest` and tell me what it says.

Skipped: the other `move_to` tests. Risk: test 1 can pass while test 3 fails, so check test 3 by name.

---
---


Yes, `self.x, self.y` is the piece's current cell. `x, y` is where it's going.

Make that change in line 16, then run `python -m pytest` and paste the result here.

Skipped: the other `move_to` tests. Risk: test 1 can pass while test 3 fails, so check test 3 by name.

---
---


Fine, the tests come next. The worksheet's §4 table has the five calls already picked. You fill in the expected values and type `test_move_to` into `test_hive.py`, with `B1` copied from `test_piece_at`.

Start with row 3, which is the one that catches the bug.

**Question:** in `test_move_to`, what should `piece_at(0, 0, B1) == ws2` give once `move_to` is fixed: `True` or `False`?

Skipped: rows 1, 2, 4 and 5 for now. Risk: row 3 passing on the broken `copy.copy` version is the false pass we ruled out earlier, so check it by name when you run pytest.

---
---


Not quite. The expected value is `True`. Row 3 checks that `B1` is unchanged after a correct `move_to`, so `ws2` is still on `(0, 0)` in `B1`:

```
B1 after a correct move:   ws2 at (0, 0)
piece_at(0, 0, B1)      -> ws2
ws2 == ws2              -> True
```

So `False` would mean `move_to` changed `B1`, which is the bug we're guarding against.

**Question:** what does `piece_at(0, 0, B1)` return after a correct `move_to`: the piece `ws2`, or `None`?

Skipped: rows 1, 2, 4 and 5 for now. Risk: the expected values are the spec, not what the code happens to return, so a wrong expected value can make a broken function pass.

---
---


Let's check it in two boards, since that's where it goes wrong.

| board | where `ws2` is | `piece_at(0, 0, board)` |
|---|---|---|
| `B1` (unchanged) | `(0, 0)` | `ws2` |
| `new` (returned by `move_to`) | `(1, 0)` | `None` |

Row 3 asks about `B1`, not `new`. So `piece_at(0, 0, B1) == ws2` is `True`.

**Question:** in row 3, which board is `B1`: the one still holding `ws2` at `(0, 0)`, or the one `move_to` returned?

Skipped: rows 1, 2, 4 and 5. Risk: if you check the returned board in row 3, the test would be checking the wrong thing.

---
---


That's the right reading. Row 3 is `True`.

**Question:** fill in the expected values for rows 1, 2, 4 and 5 of §4, type `test_move_to` into `test_hive.py`, and tell me what you got for each row. Row 3 is `True`.

Skipped: nothing new. Risk: row 5 uses `Queen`, which is in `hive.py`, so `from hive import *` covers it.

---
---


All five expected values are `True`:

- **Row 1:** the new board has a piece on `(1, 0)`.
- **Row 2:** the new board is empty on `(0, 0)`.
- **Row 3:** `B1` still has `ws2` on `(0, 0)`.
- **Row 4:** the board has the same five pieces after the move.
- **Row 5:** the piece on `(-2, 0)` in the new board is a `Queen`.

**Next:** type `test_move_to` into `test_hive.py` with these five asserts, run `python -m pytest`, and paste the result. Check that test 3 passes by name.

Skipped: nothing new. Risk: row 4 only checks the piece count, so a move that loses or duplicates a piece would still pass it.

---
---


Your `move_to` is now right. The new board has a piece on `(1, 0)`, and `B1` still has `ws2` on `(0, 0)`.

The failing line is the assert itself. Python reads `x is not None == True` as a chain: `(x is not None) and (None == True)`. The second half is `None == True`, which is `False`. Drop the `== True`:

```python
assert piece_at(1,0, ws2.move_to(1, 0, B1)) is not None
```

Rows 2 to 5 should be plain asserts too. Check each one for a trailing `== True`.

**Next:** fix those lines, run `python -m pytest`, and paste the result with test 3 named.

Skipped: nothing new. Risk: if the chain is still there after your edit, the test will fail even though `move_to` is correct.

---
---
