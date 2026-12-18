---
topic: "Hive project — conf2str"
lecture: "[[02 Variables, assignment, input and output]] (`+=` on strings); [[04 Loops]] (`for`, `range` with a stop value 00:17:46 and a negative step 00:22:13); [[03 Conditions]] (`if`/`else`); newline in strings [[28 Files]] (00:14:02); uses `piece_at` from [[Worksheet 03 piece_at]]"
source: "Project brief: conf2str (symbolic scheme, rules for printing the board); the example assert `conf2str(B1) == \"  . s q\\n Q S .\\nS . .\\n\"`"
format: "cut depth (project-2 Schedule): one case → skeleton → tests table"
---
# Worksheet 11 — conf2str

Back to [[project-2]] · previous: [[Worksheet 10 move_to]]

## 1. The contract in one line

```python
def conf2str(B: Board) -> str:
    '''converts B to a string in the symbolic scheme: one row per y,
    highest y first; empty cells are "."; one space between cells;
    row y indented by y - ymin spaces'''
```

**Plain words:** you build the picture one row at a time, from the top row down. Each row starts with some spaces, then one symbol per cell from the leftmost x to the rightmost x, with one space between cells. A `\n` ends each row.

Symbols: `Q` white queen, `q` black queen, `S` white spider, `s` black spider. White is `side == True`.

> [!note] Not from the lecture
> Finding `xmin`, `xmax`, `ymin`, `ymax` by an `if` in a loop is our choice. The brief suggests `min` and `max`, but those come later in the course.

## 2. One case (the only question before the code)

```
  . s q      ← y = 1
 Q S .       ← y = 0
S . .        ← y = -1
```

This is `B1`. `ymin = -1`, `ymax = 1`, `xmin = -1`, `xmax = 1`.

**Question:** how many spaces come before the first cell of the top row (`y = 1`)?

Your answer: ______

## 3. Skeleton — fill the `?` in `hive.py`

```python
def conf2str(B: Board) -> str:
    xmin = B[0].x
    xmax = B[0].x
    ymin = B[0].y
    ymax = B[0].y
    for p in B:
        if p.x < xmin:
            xmin = ?1
        if p.x > xmax:
            xmax = ?2
        if p.y < ymin:
            ymin = ?3
        if p.y > ymax:
            ymax = ?4
    s = ''
    for y in range(ymax, ymin - 1, -1):
        for i in range(?5):
            s += ' '
        for x in range(xmin, xmax + 1):
            p = piece_at(x, y, B)
            if p == None:
                s += '.'
            else:
                s += ?6
            if x < xmax:
                s += ' '
        s += '\n'
    return s
```

| blank | what goes there |
|---|---|
| ?1–?4 | the new smallest or largest value (`p.x` or `p.y`) |
| ?5 | the number of indent spaces for row `y` (the one case in §2) |
| ?6 | the symbol for `p`: the four letters from §1, chosen by the piece's kind and side |

> [!warning] Limit
> `B[0]` crashes on an empty board. Every game board has both queens, so this is fine for now. Upgrade if `read_board` can return an empty board.

## 3b. Demo — what `conf2str` prints for row 2 (tutor-run, 18/12)

Board: `[Spider(0,0,True), Spider(1,0,True)]`. Ran the function as written in `hive.py`.

```
  x:      0    1
  y=0:    S    S          (two white spiders)
```

```
min and max:  xmin = 0, xmax = 1, ymin = 0, ymax = 0
rows:         y = 0 only
indent:       y - ymin = 0 spaces (nothing added)

cells:
  x = 0:  piece_at(0,0) is a spider  -> add "S"
          0 < xmax (1)?  yes         -> add " "
  x = 1:  piece_at(1,0) is a spider  -> add "S"
          1 < xmax (1)?  no          -> no space
  end of row                         -> add "\n"
```

| step | adds | `s` so far |
|---|---|---|
| 1 | `S` | `'S'` |
| 2 | `' '` | `'S '` |
| 3 | `S` | `'S S'` |
| 4 | `\n` | `'S S\n'` |

The returned string, by position:

```
index:  0   1    2   3
char:   S  ' '   S  \n
```

Printed:

```
S S
```

The space comes from `if x < xmax` (step 2). It is not added after the last cell, so the row is `"S S\n"`, not `"S S \n"`.

`repr(conf2str(B))` gives `'S S\n'`, length 4.

## 4. Tests — the calls are picked, you fill "expected" and type them

Use `B1` as in `test_piece_at`. Put these in `test_hive.py` as `test_conf2str`.

