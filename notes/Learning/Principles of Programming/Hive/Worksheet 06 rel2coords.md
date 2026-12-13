---
topic: "Hive project — rel2coords"
lecture: "[[08 Dictionaries, tuples and strings]] (00:23:39–00:27:20 string indexing and slicing); [[03 Conditions]] (if/elif/else); uses get_piece"
source: "Project brief: Relative positions; rel2coords (Hint: use get_piece; example rel2coords('\\\\S2', B1) == (-1, 1))"
---
# Worksheet 06 — rel2coords

Back to [[project-2]] · previous: [[Worksheet 05 piece2repr]]

## The contract

```python
def rel2coords(s: str, B: Board) -> tuple[int,int] | None:
    '''
    for s of the form '@i' prefixed or suffixed by either of
    '\',  '-', or '/' returns the coordinates (x,y) of the
    corresponding cell;
    returns None if '@i' corresponds to no piece on B

    Hint:
    - use get_piece
    '''
```

Brief's example: `rel2coords('\\S2', B1) == (-1, 1)`. In code `'\\'` is **one** backslash character (the brief: "to refer to \ inside a string in the code we must prefix it by another \").

## The six symbols (brief, "Relative positions") with the changes from [[Worksheet 01 directions]]

| written | direction | `(x, y)` change |
|---|---|---|
| `\@i` | north-west | `(x-1, y+1)` |
| `-@i` | west | `(x-1, y)` |
| `/@i` | south-west | `(x, y-1)` |
| `@i\` | south-east | `(x+1, y-1)` |
| `@i-` | east | `(x+1, y)` |
| `@i/` | north-east | `(x, y+1)` |

Same symbol, other side = opposite direction.

## Board B1

```
  . s q      ← y = 1
 Q S .       ← y = 0
S . .        ← y = -1
```

`ws1` (-1,-1), `wq1` (-1,0), `ws2` (0,0), `bs1` (0,1), `bq1` (1,1).

## Building it

### Step 1 — where is the symbol, where is the name?

| `s` | symbol | as code | name part | as code |
|---|---|---|---|---|
| `'\S2'` | `'\'` | `s[0]` | `'S2'` | `s[1:]` |
| `'S2\'` | `'\'` | `s[-1]` | `'S2'` | `s[:-1]` |

Slip: `s[:1]` gives only `'S'`; `s[:-1]` stops before the last character, so it also works for `'S10\'`.

### Step 2–5 (skeletons given with blanks — "cut depth" plan)

- Front or back: `s[0]` is a symbol → front (names start with a letter). `'\\'` in code is one backslash.
- Store `symbol`, `name`, `front` in each branch.
- Hint: `P = get_piece(name, B)`; `None` → return `None`.
- Six branches on `front` / `not front` and `symbol`.

## The finished function

```python
def rel2coords(s: str, B: Board) -> tuple[int,int] | None:
  if s[0] == '\\' or s[0] == '/' or s[0] == '-':
    symbol = s[0]
    name = s[1:]
    front = True
  else:
    symbol = s[-1]
    name = s[:-1]
    front = False
  P = get_piece(name, B)
  if P == None:
    return None
  if front and symbol == '\\':
    return (P.x-1 ,P.y+1 )
  elif front and symbol == '/':
    return(P.x,P.y-1)
  elif front and symbol == '-':
    return(P.x-1, P.y)
  elif not front and symbol == '\\':
    return (P.x+1 ,P.y-1)
  elif not front and symbol == '/':
    return(P.x, P.y+1)
  elif not front and symbol == '-':
    return(P.x+1,P.y)
```

Slip: the six-branch block was first at the left margin → `SyntaxError: 'return' outside function`; fixed by indenting.

