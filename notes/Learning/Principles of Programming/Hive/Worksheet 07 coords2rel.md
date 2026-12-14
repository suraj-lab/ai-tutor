---
topic: "Hive project — coords2rel"
lecture: "[[01 Simple data types]] (00:12:00–00:12:18 `+` joins strings); [[03 Conditions]] (if, `and`, `!=`); uses piece_at ([[Worksheet 03 piece_at]]) and piece2repr ([[Worksheet 05 piece2repr]])"
source: "Project brief: coords2rel (Hint: use piece_at, use piece2repr; any valid reference to (x,y) is acceptable)"
---
# Worksheet 07 — coords2rel

Back to [[project-2]] · previous: [[Worksheet 06 rel2coords]]

## The contract

```python
def coords2rel(x : int, y : int, B: Board, ex : Piece) -> str:
    '''
    for the cell with coordinates (x,y) returns the string of
    the form form '@i' prefixed or suffixed by either of
    '\',  '-', or '/' referring to (x,y);
    the piece referring to (x,y) must be different from ex;
    assumes such string exists

    Hint:
    - use piece_at
    - use piece2repr
    '''
```

Brief: "For the coords2rel function, any output that is a valid reference to (x,y) is acceptable."

**In plain words:** `rel2coords` turns `'S2-'` into a cell. `coords2rel` goes the other way: it takes a cell and finds a piece *next to it* to name it by. The piece used can't be `ex` (later, `ex` will be the piece that is moving, so it can't be used to describe where it's going).

## Board B1

```
  . s q      ← y = 1
 Q S .       ← y = 0
S . .        ← y = -1
```

`ws1` (-1,-1), `wq1` (-1,0), `ws2` (0,0), `bs1` (0,1), `bq1` (1,1).

The six symbols (from [[Worksheet 06 rel2coords]]):

