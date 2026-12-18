---
topic: "Hive project — save_board"
lecture: "[[28 Files]] (open with `'w'` 00:16:28; `write` 00:17:04; `close` 00:18:12 — the buffer 00:17:50–00:18:05); f-strings [[28 Files]] (00:18:46–00:20:02); letter from [[Worksheet 05 piece2repr]] (`piece2repr(p, B)[0]`, see [[Worksheet 11 conf2str]])"
source: "Project brief: save_board (writes the board in file format `@ n m` per piece). Exempt from testing (project-2 Marking note)."
format: "cut depth (project-2 Schedule): one case → skeleton. No test table: exempt"
---
# Worksheet 12 — save_board

Back to [[project-2]] · previous: [[Worksheet 11 conf2str]]

## 1. The contract in one line

```python
def save_board(filename: str, B: Board) -> None:
    '''saves board configuration into a file in current directory'''
```

**Plain words:** write one line per piece, in the file format from the brief: the letter, then `x`, then `y`, separated by spaces. The file must be closed so the text actually reaches the disk.

**Method (lecture 28, 00:16:28–00:18:33):** open the file with `'w'`, call `write` on the file object, then call `close()`. Lecture 28 says that without `close` the text may not appear in the file yet (buffer).

**Not from the lecture:** reusing `piece2repr(p, B)[0]` for the letter. The letter rule is the same as in `conf2str`.

## 1b. What `save_board` does, step by step (demo on `B1`, tutor-run 18/12)

`save_board` takes a file name and a board, and writes the board to that file, one piece per line. Nothing is returned.

Demo: `save_board('demo.txt', B1)`, with `B1 = [ws1, bq1, ws2, bs1, wq1]` from `test_piece_at`. Output of the same skeleton as §3, run in a temp folder:

```
board list B1 (order as in the list)     file demo.txt (one line per piece)
  ws1 = Spider(-1,-1,True)               S -1 -1
  bq1 = Queen(1,1,False)                 q 1 1
  ws2 = Spider(0,0,True)                 S 0 0
  bs1 = Spider(0,1,False)                s 0 1
  wq1 = Queen(-1,0,True)                 Q -1 0
```

Repr of the file contents: `'S -1 -1\nq 1 1\nS 0 0\ns 0 1\nQ -1 0\n'`

Step by step:

| step | code | what happens |
|---|---|---|
| 1 | `f = open(filename, 'w')` | opens the file for writing; `'w'` creates it, or **replaces** any old contents |
| 2 | `for p in B:` | takes each piece in list order |
| 3 | `f"{piece2repr(p,B)[0]} {p.x} {p.y}\n"` | builds one line: the letter, a space, `x`, a space, `y`, then a newline |
| 4 | `f.write(...)` | adds that line to the file |
| 5 | `f.close()` | flushes the buffer, so every line reaches the disk (lecture 28, 00:17:50–00:18:05) |

Why each part is there:

- **The letter** comes from `piece2repr(p, B)[0]`, as in `conf2str`.
- **`\n` at the end of each line** is what puts the next piece on a new line. Without it, all five pieces run together on one line.
- **`f.close()`** is needed. Without it, the file can be empty or short when you open it.

> [!note] Not from the lecture
> Calling a function inside the `{}` of an f-string is our combination. The lecture uses variables inside the braces. The order of lines follows the list, not the brief's example, so `read_board` must not depend on the order.

> [!warning] Overwrites
> `'w'` replaces an existing file with the same name, without asking. That is what the brief asks for, but it means a second save loses the first.

## 2. One case (the only question before the code)

The brief's file format:

```
Q 1 2
s 0 2
S 0 1
```

Each line is the letter, then `x`, then `y`.

For the white spider `ws2` at `(0, 0)`, the line should be `S 0 0`.

**Question:** what line does a black spider at `(0, 1)` write?

Your answer: ______

## 3. Skeleton — fill the `?` in `hive.py`

```python
def save_board(filename: str, B: Board) -> None:
  f = open(filename, 'w')
  for p in B:
    f.write(f"{?1} {p.x} {p.y}\n")
  f.close()
```

| blank | what goes there |
|---|---|
| ?1 | the letter for `p`: the same as in `conf2str`, from `piece2repr` |

## 5. Line by line, as written in `hive.py` (18/12)