Tutor run on B1: `\S2`→(-1,1) (brief's example ✅), `-S2`→(-1,0), `/S2`→(0,-1), `S2\`→(1,-1), `S2-`→(1,0), `S2/`→(0,1), `\S3`→None, `q1/`→(1,2).

## Tests

| # | call | expected | kind of case |
|---|---|---|---|
| 1 | `rel2coords('\\S2', B1)` | `(-1, 1)` | the brief's example (front symbol) |
| 2 | `rel2coords('S2-', B1)` | `(1, 0)` | a back symbol (given as an example) |
| 3 | `rel2coords('q1/', B1)` | `(1, 2)` | a Black piece |
| 4 | `rel2coords('\\S3', B1)` | `None` | no such piece |
| 5 | `rel2coords('/S2', B1)` | `(0, -1)` | another direction (first repeated row 2's `'S2-'`) |

`test_rel2coords` in `test_hive.py`. First run failed: typed `(-1,-1)` for row 1 (north-west goes **up**, `y+1`). Fixed → `python -m pytest`: **4 passed** (tutor-run).


Yes. The hint says **use `get_piece`**. Here's why. `'\S2'` means "the cell north-west of S2", so you first need S2's **position**. `get_piece('S2', B)` gives you the piece, and the piece has `.x` and `.y`. Then you shift by one cell in the right direction.

Open **`Hive/Worksheet 06 rel2coords.md`**. I've linked it. It holds the brief's six symbols together with your directions from Worksheet 01:

| written | direction | `(x, y)` change |
|---|---|---|
| `\@i` | north-west | `(x-1, y+1)` |
| `-@i` | west | `(x-1, y)` |
| `/@i` | south-west | `(x, y-1)` |
| `@i\` | south-east | `(x+1, y-1)` |
| `@i-` | east | `(x+1, y)` |
| `@i/` | north-east | `(x, y+1)` |

**Step 1: split the string.** The symbol sits either at the front or at the end. Using indexing and slicing (lecture 08, 00:23:39), `s[0]` is the first character and `s[-1]` is the last (lecture 07):

| `s`     | symbol | name part (to give `get_piece`) |
| ------- | ------ | ------------------------------- |
| `'\S2'` | \      | S2                              |
| `'S2\'` | \      | S2                              |

**Question:** fill in the four cells, as Python expressions (like `s[0]`) or as the actual strings, whichever you prefer.

---
---


Both rows are right. The symbol and the name are the same, and only the **side** differs. That's what decides the direction:

| `s`     | symbol | as code | name part | as code |
| ------- | ------ | ------- | --------- | ------- |
| `'\S2'` | `'\'`  | `s[0]`  | `'S2'`    | `s[1:]` |
| `'S2\'` | `'\'`  | `s[-1]` | `'S2'`    | s[:1]   |

`s[1:]` means "from index 1 to the end". For the second row you need "everything **except the last** character". A slice `s[a:b]` stops *before* `b`, and `-1` counts from the end (lectures 07 and 08).

**Question:** what slice gives `'S2'` from `'S2\'`?

---
---


Close. Check it: `s[:1]` means "from the start up to index 1, not including 1":

```
 index      0    1    2
 negative  -3   -2   -1
 s =     [ 'S', '2', '\' ]
```

| slice | stops before | gives |
|---|---|---|
| `s[:1]` | index 1 | `'S'` ✗ (only one character) |
| `s[:?]` | the last character | `'S2'` |

That works for `'S2'`, but it should work for `'S10\'` too, so count from the **end**.

**Question:** what number goes in `s[:?]` to stop just before the last character?

---
---


`s[:-1]` is right. It gives `'S2'` from `'S2\'`, and `'S10'` from `'S10\'`.

**Step 2: front or back?** The code has to decide which row of the table it's in before it slices. A name always starts with a letter (`S`, `s`, `Q`, `q`). So if `s[0]` is one of the three symbols, the symbol is at the front:

| `s` | `s[0]` | symbol at the front? |
|---|---|---|
| `'\S2'` | `'\'` | yes |
| `'-q1'` | `'-'` | yes |
| `'S2/'` | `'S'` | no → it's at the back |

One thing to know about writing it in code: a single backslash is written `'\\'`, as the brief says. `'-'` and `'/'` are written normally.

**Question:** write a condition that is `True` when `s[0]` is `'\\'`, `'-'` or `'/'`. Use the `or` pattern from `get_piece`.

---
---


That condition is right. It covers all three symbols.

**Step 3: store the pieces.** Each branch saves the symbol and the name, plus whether the symbol was at the **front**. The direction depends on which side it was on. Here's the skeleton. Fill the blanks from your step 1 table:

```python
  if s[0] == '\\' or s[0] == '/' or s[0] == '-':
    symbol = ____
    name = ____
    front = True
  else:
    symbol = ____
    name = ____
    front = False
```

| `s` | symbol | name |
|---|---|---|
| `'\S2'` (front) | `s[0]` | `s[1:]` |
| `'S2\'` (back) | `s[-1]` | `s[:-1]` |

**Question:** type the skeleton into `hive.py` with the blanks filled in. Save it and say done.

---
---


All six blanks are right.

**Step 4: the hint, `get_piece`.** Use the name to find the piece. If there isn't one, the brief says return `None`:

```python
  P = get_piece(____, B)
  if P == None:
    return ____
```

| `s` | `name` | `get_piece(name, B1)` |
|---|---|---|
| `'\S2'` | `'S2'` | `ws2` at (0, 0) |
| `'\S3'` | `'S3'` | `None` → return `None` |

**Question:** add these three lines with the blanks filled in, under the `if`/`else` (back at 2 spaces). Save it and say done.

---
---


That's right.

**Step 5: the six directions.** `front` and `symbol` together pick one row. Here's the first branch:

```python
  if front and symbol == '\\':
    return (P.x - 1, P.y + 1)        # north-west
  elif ...
```

| `front` | `symbol` | direction | return |
|---|---|---|---|
| `True` | `'\\'` | north-west | `(P.x-1, P.y+1)` ✅ given |
| `True` | `'-'` | west | `(P.x-1, P.y)` |
| `True` | `'/'` | south-west | `(P.x, P.y-1)` |
| `False` | `'\\'` | south-east | `(P.x+1, P.y-1)` |
| `False` | `'-'` | east | `(P.x+1, P.y)` |
| `False` | `'/'` | north-east | `(P.x, P.y+1)` |

For the back cases, `not front` is `True` when `front` is `False` (lecture 01).

**Question:** write all six branches in `hive.py`: one `if`, then `elif`s. Save it and say done.

---
---


All six directions are right. Each branch matches its row in the table. Python refuses to load the file, though:

```
  File "hive.py", line 80
    return (P.x-1 ,P.y+1 )
SyntaxError: 'return' outside function
```

The `if`/`elif` block starts at the **left margin**, so Python thinks `rel2coords` has already ended:

```python
  if P == None:          ← 2 spaces: inside rel2coords
    return None

if front and symbol == '\\':     ← 0 spaces: outside the function ✗
  return (P.x-1 ,P.y+1 )
```

In VS Code, select the whole `if`/`elif` block and press **Tab** once. That shifts every line right by one level, so `if` sits at 2 spaces and `return` at 4.

**Question:** indent the block, save, and say done.

---
---


`rel2coords` works. I ran it on B1, around S2 at (0, 0):

| call | result |
|---|---|
| `'\S2'` | `(-1, 1)` ✅ the brief's example |
| `'-S2'`, `'/S2'` | `(-1, 0)`, `(0, -1)` ✅ |
| `'S2\'`, `'S2-'`, `'S2/'` | `(1, -1)`, `(1, 0)`, `(0, 1)` ✅ |
| `'\S3'` | `None` ✅ |
| `'q1/'` | `(1, 2)` ✅ |

The existing tests still pass (3 passed).

**Now 5 tests.** Row 1 is the brief's own example. In a test file the backslash is written `'\\S2'`:

| # | call | expected | kind of case |
|---|---|---|---|
| 1 | `rel2coords('\\S2', B1)` | `(-1, 1)` | the brief's example |
| 2 | ? | ? | a back symbol |
| 3 | ? | ? | a Black piece |
| 4 | ? | ? | no such piece → `None` |
| 5 | ? | ? | another direction |

**Question:** fill in rows 2 to 5 on the worksheet. You can pick from the results table above.

---
---


Each row is just a line copied from my results table. Here's row 2, the `'S2-'` line:

| #   | call                     | expected  | kind of case        |
| --- | ------------------------ | --------- | ------------------- |
| 1   | `rel2coords('\\S2', B1)` | `(-1, 1)` | the brief's example |
| 2   | `rel2coords('S2-', B1)`  | `(1, 0)`  | a back symbol       |
| 3   | rel2coords('q1/', B1)    | (1, 2)    | a Black piece       |
| 4   | rel2coords('\S3', B1)    | None      | no such piece       |
| 5   | rel2coords('/S2', B1)    | (0, -1)   | another direction   |

Results to pick from:

| call | result |
|---|---|
| `'-S2'` | `(-1, 0)` |
| `'/S2'` | `(0, -1)` |
| `'S2/'` | `(0, 1)` |
| `'\S3'` | `None` |
| `'q1/'` | `(1, 2)` |

**Question:** which of these lines fits row 3, "a Black piece"? Do the same for rows 4 and 5.

---
---


Rows 3 and 4 are right. For row 4, remember that in the test file the backslash needs doubling: `'\\S3'`.

Row 5 repeats row 2 (`'S2-'`), so it doesn't test anything new:

| # | call | expected | kind of case |
|---|---|---|---|
| 2 | `rel2coords('S2-', B1)` | `(1, 0)` | a back symbol |
| 5 | `rel2coords('S2-', B1)` ✗ same | ? | another direction |

Directions still untested: `'-S2'` → `(-1, 0)`, `'/S2'` → `(0, -1)`, `'S2/'` → `(0, 1)`.

**Question:** pick one for row 5. Then write `test_rel2coords` in `test_hive.py` with all 5 asserts, build B1 inside it as before, run `python -m pytest`, and say done.

---
---


Row 5 is right: `'/S2'` → `(0, -1)`, south-west.

| # | call | expected |
|---|---|---|
| 1 | `rel2coords('\\S2', B1)` | `(-1, 1)` |
| 2 | `rel2coords('S2-', B1)` | `(1, 0)` |
| 3 | `rel2coords('q1/', B1)` | `(1, 2)` |
| 4 | `rel2coords('\\S3', B1)` | `None` |
| 5 | `rel2coords('/S2', B1)` | `(0, -1)` |

**Question:** write `def test_rel2coords():` in `test_hive.py`. Build B1 inside it, add the 5 asserts with `'\\'` for each backslash, run `python -m pytest`, and say done.

---
---


I ran it: **1 failed, 3 passed**.

```
FAILED test_hive.py::test_rel2coords - assert (-1, 1) == (-1, -1)
```

The function returned `(-1, 1)`, but the test expects `(-1, -1)`. Here's the line:

```python
    assert rel2coords('\\S2', B1) == (-1,-1)
```

| | from the table | in your test |
|---|---|---|
| `'\\S2'` → north-west of (0, 0) | `(-1, 1)` | `(-1, -1)` |

North-west goes **up** a row, so `y` goes from 0 to 1.

**Question:** fix the typo, run `python -m pytest` again, and say done.

---
---


**4 passed** (I ran it). `rel2coords` is done and tested. That's 4 of the brief's functions finished: `piece_at`, `get_piece`, `piece2repr` and `rel2coords`.

That's a day ahead of the Sunday 20 plan. Tonight's optional slot was `rel2coords` + `coords2rel`, and Monday's is `is_surrounded` + `can_step`.

**`coords2rel`** is the reverse of `rel2coords`. You give it a cell `(x, y)` and it gives back **any** valid name for that cell, like `'S2-'`. The brief's hint is to use `piece_at` and `piece2repr`, both of which you've written. The only catch is the `ex` argument: the answer must not refer to the piece that's moving.

**Question:** do `coords2rel` now, or stop here? If you stop, I'll write up the session (progress note and rating), then commit and push the notes.

---
---