| #   | call                                                               | expected    |
| --- | ------------------------------------------------------------------ | ----------- |
| 1   | `conf2str(B1) == "  . s q\n Q S .\nS . .\n"` (the brief's example) |             |
| 2   | `conf2str([Spider(0,0,True), Spider(1,0,True)]) == "S S\n"`        | `"S S\n"`   |
| 3   | `conf2str([Queen(0,0,True)]) == "Q\n"`                             | `"Q\n"`     |
| 4   | `conf2str([Spider(0,0,False), Queen(1,0,False)]) == "s q\n"`       | `"s q\n"`   |
| 5   | `conf2str([Spider(0,1,True), Spider(0,0,True)]) == " S\nS\n"`      | `" S\nS\n"` |

## Done

18/12, learner-typed: `conf2str` as in §3 with `piece2repr(p, B)[0]` on the piece branch. `test_conf2str` has all five rows (row 1 = the brief's example, using `B1`). `python -m pytest -v` → **9 passed** (tutor-run, 18/12). ✅ Done.


`move_to` is done. I reran the suite: 8 passed, including `test_move_to`.

Next is `conf2str`, the second of Wednesday's items. The worksheet is linked: open **Learning/Principles of Programming/Hive/Worksheet 11 conf2str** in Obsidian. Its method is lecture 04's loops with `range` and a negative step, plus lecture 02's `+=` for strings.

The board for the case:
```
  . s q      ← y = 1
 Q S .       ← y = 0
S . .        ← y = -1
```

**Question:** how many spaces come before the first cell of the top row (`y = 1`)?

The skeleton is in §3 of the worksheet, to type into `hive.py` once you've answered.

Skipped: `save_board`, which is also on the list for today. Risk: `B[0]` crashes on an empty board. Every game board has both queens, so that's fine for now, and the note records it.

---
---


Because the plan orders it that way. The re-plan lists Wednesday's items as `move_to`, `conf2str`, `save_board`. `move_to` is finished, so `conf2str` is next. I put `save_board` last because the brief exempts it from testing, and `conf2str` is tested. That's my reasoning, not something the plan says.

If you'd rather do something else first, say so. The schedule in `project-2.md` is what we're checking against.

We're still on the open question:
```
  . s q      ← y = 1
 Q S .       ← y = 0
S . .        ← y = -1
```
How many spaces come before the first cell of the top row (`y = 1`)?

Skipped: nothing new. Risk: getting the indent wrong would shift every row of the output, so the brief's example assert would fail.

---
---


Let me make it concrete. The output is a picture of the board, and the question is about how far right the top row starts.

Here is the picture with the spaces visible:

```
··  . s q      ← top row, y = 1
 Q S .         ← middle row, y = 0
S . .          ← bottom row, y = -1
```

Each row up starts one space further right. The bottom row starts with no spaces, the middle row with one, and the top row with two.

**Question:** count the spaces before the first `.` in the top row. How many are there?

Skipped: nothing new. Risk: if the count is wrong, every row of `conf2str` output shifts and the brief's example assert fails.

---
---


Yes, two. The top row starts after two spaces.

**Question:** which expression gives that count for any row, using that row's `y` and `ymin`? Check it on the top row: `y = 1`, `ymin = -1`.

Skipped: the other skeleton blanks, which we'll fill after this one. Risk: a wrong indent shifts every row, so check the top row's output first.

---
---


Let's check it with numbers, one row at a time. The question is which subtraction gives the spaces we counted.

| row | `y` | `ymin` | `y - ymin` | spaces wanted |
|---|---|---|---|---|
| top | 1 | -1 | 1 - (-1) = 2 | 2 |
| middle | 0 | -1 | 0 - (-1) = 1 | 1 |
| bottom | -1 | -1 | -1 - (-1) = 0 | 0 |

Only one subtraction gives 2 for the top row.

**Question:** which one gives 2 for the top row, `y - ymin` or `ymin - y`?

Skipped: the other blanks in the skeleton. Risk: the wrong order gives -2 for the top row, and `range(-2)` prints nothing, so the top row would vanish from the output.

---
---


Correct, `y - ymin`. Put that in ?5.

**Next:** type the rest of the skeleton from §3 into `hive.py`. ?1 to ?4 are the new min and max values, so use `p.x` or `p.y`. For ?6, the blank that needs a choice, tell me what you wrote and why.

Skipped: the tests and `save_board`. Risk: ?6 is the only blank that needs a condition on the piece's kind and side, so check that the letters match the four symbols in §1.

---
---


Yes. `p.x` and `p.y` are the coordinates of the piece being looked at, so they set the new min and max values.

?6 is the letter to add to the string for a piece that's on the cell. It goes on the `else` line, where `p` is a piece, not `None`. The letter depends on two things: the kind (queen or spider) and the side (white or black).

| piece | white (`side` is True) | black (`side` is False) |
|---|---|---|
| Queen | `Q` | `q` |
| Spider | `S` | `s` |

**Question:** `p` is a black spider. Which letter does ?6 add to `s`: `S` or `s`?

Skipped: nothing new. Risk: if the letter is wrong, the output still has the right shape but the wrong symbols, so the brief's example assert catches it.

---
---


Yes, lowercase `s`. The black spider is `s`.

`piece2repr` in `hive.py` (lines 70–76) already picks the letter with four branches, one per kind and side. ?6 needs the same choice. Put the branches in the `else` line of `conf2str`, following that pattern, but add the letter to `s` instead of setting `letter`.

**Question:** what did you write for the first branch in `conf2str`?

Skipped: the test table for `conf2str`. Risk: copying the branches wrongly swaps `Q` and `q`, which shows up in the brief's example assert.

---
---


In piece2repr the first branch is `if kind == Spider and side == True:`, with `kind` and `side` set just above it. conf2str has no `kind` or `side` variables, so the test has to read the piece directly: `type(p)` gives the kind, `p.side` gives the side.

Write just that first `if` line in the `else:` part of `conf2str`. Its body is `s += 'S'`, which the next branch will follow.

Skipped: the other three branches, until this first one is in. Risk: writing `kind` or `side` without setting them gives a `NameError` when the function runs.

---
---


Most of it is right, but it won't run yet.

**Right:**
- The min and max loop, with `p.x` and `p.y`.
- `range(ymax, ymin-1, -1)`: rows go from the top down to the bottom, with the stop value `ymin - 1` as in lecture 04.
- `range(y - ymin)`: the indent, which is the rule we checked.
- `range(xmin, xmax+1)`: the cells go from left to right.

**Missing:**
- The `else:` line has nothing after `s += `. That's a `SyntaxError`, and `py_compile` reports it on line 201.
- Under the `for x` loop: the `if x < xmax: s += ' '` line.
- After that loop: `s += '\n'`, which ends each row.
- At the end: `return s`.

**Question:** what is the first branch you'll put after `s += `? Write the `if` line and its body.

Skipped: the other three letter branches. Risk: the file stays broken, so `pytest` can't import `hive.py` until this is done.

---
---


Yes, that works. I checked it on the five pieces of `B1`, and `piece2repr(p, B)[0]` gives `S`, `q`, `S`, `s`, `Q`, which are the right letters.

It also fits the rule of reusing what's already in the code. `piece2repr` already has the four-way letter choice, so `conf2str` doesn't need its own.

**Next:** type `s += piece2repr(p, B)[0]` on the `else:` line. Then add the `if x < xmax: s += ' '` line, `s += '\n'` after the `for x` loop, and `return s` at the end of the function. Run `python -m pytest` and tell me the result.

Skipped: the cost of recomputing the sort for each cell, which is fine at this board size. Risk: if `piece2repr` ever returns a different first character, the letters change, so the brief's example assert would catch it.

---
---


Your function runs and gives the brief's example: `'  . s q\n Q S .\nS . .\n'`. The full suite passes at 8.

**Line by line:**

- **Lines 2–5, starting min and max:** the first piece's coordinates are the starting values, so the loop has something to compare against. This crashes on an empty board, which is the limit in the worksheet.
- **Lines 6–13, the loop over pieces:** each `if` replaces a min or max when a piece sits further out. After this loop, `xmin`, `xmax`, `ymin` and `ymax` bound the whole picture.
- **Line 15, `s = ''`:** an empty string that we add to one piece at a time.
- **Line 16, `for y in range(ymax, ymin-1, -1)`:** the rows, top first. The stop value `ymin-1` is excluded, so `ymin` itself is included. The `-1` step counts down.
- **Lines 17–18, the indent:** `y - ymin` spaces, one at a time. This is the count we checked.
- **Line 19, `for x in range(xmin, xmax+1)`:** the cells of the row, left to right. `xmax+1` is needed because the stop is excluded.
- **Line 20, `p = piece_at(x, y, B)`:** the piece on this cell, or `None` if the cell is empty.
- **Lines 21–24, the symbol:** `None` gives `.`. A piece gives `piece2repr(p, B)[0]`, the first character of its name, which is the letter.
- **Lines 25–26, the space between cells:** added only when `x < xmax`, so there's no space after the last cell.
- **Line 27, `s += '\n'`:** ends the row.
- **Line 28, `return s`:** hands back the whole picture.

One style note: line 22 writes `s+=` and line 26 writes `s +=`. Both work. Pick one spacing for consistency.

**Next:** the tests in §4 of Worksheet 11. Fill in the expected values and type `test_conf2str`. Row 2 first: what does `conf2str([Spider(0,0,True), Spider(1,0,True)])` give?

Skipped: `save_board`, which is exempt from tests but still needs writing. Risk: `conf2str` passes the brief's example, but the four-line test table checks the indent and the single-space rule separately.

---
---


Because `piece2repr` already does the four-way letter choice. It returns the letter plus a number, for example `S2`. `conf2str` needs only the letter, and the first character of the string is the letter. So `[0]` takes that character and drops the number.

On `B1`, the values I checked earlier were:

| piece | `piece2repr` | `[0]` |
|---|---|---|
| white spider `ws2` | `S2` | `S` |
| black queen `bq1` | `q1` | `q` |

Lecture 08 covers indexing a string with `[0]`, and `get_piece` in `hive.py` already uses `s[0]` the same way. The alternative was writing the four branches again, which is more code for the same result.

**Still open:** row 2 of the §4 table in Worksheet 11. What does `conf2str([Spider(0,0,True), Spider(1,0,True)])` give?

Skipped: a separate letter function, since `piece2repr` already does the work. Risk: if `piece2repr` changes its letters, `conf2str` changes with it, and the tests will catch that.

---
---


Yes, for every piece `conf2str` looks at. Three things make it hold:

- `piece2repr` always returns the letter first. It builds `letter + str(i+1)`, so the first character is always one of `Q`, `q`, `S`, `s`.
- I checked it on all five pieces of `B1` earlier: `S1`, `q1`, `S2`, `s1`, `Q1`, with letters `S`, `q`, `S`, `s`, `Q`.
- `conf2str` only passes pieces that are on the board, which is the case `piece2repr` handles.

The one case that breaks it: if the piece isn't in `B`, `piece2repr` never reaches its `return`, so it returns `None`, and `None[0]` crashes. `conf2str` never does this, because `p` comes from `piece_at(x, y, B)`.

**Still open:** row 2 of the §4 table in Worksheet 11. What does `conf2str([Spider(0,0,True), Spider(1,0,True)])` give?

Skipped: a check of `piece2repr` for pieces outside `B`, which `conf2str` never passes. Risk: if someone later calls `conf2str` with a piece list that's out of sync with `B`, this crash would show up there.

---
---


No, the claim holds. I tested every kind and side, and the first character was right in all six cases:

| piece | `piece2repr` | `[0]` | correct? |
|---|---|---|---|
| white queen | `Q1` | `Q` | yes |
| black queen | `q1` | `q` | yes |
| white spider (first) | `S1` | `S` | yes |
| black spider (first) | `s1` | `s` | yes |
| white spider (second) | `S2` | `S` | yes |
| black spider (second) | `s2` | `s` | yes |

A piece that isn't on the board gives `None` from `piece2repr`, which matches what I said earlier. `conf2str` never passes one.

If you have a case in mind that breaks it, tell me which piece and board, and I'll run it.

**Still open:** row 2 of the §4 table in Worksheet 11. What does `conf2str([Spider(0,0,True), Spider(1,0,True)])` give?

---
---


I'm taking that as agreement that the `[0]` claim holds. The row 2 question is still open, and "True" isn't an answer to it.

**Still open:** what does `conf2str([Spider(0,0,True), Spider(1,0,True)])` give? Write it as a string, with `\n` for the line break.

Skipped: the other test rows, which come after row 2. Risk: a string with a missing or extra space will fail the test, so check the spacing character by character.

---
---


Not `s`. Both spiders are white, so the letter is uppercase `S`, and there are two of them on the same row. Here is the board as a picture:

```
x:     0   1
y=0:   S   S
```

The output is one row with no indent, since `ymin` is 0. The row is two letters, and a row ends with `\n`.

**Question:** write the row in cell order, first cell, then what goes between, then the second cell, then `\n`.

Skipped: the other test rows. Risk: `"S S\n"` and `"SS\n"` look similar, and only the first passes, so count the space.

---
---


You've got the first `S`. Here it is as the steps of the row:

| step | goes in the string |
|---|---|
| cell 1 | `S` |
| between cells | ? |
| cell 2 | `S` |
| end of row | `\n` |

**Question:** what goes in the "between cells" row?

Skipped: the other test rows. Risk: the between-cells step is the one `conf2str` gets wrong most often, since a missing space makes `"SS\n"`.

---
---


Here is the function on this board, step by step.

```
board, y = 0 only:

  x:      0    1
  y=0:    S    S          (two white spiders)

min and max:  xmin = 0, xmax = 1, ymin = 0, ymax = 0
rows:         y = 0 only
indent:       y - ymin = 0 spaces (nothing added)

cells:
  x = 0:  piece_at(0,0) is a spider  -> add "S"
          0 < xmax (1)?  yes         -> add " "
  x = 1:  piece_at(1,0) is a spider  -> add "S"
          1 < xmax (1)?  no          -> no space
  end of row                         -> add "\n"

string built, one step at a time:
  step  adds   s so far
  1     S      'S'
  2     " "    'S '
  3     S      'S S'
  4     \n     'S S\n'

the returned string, by position:
  index:  0   1    2   3
  char:   S  ' '   S  \n

printed:
  S S
```

The space between the two `S`s comes from `if x < xmax` (step 2). It isn't added after the last cell, which is why the row isn't `"S S \n"`.

So the expected value for row 2 is `"S S\n"`, which is exactly what the function prints.

**Next:** type that as the assert for row 2 in `test_conf2str`, then run `python -m pytest` and tell me the result.

Skipped: rows 3 to 5 of the test table. Risk: `"SS\n"` would fail the test, so check the space.

---
---


The demo is in the worksheet now, in §3b of **Worksheet 11 conf2str**. It has the board picture, the steps that build the string, the string by position, and the printed output.

**Next:** type the row 2 assert into `test_hive.py`, using the expected value from §3b, then run `python -m pytest` and tell me the result.

Skipped: rows 3 to 5. Risk: a missing space gives `"SS\n"`, which fails, so check the space in your assert.

---
---


Pytest is green: 9 passed. But `test_conf2str` has one assert, row 2. Rows 1, 3, 4 and 5 are missing, so `conf2str` isn't tested yet. I've recorded that in the worksheet: row 2's expected value is filled in, and the Done section says rows 1, 3, 4 and 5 are still open.

From now on, each step goes in the worksheet as we go, with the chat pointing to it.

**Question:** what does `conf2str([Queen(0,0,True)])` give? Use the same string format as row 2.

Skipped: rows 1, 4 and 5, which come after this one. Risk: row 1 is the brief's full example, so a mistake in the indent shows up there.

---
---


Row 3 is recorded in the worksheet as `"Q\n"`, and that matches what I expected.

**Question:** what does `conf2str([Spider(0,0,False), Queen(1,0,False)])` give? That's row 4. Both pieces are black, and they sit side by side on `y = 0`.

Skipped: row 5, which needs two rows of output. Risk: row 4 checks both the lowercase letters and the space between cells, so it catches the two mistakes we've already seen.

---
---


Row 4 is recorded as `"s q\n"`.

**Question:** row 5 has two rows, one above the other. Which row gets the indent, the top row (`y = 1`) or the bottom row (`y = 0`)?

Skipped: the number of spaces, which comes after this. Risk: row 5 is the only test with a row above another, so an indent in the wrong row shows up as a failed string.

---
---


Yes, the top row. The bottom row is at `ymin`, so it gets `y - ymin = 0` spaces, and the top row gets `1 - 0 = 1`.

**Question:** how many spaces come before the `S` in the top row of row 5?

Skipped: the bottom row's string, which has no indent. Risk: if the top row is indented by two, the whole string fails, since the test compares the exact characters.

---
---


Rows 2 to 5 are recorded in the worksheet. Row 1 is the brief's full example, and its expected value is already in the table.

**Next:** add rows 1, 3, 4 and 5 to `test_conf2str` in `test_hive.py`, then run `python -m pytest -v`. Tell me the result and the line that fails, if any.

Skipped: `save_board`, which is exempt from tests and still needs writing. Risk: row 1 checks the indent for every row at once, so it's the most likely to fail.

---
---


Only for row 1. It uses `B1`, so `test_conf2str` needs the five pieces and `B1` defined inside it, copied from `test_piece_at`.

Rows 2 to 5 build their pieces inline, as row 2 already does. For example, `conf2str([Queen(0,0,True)])` needs no setup.

Skipped: nothing new. Risk: if `B1` is defined in another test function, row 1 fails with a `NameError`.

---
---