| line | code | what it does |
|---|---|---|
| 1 | `def save_board(filename: str, B: Board) -> None:` | takes a file name and a board; returns nothing (`None`) |
| 2 | `f = open(filename,'w')` | opens the file for writing; creates it, or replaces what's in it |
| 3 | `for p in B:` | goes through the pieces in list order |
| 4 | `f.write(f"{piece2repr(p,B)[0]} {p.x} {p.y}\n")` | builds one line: the letter, a space, `x`, a space, `y`, a newline; writes it to the file |
| 5 | `f.close()` | closes the file, which flushes the buffer to disk |

## Done

18/12, learner-typed. First try wrote `piece2repr(p,B)` with no `[0]` and `{p.x}{p.y}` with no space, giving `'S1 -1-1\nq1 11\n...'`. Fixed to `f"{piece2repr(p,B)[0]} {p.x} {p.y}\n"`. Checked (tutor-run, 18/12): file for `B1` is `'S -1 -1\nq 1 1\nS 0 0\ns 0 1\nQ -1 0\n'` — **MATCH**. `python -m pytest` → 9 passed (save_board has no test; exempt). ✅ Done.


`conf2str` is done. I reran the suite: 9 passed, with all five `test_conf2str` asserts.

Next is `save_board`, the last of Wednesday's items. The worksheet is linked: open **Learning/Principles of Programming/Hive/Worksheet 12 save_board** in Obsidian. It uses lecture 28's `open`, `write` and `close`, and the letter from `piece2repr` as in `conf2str`.

The file format from the brief is one line per piece: the letter, then `x`, then `y`.

**Question:** what line does a black spider at `(0, 1)` write?

Skipped: the other test-free checks. Risk: `close()` is easy to forget, and without it the file can be empty when you open it, as lecture 28 shows at 00:17:34.

---
---


Yes, these are still Wednesday's items. Wednesday's list was `move_to`, `conf2str`, `save_board`. `move_to` and `conf2str` are done, and `save_board` is in progress.

What comes after it, from the plan in `project-2.md`:

| when | items |
|---|---|
| Thu 17 (was a planned day off, not done) | `read_board` (with bad-file tests), `is_one_hive` |
| Sat 19 | `Queen.can_follow_steps`, `Queen.generate_move`, `Spider.can_follow_steps` |
| Sun 20 | `Spider.generate_move`, `exists_white_move`, `get_black_move`, `endgame` |
| Mon 21 | `main`, every scenario, final commit |

Thursday's two items weren't done, so they're now overdue. After `save_board`, 10 items remain, with about 4 days to the Mon 21 finish. Sunday holds four of them. The plan has no slack left, so any slip after today moves the finish into the 22 Dec revision time.

**Question:** after `save_board`, do we start Thursday's `read_board` today, or stop there and pick it up Saturday?

Skipped: the decision itself, which is yours. Risk: if we skip `read_board` today, Saturday needs five items, which the plan doesn't have room for.

---
---


About 1.5 to 2 hours, including its tests. That's an estimate, and I can't time your sessions.

It's bigger than anything we've done since `coords2rel`, which took about 1 h 45 min in the 14/12 session, slower than the 45-minute target. `read_board` has eight kinds of invalid file, each needing a branch and a test, and the tests use `pytest.raises`. The recordings don't cover `pytest.raises` yet, so that part is a new idea and could take longer. The worksheet would need to be written before the work starts.

**Still open:**
- **Decision:** after `save_board`, start `read_board` today, or stop and pick it up Saturday?
- **`save_board`:** what line does a black spider at `(0, 1)` write?

Skipped: a precise time for the `pytest.raises` part, since the recordings don't cover it. Risk: if `read_board` takes the full two hours, Saturday's five items have no slack, as noted above.

---
---


The explanation is in §1b of **Worksheet 12 save_board**. Here is the short version.

`save_board` writes the board to a file, one piece per line, with the letter, `x` and `y` separated by spaces. Nothing is returned.

```
board B1 (list order)            file demo.txt
  ws1 Spider(-1,-1,True)         S -1 -1
  bq1 Queen(1,1,False)           q 1 1
  ws2 Spider(0,0,True)           S 0 0
  bs1 Spider(0,1,False)          s 0 1
  wq1 Queen(-1,0,True)           Q -1 0
```