| written | cell it means |
|---|---|
| `\@i` | `(p.x-1, p.y+1)` |
| `-@i` | `(p.x-1, p.y)` |
| `/@i` | `(p.x, p.y-1)` |
| `@i\` | `(p.x+1, p.y-1)` |
| `@i-` | `(p.x+1, p.y)` |
| `@i/` | `(p.x, p.y+1)` |

## Q1 — a reference by hand

Cell `(1, 0)` is the empty `.` to the right of `S` on row `y = 0`.

| piece used | its position | string that refers to `(1, 0)` |
|---|---|---|
| `S2` | (0, 0) | `'S2-'` ✅ (you wrote `@i-`: right symbol and side; with the real name it's `S2-`) |

## Q2 — the table turned round

In the code we start from the cell `(x, y)` and look at each neighbour. If a piece `p` is sitting at that neighbour, which string names `(x, y)`?

| a piece `p` sits at | string to return                                         |
| ------------------- | -------------------------------------------------------- |
| `(x-1, y)`          | `@i-` ✅ (this is Q1: `S2` at (0,0) is one left of (1,0)) |
| `(x+1, y)`          | `-@i` ✅ (cell (-1,1), `s1` at (0,1) → `'-s1'`; you wrote `-i`, name left out) |
| `(x, y-1)`          | `@i/` ✅ (cell (-1,1), `Q1` at (-1,0) → `'Q1/'`; first try `/@i` was the opposite way: it gives (-1,-1)) |
| `(x, y+1)`          | `/@i` ✅ (cell (1,0), `q1` at (1,1) → `'/q1'`) |
| `(x-1, y+1)`        | `@i\` ✅ (cell (1,0), `s1` at (0,1) → `'s1\'`; check: (0+1, 1-1) = (1,0)) |
| `(x+1, y-1)`        | `\@i` ✅ (cell (-1,1), `S2` at (0,0) → `'\S2'`, the brief's own example; first try `@i-` gave (1,0)) |

## Q3 — the code

One block per row of Q2. Row 1 in words: *look at `(x-1, y)`; if a piece is there and it isn't `ex`, return its name with `-` after it.*

- `piece_at(x-1, y, B)` → the piece there, or `None` ([[Worksheet 03 piece_at]])
- `piece2repr(p, B)` → its name, e.g. `'S2'` ([[Worksheet 05 piece2repr]])
- `+` joins two strings: `'S2' + '-'` → `'S2-'` ([[01 Simple data types]] 00:12:00–00:12:18)
- In code, one backslash is written `'\\'` (brief, under rel2coords)

```python
def coords2rel(x : int, y : int, B: Board, ex : Piece) -> str:
  p = piece_at(x-1, y, B)
  if p != None and p != ex:      # ✅ both written by you (2nd after a case table)
    return piece2repr(p, B) + '-'  # ✅ (first try '\\' + ... was row 6's string; fixed after a number check)
  # rows 2–6: same three lines, other cell and string
```

> [!tip] The one idea
> A string like `-s1` or `Q1/` is a pointer: "the cell **adjacent** to this piece, on this side". `coords2rel` looks at the six neighbours of `(x, y)`, takes the first piece that isn't `ex`, and describes `(x, y)` from that piece's point of view.

```
y = 1        . - s   q        -s1 : "-" on the LEFT of s1 → cell left of s1      = (-1, 1)
            /
y = 0      Q   S   .          Q1/ : "/" on the RIGHT of Q1 → cell up-right of Q1 = (-1, 1)
```

## Q4 — tests (5 asserts, `assert result in [...]` because several answers are valid)

Code finished 14/12: six blocks, one per Q2 row. First run: `SyntaxError: unterminated string literal` — `'\'` written with one backslash in two blocks; fixed to `'\\'`. Tutor check: every result fed back into `rel2coords` gives the original cell (5 cells × `ex` = None / `S2`).

### How one test line works

[[31 Unit tests and test driven development]] 00:05:10–00:09:34: a test gives an **input**, gets the **actual result**, and checks it against the **expected result**; `assert` raises `AssertionError` if the check is false. Files and functions start with `test_`, and `pytest` runs them. The brief's hint for several correct answers is `assert result in [...]`.

```
assert coords2rel(1, 0, B1, ws2)  in  ['/q1', 's1\\']
       └──────── input ────────┘      └── expected: any of these ──┘
                │
                ▼  your function runs
         actual = '/q1'
                │
                ▼
   '/q1' in ['/q1', 's1\\']  →  True  →  pass (nothing printed)
   if False                    →  AssertionError, pytest shows FAILED
```

The list holds **every** string that correctly names the cell, so the test passes whichever block of your function answers first.

To list the valid answers for a cell: look at all six neighbours, skip `ex`, and turn each piece found into its string with the Q2 table.

| call | neighbours that are pieces (not `ex`) | valid answers |
|---|---|---|
| `coords2rel(1, 0, B1, ws2)` | `q1` at (1,1), `s1` at (0,1) (`S2` skipped: it's `ex`) | `['/q1', 's1\\']` (given) |
| `coords2rel(-1, 1, B1, ws2)` | `s1` at (0,1), `Q1` at (-1,0) (`S2` at (0,0) skipped: `ex`) | `['-s1', 'Q1/']` ✅ yours (after a neighbour table; piece names given) |
| ? | ? | ? |
| ? | ? | ? |
| ? | ? | ? |


I've created **Hive/Worksheet 07 coords2rel** and linked it, so open that note in Obsidian.

**What the function does:** `rel2coords` turns `'S2-'` into a cell. `coords2rel` goes the other way. You give it a cell `(x, y)`, and it names that cell by a piece *next to it*. The brief accepts any valid name. The only rule is that the piece you use can't be `ex`. Later on, `ex` will be the piece that's moving, so it can't describe where it's going.

Methods: the brief says to use `piece_at` (Worksheet 03) and `piece2repr` (Worksheet 05). Joining strings with `+` comes from [[01 Simple data types]], 00:12:00–00:12:18.

Board B1:
```
  . s q      ← y = 1
 Q S .       ← y = 0
S . .        ← y = -1
```
`S2` is at (0, 0).

| written | cell it means |
|---|---|
| `\@i` | `(p.x-1, p.y+1)` |
| `-@i` | `(p.x-1, p.y)` |
| `/@i` | `(p.x, p.y-1)` |
| `@i\` | `(p.x+1, p.y-1)` |
| `@i-` | `(p.x+1, p.y)` |
| `@i/` | `(p.x, p.y+1)` |

**Q1:** Cell `(1, 0)` is the empty `.` just to the right of `S` on row `y = 0`. Using `S2`, what string refers to `(1, 0)`?

---
---


Correct: east, written as a suffix. With the real name filled in, it's **`'S2-'`**.

That gives the first row of Q2 for free. `S2` at (0,0) is one step **left** of the cell (1,0), so it's the `(x-1, y)` row.

```
  . s q      ← y = 1
 Q S .       ← y = 0
S . .        ← y = -1
```

| a piece `p` sits at | string to return |
|---|---|
| `(x-1, y)` | `@i-` ✅ |
| `(x+1, y)` | `-@i` ✅ (cell (-1,1), `s1` at (0,1) → `'-s1'`; you wrote `-i`: right symbol and side, name left out) |

**Q2, row 2:** Take cell `(-1, 1)`, the `.` at the top left. `s1` is at `(0, 1)`, one step **right** of it. Using `s1`, what string refers to `(-1, 1)`?

---
---


You've got the symbol and the side right: `-` goes in front, meaning west. But the name has to be the piece's real name. Here that's `s1`, so the string is **`'-s1'`**. In the code, `piece2repr` will produce that `s1` part for you.

```
  . s q      ← y = 1
 Q S .       ← y = 0
S . .        ← y = -1
```

| a piece `p` sits at | string to return |
|---|---|
| `(x-1, y)` | `@i-` ✅ |
| `(x+1, y)` | `-@i` ✅ |
| `(x, y-1)` | `@i/` ✅ (cell (-1,1), `Q1` at (-1,0) → `'Q1/'`; first try `/@i` was the opposite direction, checked with numbers: it gives (-1,-1)) |

**Q2, row 3:** Same cell, `(-1, 1)`. `Q1` is at `(-1, 0)`, directly **below** it in `(x, y)` terms. Using `Q1`, what string refers to `(-1, 1)`? Write it with the real name.

---
---


Not quite. Let's check it with numbers. `/@i` means the cell `(p.x, p.y-1)`. With `Q1` at `(-1, 0)`, that's `(-1, 0-1) = (-1, -1)`. That cell is the `S` at the bottom left, not our cell `(-1, 1)`.

```
  . s q      ← y = 1
 Q S .       ← y = 0
S . .        ← y = -1
```

The cell we want is `(-1, 1)`, which is `Q1`'s position with **y + 1**: `(p.x, p.y+1)`.

| written | cell it means |
|---|---|
| `\@i` | `(p.x-1, p.y+1)` |
| `-@i` | `(p.x-1, p.y)` |
| `/@i` | `(p.x, p.y-1)` |
| `@i\` | `(p.x+1, p.y-1)` |
| `@i-` | `(p.x+1, p.y)` |
| `@i/` | `(p.x, p.y+1)` |

**Q2, row 3 (retry):** Which row of this table gives `(p.x, p.y+1)`? Write the string for `(-1, 1)` using the name `Q1`.

---
---


Correct. For this cell it's **`'Q1/'`**. As in Worksheet 06, the same symbol on the other side points the opposite way, and that's what happened on your first try.

```
  . s q      ← y = 1
 Q S .       ← y = 0
S . .        ← y = -1
```

| a piece `p` sits at | string to return |
| ------------------- | ---------------- |
| `(x-1, y)`          | `@i-` ✅          |
| `(x+1, y)`          | `-@i` ✅          |
| `(x, y-1)`          | `@i/` ✅          |
| `(x, y+1)`          | ?                |

**Q2, row 4:** Take cell `(1, 0)`, the `.` to the right of `S` again. `q1` is at `(1, 1)`, one step **above** it in `(x, y)` terms, so `p` is at `(x, y+1)`. What string refers to `(1, 0)` using `q1`?

---
---


Correct. For this cell it's **`'/q1'`**. That's the same symbol you tried first on row 3, and here it's the right one, because `p` is now on the other side of the cell.

```
  . s q      ← y = 1
 Q S .       ← y = 0
S . .        ← y = -1
```

| a piece `p` sits at | string to return |
| ------------------- | ---------------- |
| `(x-1, y)`          | `@i-` ✅          |
| `(x+1, y)`          | `-@i` ✅          |
| `(x, y-1)`          | `@i/` ✅          |
| `(x, y+1)`          | `/@i` ✅          |
| `(x-1, y+1)`        | @i\              |
| `(x+1, y-1)`        | ?                |

**Q2, row 5:** Same cell, `(1, 0)`. `s1` is at `(0, 1)`, one step left and one up, so `p` is at `(x-1, y+1)`. What string refers to `(1, 0)` using `s1`?

(If Obsidian has the worksheet open, refresh it. It re-saved the table once and wiped two answers, which I've now put back.)

---
---


Correct, `'s1\'`. Check: `@i\` means `(p.x+1, p.y-1)`. With `s1` at `(0, 1)`, that's `(0+1, 1-1) = (1, 0)` ✅.

```
  . s q      ← y = 1
 Q S .       ← y = 0
S . .        ← y = -1
```

| a piece `p` sits at | string to return |
|---|---|
| `(x-1, y)` | `@i-` ✅ |
| `(x+1, y)` | `-@i` ✅ |
| `(x, y-1)` | `@i/` ✅ |
| `(x, y+1)` | `/@i` ✅ |
| `(x-1, y+1)` | `@i\` ✅ |
| `(x+1, y-1)` | ? |

**Q2, last row:** Take cell `(-1, 1)`, the top-left `.`. `S2` is at `(0, 0)`, one step right and one down, so `p` is at `(x+1, y-1)`. What string refers to `(-1, 1)` using `S2`?

---
---


Not this one. Check it with numbers: `@i-` means `(p.x+1, p.y)`. With `S2` at `(0, 0)`, that's `(1, 0)`, the empty cell to the right of `S`. That's the Q1 cell, not `(-1, 1)`.

```
  . s q      ← y = 1
 Q S .       ← y = 0
S . .        ← y = -1
```

We need `(-1, 1)`, which is `S2`'s position with **x − 1, y + 1**: `(p.x-1, p.y+1)`.

| written | cell it means | used in Q2? |
|---|---|---|
| `\@i` | `(p.x-1, p.y+1)` | |
| `-@i` | `(p.x-1, p.y)` | row 2 |
| `/@i` | `(p.x, p.y-1)` | row 4 |
| `@i\` | `(p.x+1, p.y-1)` | row 5 |
| `@i-` | `(p.x+1, p.y)` | row 1 |
| `@i/` | `(p.x, p.y+1)` | row 3 |

**Q2, last row (retry):** Which written form gives `(p.x-1, p.y+1)`? Write it with the name `S2`.

---
---


Correct: **`'\S2'`**. That's the brief's own example in reverse, since `rel2coords('\\S2', B1) == (-1, 1)`.

The Q2 table is now complete, and it covers all six symbols:

| a piece `p` sits at | string to return |
|---|---|
| `(x-1, y)` | `@i-` |
| `(x+1, y)` | `-@i` |
| `(x, y-1)` | `@i/` |
| `(x, y+1)` | `/@i` |
| `(x-1, y+1)` | `@i\` |
| `(x+1, y-1)` | `\@i` |

**Q3: the code.** Each row becomes three lines. Here's row 1 in words: *look at `(x-1, y)`. If there's a piece there and it isn't `ex`, return its name with `-` after it.*

- `piece_at(x-1, y, B)` gives the piece there, or `None`
- `piece2repr(p, B)` gives its name, e.g. `'S2'`
- `+` joins strings (lecture 01, 00:12:00): `'S2' + '-'` gives `'S2-'`

```python
def coords2rel(x : int, y : int, B: Board, ex : Piece) -> str:
  p = piece_at(x-1, y, B)
  if ? and ?:
    return ?
```

Fill in the three `?` for row 1. You can write them in the worksheet or here.

---
---


I've checked `hive.py`. So far you have:

```python
  p = piece_at(x-1, y, B)
  if p != None
```

**`p != None` is right.** That's the first `?`: "there is a piece there".

The `if` has to let the code through only when **both** of these are true:

| case on B1 | what's at `(x-1, y)` | should this block return? | why |
|---|---|---|---|
| cell `(1, 0)`, `ex` is `Q1` | `S2` | yes | a piece, and not `ex` |
| cell `(1, -1)`, `ex` is `Q1` | nothing (`None`) | no | `p != None` is False ✅ already handled |
| cell `(1, 0)`, `ex` is `S2` | `S2` | **no** | the piece **is** `ex` |

The last row is the one still missing. `p != None` is True there, so your line would wrongly let it through.

**Second `?`:** using `p` and `ex`, what condition is True in row 1 but False in row 3? It's the same `!=` you just used.

---
---


Right. Row 3 of the case table (`p` is `S2`, `ex` is `S2`) now gives `False`, so the block is skipped.

```python
def coords2rel(x : int, y : int, B: Board, ex : Piece) -> str:
  p = piece_at(x-1, y, B)
  if p != None and p != ex:
    return ?
```

Remember to put a `:` at the end of the `if` line in `hive.py`.

**Last `?`:** row 1 of Q2 says the string is `@i-`. `piece2repr(p, B)` gives the `@i` part, for example `'S2'`. Write the `return` line that joins it with `'-'`.

---
---


The `:` is there, and joining the strings with `+` is the right shape. But the symbol doesn't match this block. Here's what's in the file:

```python
  p = piece_at(x-1, y, B)
  if p != None and p != ex:
    return '\\' + piece2repr(p,B)
```

Check it with numbers. For cell `(1, 0)`, `p` is `S2` at `(0, 0)`, so this returns `'\S2'`. `\@i` means `(p.x-1, p.y+1) = (-1, 1)`, which is the top-left `.`, not `(1, 0)`.

This block looks at `(x-1, y)`. That's **row 1** of your Q2 table:

| a piece `p` sits at | string to return |
|---|---|
| `(x-1, y)` | `@i-` |

**Fix:** which symbol does row 1 use, and does it go before or after `piece2repr(p,B)`? Change the `return` line to match.

---
---


Yes, that's row 1 done:

```python
def coords2rel(x : int, y : int, B: Board, ex : Piece) -> str:
  p = piece_at(x-1, y, B)
  if p != None and p != ex:
    return piece2repr(p,B) + '-'
```

Check: for cell `(1, 0)`, `p` is `S2`, so it returns `'S2-'` ✅.

**Next:** rows 2–6 work the same way. Each one is the same three lines with a different cell in `piece_at` and a different string in `return`. Take both from your table:

| a piece `p` sits at | string to return |
|---|---|
| `(x-1, y)` | `@i-` ✅ written |
| `(x+1, y)` | `-@i` |
| `(x, y-1)` | `@i/` |
| `(x, y+1)` | `/@i` |
| `(x-1, y+1)` | `@i\` |
| `(x+1, y-1)` | `\@i` |

Write the five blocks under the first one in `hive.py`, all at the same indent. Remember that a backslash in code is `'\\'`. Tell me when they're written.

---
---


The logic in all six blocks is right: every cell matches its string from your table. But the file doesn't load yet, because of the backslash. Python stops here:

```
  File "hive.py", line 108
    return piece2repr(p,B)+ '\'
                            ^
SyntaxError: unterminated string literal (detected at line 108); perhaps you escaped the end quote?
```

Inside a string, `\'` means "a quote character", so the string never closes. That's why the brief says to write a backslash as **two** characters in code. Your `rel2coords` does the same: `s[0] == '\\'`.

The same slip appears twice:

```python
    return piece2repr(p,B)+ '\'     # line 108
    ...
    return '\'+piece2repr(p,B)      # last block
```

**Fix:** change both `'\'` to `'\\'`, then tell me.

---
---


`hive.py` loads now and `pytest` still gives 4 passed. I fed every result from `coords2rel` back into your `rel2coords`, and each one gave the original cell:

| cell | `ex` | `coords2rel` gives | `rel2coords` of that |
|---|---|---|---|
| (1, 0) | — | `'S2-'` | (1, 0) ✅ |
| (1, 0) | `S2` | `'/q1'` | (1, 0) ✅ |
| (-1, 1) | `S2` | `'-s1'` | (-1, 1) ✅ |
| (0, -1) | `S2` | `'S1-'` | (0, -1) ✅ |

**Q4: tests.** The brief accepts any valid reference, so each assert checks that the result is **in** a list of valid answers. As usual, I've given row 1:

```python
def test_coords2rel():
    # same five B1 lines as your other tests
    assert coords2rel(1, 0, B1, ws2) in ['/q1', 's1\\']
```

For cell `(1, 0)` with `ex = ws2`, the neighbours that are pieces are `q1` at (1,1) and `s1` at (0,1). `S2` is skipped because it's `ex`.

```
  . s q      ← y = 1
 Q S .       ← y = 0
S . .        ← y = -1
```

Add `test_coords2rel` to `test_hive.py` with row 1 plus **4 asserts of your own**: pick a cell and an `ex`, then list every valid answer. Run `python -m pytest` and tell me when it's done.

---
---


I'd rather not write these ones for you. `test_hive.py` is part of your assessed submission: tests are 25% of the mark, and the brief says your earlier versions get reviewed too. If I write the asserts, that part of the mark isn't yours.

I can make it much shorter, though. I'll pick the cells and the `ex`, and you just fill in the answers:

| # | call | valid answers |
|---|---|---|
| 1 | `coords2rel(1, 0, B1, ws2)` | `['/q1', 's1\\']` (given) |
| 2 | `coords2rel(-1, 1, B1, ws2)` | ? |
| 3 | `coords2rel(0, -1, B1, ws2)` | ? |
| 4 | `coords2rel(-2, 0, B1, ws2)` | ? |
| 5 | `coords2rel(1, 0, B1, bq1)` | ? |

```
  . s q      ← y = 1
 Q S .       ← y = 0
S . .        ← y = -1
```

For each one: find the pieces touching the cell, skip `ex`, and look up the string in your Q2 table.

**Start with row 2:** cell `(-1, 1)`, `ex = ws2`. Which pieces touch it, and what are the valid strings?

---
---


Sure. Here's one test line followed step by step, using lecture 31 (00:05:10–00:09:34). A test gives an **input**, gets the **actual result**, and checks it against the **expected result**. `assert` stops with an `AssertionError` if the check is False.

```
assert coords2rel(1, 0, B1, ws2)  in  ['/q1', 's1\\']
       └──────── input ────────┘      └── expected: any of these ──┘
                │
                ▼  your function runs
         actual = '/q1'
                │
                ▼
   '/q1' in ['/q1', 's1\\']  →  True  →  pass (nothing printed)
   if it were False           →  AssertionError, pytest shows FAILED
```

**Why a list and not `==`:** cell `(1, 0)` touches two pieces that aren't `ex`, `q1` and `s1`, so two strings are both correct names for it. The brief says either is acceptable, and its hint is `assert result in [...]`. The list holds every correct name, so the test passes whichever one your function returns first. Your function returns `'/q1'`.

```
  . s q      ← y = 1
 Q S .       ← y = 0
S . .        ← y = -1
```

(This is also in the worksheet under Q4.)

**Check question:** suppose `coords2rel` had a bug and ignored `ex`, so it returned `'S2-'` for this call. Would this assert pass or fail, and why?

---
---


Yes, it would fail. `'S2-'` isn't in `['/q1', 's1\\']`, so `in` gives False and pytest shows FAILED. That's the point of the test: `S2` is `ex`, so `'S2-'` must never come back, and the list leaves it out on purpose. A test like this catches a function that forgets the `ex` check.

Now row 2. To list the valid answers, check the cell's six neighbours one by one:

```
  . s q      ← y = 1
 Q S .       ← y = 0
S . .        ← y = -1
```

**Cell `(-1, 1)`, `ex = ws2`:**

| `p` sits at  | that cell | piece there? | string |
| ------------ | --------- | ------------ | ------ |
| `(x-1, y)`   | (-2, 1)   | No           |        |
| `(x+1, y)`   | (0, 1)    | Yes          |        |
| `(x, y-1)`   | (-1, 0)   | Yes          |        |
| `(x, y+1)`   | (-1, 2)   | No           |        |
| `(x-1, y+1)` | (-2, 2)   | No           |        |
| `(x+1, y-1)` | (0, 0)    | Yes          |        |

**Fill the "piece there?" column:** for each cell, which piece is there (`S1`, `Q1`, `S2`, `s1`, `q1`), or none? Use the board and the positions `ws1` (-1,-1), `wq1` (-1,0), `ws2` (0,0), `bs1` (0,1), `bq1` (1,1).

---
---


All six are right. Here are the names of the three pieces:

| `p` sits at  | that cell | piece there? | string          |
| ------------ | --------- | ------------ | --------------- |
| `(x-1, y)`   | (-2, 1)   | No           | —               |
| `(x+1, y)`   | (0, 1)    | Yes: `s1`    | -s1             |
| `(x, y-1)`   | (-1, 0)   | Yes: `Q1`    | ?               |
| `(x, y+1)`   | (-1, 2)   | No           | —               |
| `(x-1, y+1)` | (-2, 2)   | No           | —               |
| `(x+1, y-1)` | (0, 0)    | Yes: `S2`    | skip, it's `ex` |

Your Q2 table, for the string pattern:

| `p` sits at | string |
|---|---|
| `(x+1, y)` | `-@i` |
| `(x, y-1)` | `@i/` |

**Fill the two `?`:** what string does `s1` give, and what does `Q1` give? Those two make the answer list for row 2.

---
---


`-s1` ✅

The `Q1` row is still `?`. You've actually done this exact one before: Q2 row 3 used the same cell `(-1, 1)` and the same `Q1` at `(-1, 0)`.

| `p` sits at | string pattern | this piece | string |
| ----------- | -------------- | ---------- | ------ |
| `(x, y-1)`  | `@i/`          | `Q1`       | Q1/    |

**Fill it in:** put `Q1` where `@i` is. What do you get?

---
---


`Q1/` ✅. So for cell `(-1, 1)` with `ex = ws2`, the valid answers are `'-s1'` and `'Q1/'`. That's row 2 of the tests:

| # | call | valid answers |
|---|---|---|
| 1 | `coords2rel(1, 0, B1, ws2)` | `['/q1', 's1\\']` |
| 2 | `coords2rel(-1, 1, B1, ws2)` | `['-s1', 'Q1/']` ✅ |
| 3 | `coords2rel(0, -1, B1, ws2)` | ? |
| 4 | `coords2rel(-2, 0, B1, ws2)` | ? |
| 5 | `coords2rel(1, 0, B1, bq1)` | ? |

**Now put it in the file.** In `test_hive.py`, add `def test_coords2rel():` at the bottom. Copy the five B1 lines from `test_rel2coords`, then write the asserts for rows 1 and 2, following the row 1 pattern. Tell me when it's in, and I'll read it.

---
---


No problem, let's use a picture this time. The string is a pointer: the symbol sits on the side of the name where the cell is, and its shape shows the direction.

```
y = 1        . - s   q        -s1 : "-" is on the LEFT of s1, and - is flat
            /                       → the cell just LEFT of s1   = (-1, 1)
y = 0      Q   S   .
                              Q1/ : "/" is on the RIGHT of Q1, and / leans up
y = -1   S   .   .                  → the cell UP-RIGHT of Q1    = (-1, 1)
```

Both pointers land on the same `.`, so both strings name `(-1, 1)`. That's why the list has both. `S2` at (0,0) touches it too, with `\S2` (up-left of S2), but `S2` is `ex`, so it's left out.

This is the brief's own table ("Relative positions"): `-0` = west, `0/` = north east.

**Check:** in the same picture, `q1` is at `(1, 1)`. Which cell does `-q1` point to? Give the `(x, y)` and what's there.

If this is getting too much for tonight, say so and I'll save exactly where we stopped.

---
---


Yes, exactly. Each string says "the cell **next to** this piece, on this side". `coords2rel` finds a piece adjacent to the cell and describes the cell from that piece's point of view.

Let's confirm it with numbers:

```
y = 1        .   s   q
y = 0      Q   S   .
y = -1   S   .   .
```

**Check:** `q1` is at `(1, 1)`. `-q1` means "the cell adjacent to `q1`, on its left". What `(x, y)` is that, and what's there?

---
---


Correct: `(0, 1)`, and `s1` is there. So `-q1` names a cell that's already occupied. That's allowed. A string just names a cell, whether or not something is in it.

Back to the tests:

| #   | call                         | valid answers      |
| --- | ---------------------------- | ------------------ |
| 1   | `coords2rel(1, 0, B1, ws2)`  | `['/q1', 's1\\']`  |
| 2   | `coords2rel(-1, 1, B1, ws2)` | `['-s1', 'Q1/']` ✅ |
| 3   | `coords2rel(0, -1, B1, ws2)` | [']                |
| 4   | `coords2rel(-2, 0, B1, ws2)` | ?                  |
| 5   | `coords2rel(1, 0, B1, bq1)`  | ?                  |

**Next:** in `test_hive.py`, add `def test_coords2rel():` at the bottom. Copy the five B1 lines from `test_rel2coords`, then write the asserts for rows 1 and 2. Tell me when it's in.

---
---


I'll still keep out of `test_hive.py`, since the tests count toward your mark. But rows 1 and 2 are already worked out (row 1 I gave you, row 2 is your answer), so this is just copying them into Python:

```python
def test_coords2rel():
    ws1 = Spider(-1,-1,True)
    wq1 = Queen(-1,0, True)
    ws2 = Spider(0,0, True)
    bs1 = Spider(0,1,False)
    bq1 = Queen(1,1, False)
    B1 = [ws1, bq1, ws2, bs1, wq1]
    assert coords2rel(1, 0, B1, ws2) in ['/q1', 's1\\']
    assert coords2rel(-1, 1, B1, ws2) in ['-s1', 'Q1/']
```

The first six lines are the same as in your other tests. Each `assert` line is: call, `in`, then the list from the table. Type it in yourself (don't paste) and run `python -m pytest`. You should see **5 passed**.

Rows 3–5 work the same way: a neighbour table like the one you just did, about 3 short answers each.

**Which do you want:** type this in and do row 3 now, or type it in, run pytest, and stop for tonight? If you stop, I'll save the spot, and rows 3–5 plus `is_surrounded` move to tomorrow.

---
---


I've saved tonight's progress and pushed it as `2026-12-14 progress: Hive coords2rel`.

**Tonight:**
- ✅ **`coords2rel` is finished.** It has six blocks. I checked it on B1: for 5 cells, each with and without `ex = S2`, the result fed back into `rel2coords` gives the original cell.
- 🟡 **`test_coords2rel` still needs writing.** Before you close, type rows 1–2 from my last message into the file and run `python -m pytest`. You should see 5 passed.
- You're now **one evening behind**. `coords2rel` was Sunday's optional item, and `is_surrounded` and `can_step` didn't get done.

**Tomorrow (Tue 15):**
1. Test rows 3–5 (about 5 minutes):
   - `coords2rel(0, -1, B1, ws2)`
   - `coords2rel(-2, 0, B1, ws2)`
   - `coords2rel(1, 0, B1, bq1)`

   Use one neighbour table each, the same as row 2.
2. `is_surrounded` and `can_step`.
3. Tuesday's own `move_to`, `save_board` and `conf2str`. Thu 17 takes whatever doesn't fit.

The session rating in `00 Progress.md` records that rows 1–2 of the test were given to you as full code.

---
I couldn't see whether you typed rows 1–2 or ran pytest afterwards. `~/Projects/project-ii` still has **no git commits**, and the brief says your earlier versions are reviewed, so commit `hive.py` soon. The 5 worksheets and 2 practice folders from earlier sessions are still uncommitted, and I left them alone.

---
---


I've updated the progress note to say you typed rows 1–2, and that my pytest run showed the `wq2` typo. Both notes are pushed.

Tomorrow starts with test rows 3–5, then `is_surrounded` and `can_step`. Good work tonight: `coords2rel` is done, and the idea that each string names an adjacent cell will come up again in `can_step` and `move_to`.

---
I haven't seen your pytest run after the fix. `project-ii` still has no git commits.

---
---


You're right, we're behind. It's 21:40, and tonight took about 1 h 45 for one short function plus two test rows. Here's where things stand:

| | Plan (made 13/12) | Actual |
|---|---|---|
| Sun 13 + Mon 14 | `rel2coords`, `coords2rel`, `is_surrounded`, `can_step` | `rel2coords`, `coords2rel` (tests 3 of 5 still to do) |
| Left before Sun 20 | — | **15 functions** + their tests |

The pace is the bigger problem. The plan assumes 2–3 functions per weekday evening, and tonight was 1. At this pace, the 15 remaining functions don't fit in Tue–Sun.

**What helps:**
- **`is_surrounded` uses tonight's pattern:** the six neighbours plus `piece_at`. It should be quick. `can_step` and `move_to` also reuse the adjacent-cell idea.
- **The four days off (Thu–Sun) are where the real time is.** The hard ones (`is_one_hive`, Spider `generate_move`, `read_board`, `main`) belong there anyway.

**Realistic re-plan:**

| Day | Work |
|---|---|
| Tue 15 | test rows 3–5, `is_surrounded`, `can_step` |
| Wed 16 | `move_to`, `conf2str`, `save_board` |
| Thu 17 | `read_board`, `is_one_hive` |
| Fri 18 | Queen `can_follow_steps` + `generate_move`, Spider `can_follow_steps` |
| Sat 19 | Spider `generate_move`, `exists_white_move`, `get_black_move`, `endgame` |
| Sun 20 | `main`, run the scenarios |
| Mon 21 | overflow, tidy, final commit |

This only works if each function goes faster than tonight. That means more scaffolding up front from me: a skeleton straight after the plan, no paper table when the pattern repeats, and tests set up as a fill-in table. The cost is that more of the session ratings will say "skeleton given".

**Which way do you want to go?**
1. **Faster scaffolding, keep 20 Dec (+ Mon 21 overflow).** This is my recommendation, because it protects your exam revision.
2. **Same depth as tonight, let it run into 22–24 Dec**, which eats into revision.

---
I haven't changed the schedule in `project-2.md` yet. I'll do that once you pick. The time estimates come from tonight's single session only.

---
---


You're right: we decided on faster scaffolding on 13/12, and I didn't stick to it tonight. Before you wrote any code, I took you through the six-row symbol table one question at a time. That's why `coords2rel` took about 1 h 45.

So no, we're not quite on track. We're one evening behind: `is_surrounded`, `can_step` and test rows 3–5 for `coords2rel` didn't get done tonight. I've re-planned the rest of the week, and it's in `project-2.md` under Schedule and pushed:

| Day | Work |
|---|---|
| Tue 15 | test rows 3–5, `is_surrounded`, `can_step` |
| Wed 16 | `move_to`, `conf2str`, `save_board` |
| Thu 17 | `read_board`, `is_one_hive` |
| Fri 18 | Queen `can_follow_steps` + `generate_move`, Spider `can_follow_steps` |
| Sat 19 | Spider `generate_move`, `exists_white_move`, `get_black_move`, `endgame` |
| Sun 20 | `main`, run the scenarios |
| Mon 21 | overflow, tidy, final commit (now part of the plan, not spare) |

I've also written down what faster scaffolding means in steps, so the next session follows it:
1. One plain line on what the function does, plus one example on B1.
2. A code outline with blanks straight away, and you fill them in.
3. A paper table or picture only if a blank goes wrong twice, or if you say "not sure".
4. For tests, I pick the 5 calls and you fill in the expected values.

The aim is about 45 minutes per short function. Tomorrow's `is_surrounded` reuses tonight's six-neighbour pattern, so it should be a quick first test of that pace.

---
The 45-minute target is a guess based on one session. Whether you finish by the 20th depends on keeping that pace on Spider `generate_move` and `main`, and I can't predict that yet.

---
---


The pace is on me. "Cut depth" was already in the notes, I didn't follow it, and that cost you most of the evening.

The tests are a different matter, though. The same note sets out what doesn't get cut: *"you type every line of `hive.py` and `test_hive.py` (AI policy), 5 tests per function."* So writing them for you wasn't part of the faster plan. You decided that on 13/12. Where I went wrong with the tests was the time it took: I explained the idea in several steps when I could have handed you a fill-in table straight away. Step 4 of the new rules fixes that.

Tomorrow I'll follow the written steps from the first question. If I slip back into one-row-at-a-time questioning, say "cut depth" and I'll go straight to the code outline.

---
---