Each step:
1. `open(filename, 'w')` creates the file, or replaces an existing one.
2. The loop takes each piece in list order.
3. The f-string builds the line: letter, space, `x`, space, `y`, then `\n`.
4. `write` adds the line.
5. `close()` flushes the file to disk.

Be careful with `'w'`. Saving again with the same name replaces the earlier file without asking.

**Still open:** what line does a black spider at `(0, 1)` write?

Skipped: testing, since `save_board` is exempt. Risk: the only check is reading the file it writes.

---
---


Not quite. The file holds the letter, `x` and `y`, not Python code. For that spider the line is `s 0 1`: the lowercase letter for a black spider, then `0`, then `1`.

**Question:** the skeleton line is `f"{?1} {p.x} {p.y}\n"`. What goes in ?1, so that the first part of the line is the letter for `p`?

Skipped: the `close()` check. Risk: if ?1 is wrong, every line in the file is wrong, so check one line of the output before trusting the rest.

---
---


No. `Piece` only stores `x`, `y` and `side`, so `p.name` raises an `AttributeError`. The letter comes from the function we already use: `piece2repr(p, B)[0]`.

**Next:** put that in ?1, write `save_board` in `hive.py`, then call it on `B1` and check the first line of the file. It should read `S -1 -1`.

Skipped: nothing new. Risk: `f.close()` is easy to leave out. Without it, the file can be short or empty, so check that the file has five lines.

---
---


It isn't correct yet. The file comes out as `'S1 -1-1\nq1 11\nS2 00\ns1 01\nQ1 -10\n'`. The expected output is `'S -1 -1\nq 1 1\nS 0 0\ns 0 1\nQ -1 0\n'`.

There are two bugs in the f-string line:
- **The letter:** the call is `piece2repr(p,B)`, with no `[0]`, so each line starts with the letter and its number (`S1`, `S2`). Use only the first character, as in `conf2str`.
- **The spacing:** `{p.x}{p.y}` has no space between `x` and `y`, so `-1` and `-1` run together as `-1-1`.

Tests don't catch this, because `save_board` is exempt, so the file check is the only check.

**Next:** fix both in the f-string, run `save_board` on `B1` again, and compare the file with the expected string above. Tell me what you get.

Skipped: the `close()` line, which is there and was not the problem. Risk: fixing only the letter leaves `-1-1`, so check the whole line, not just the first character.

---
---


`save_board` is done, so Wednesday's three items are complete.

**Still open:** do we start `read_board` today, or stop here and pick it up Saturday? `read_board` is Thursday's item, and it's overdue. Your call decides whether Saturday has room.

Skipped: the status update in `project-2.md`, which I'll do at the end of the session. Risk: if we stop now, the status line must say that Thursday's two items are still open.

---
---


No, the brief doesn't require one. Our project notes say so: "Exempt from testing: constructors, `save_board`, `main`" (`project-2.md`, Marking section).

We checked it another way: the file `save_board` writes matches the expected string exactly. That check isn't in `test_hive.py`, and nothing in the marking needs it there. Your 9 tests still cover the functions that are tested.

Skipped: adding a test for `save_board`, since the brief exempts it. Risk: if `save_board` changes later, nothing in the test suite will catch it, so rerun the file check then.

---
---


Here is `save_board` as you wrote it, line by line. The same table is in §5 of **Worksheet 12 save_board**.

```python
def save_board(filename: str, B: Board) -> None:
  f = open(filename,'w')
  for p in B:
    f.write(f"{piece2repr(p,B)[0]} {p.x} {p.y}\n")
  f.close()
```

1. **`def save_board(filename: str, B: Board) -> None:`** takes a file name and a board. It returns nothing.
2. **`f = open(filename,'w')`** opens the file for writing. If the file doesn't exist, it's created. If it does, the old contents are replaced.
3. **`for p in B:`** goes through the pieces one by one, in list order.
4. **`f.write(f"...")`** builds one line and writes it to the file:
   - `piece2repr(p,B)[0]` is the letter (`S`, `s`, `Q` or `q`).
   - A space, then `p.x`, a space, then `p.y`.
   - `\n` ends the line, so the next piece starts on a new one.
5. **`f.close()`** closes the file. The text is flushed to disk here, so the file is complete.

Lines 3 and 4 run once per piece, so `B1` gives five lines. Line 5 runs once, after the loop.

Skipped: nothing new. Risk: line 2 replaces an existing file with the same name without asking, so saving twice loses the first save.

---
---
