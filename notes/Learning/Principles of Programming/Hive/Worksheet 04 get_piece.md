---
topic: "Hive project — get_piece"
lecture: "[[08 Dictionaries, tuples and strings]] (00:23:39–00:27:20 string indexing and slicing); [[01 Simple data types]] (int() on a string)"
source: "Project brief: Enumeration of pieces; get_piece and rel2coords"
---
# Worksheet 04 — get_piece

Back to [[project-2]] · previous: [[Worksheet 03 piece_at]]

## The contract

```python
def get_piece(s: str, B : Board) -> Piece | None:
  '''
  for s of the form '@i' returns the piece on B
  that s refers to;
  returns None if there is no such piece
  '''
```

`@` is the kind letter (`Q`, `q`, `S`, `s`) and `i` is the number. So `'S2'` means "white spider number 2" and `'q1'` means "the black queen".

## The idea: a piece's name is not stored anywhere

A `Piece` has only `x`, `y` and `side`. The name `S2` is **worked out from where the piece sits among its own kind**.

From the brief (Enumeration of pieces):

- Count the pieces of **one side and one kind** (white spiders, black spiders).
- Number them from bottom-left to top-right: a **lower row** gets smaller numbers; in the **same row**, left gets the smaller number.
- Each queen is just `Q1` / `q1`.

## Paper item 1 — B1

```python
ws1 = Spider(-1,-1,True)
wq1 = Queen(-1,0, True)
ws2 = Spider(0,0, True)
bs1 = Spider(0,1,False)
bq1 = Queen(1,1, False)
B1 = [ws1, bq1, ws2, bs1, wq1]
```

```
  . s q      ← y = 1
 Q S .       ← y = 0
S . .        ← y = -1
```

| Piece | Position | Its name |
| ----- | -------- | -------- |
| `ws1` | (-1, -1) | Spider   |
| `wq1` | (-1, 0)  | Queen    |
| `ws2` | (0, 0)   | Spider   |
| `bs1` | (0, 1)   | Spider   |
| `bq1` | (1, 1)   | Queen    |

## Paper item 2 — the brief's enumeration board

```
   s s S      ← y = 3
  . Q .       ← y = 2
 . S .        ← y = 1
. q .         ← y = 0
```

Coordinates taken with the black queen at (0, 0) and north-east = `(x, y+1)`:

| Piece | Position |
|---|---|
| black queen | (0, 0) |
| white spider | (0, 1) |
| white queen | (0, 2) |
| black spider, top row, left | (-1, 3) |
| black spider, top row, middle | (0, 3) |
| white spider, top row, right | (1, 3) |

The brief states: `s1` is NW of the white queen, `s2` is NE of it, `S1` is NE of the black queen, `S2` is in the top row, `q1` is the black queen.

| Piece | Name |
|---|---|
| white spider (0, 1) | `S1` (the brief) |
| white spider (1, 3) | `S2` (the brief) |
| black spider (-1, 3) | `s1` (the brief) |
| black spider (0, 3) | `s2` (the brief) |

## Predict

| Call (on B1) | Returns |
|---|---|
| `get_piece('S2', B1)` | ? |
| `get_piece('s1', B1)` | ? |
| `get_piece('S3', B1)` | ? |

Corrected answers (piece **objects**, not positions — the return type is `Piece | None`):

| Call (on B1) | Returns |
|---|---|
| `get_piece('S2', B1)` | `ws2` |
| `get_piece('s1', B1)` | `bs1` |
| `get_piece('S3', B1)` | `None` |

## Building it

### Step 1 — split the name into its two parts

Method: string indexing and slicing, [[08 Dictionaries, tuples and strings]] (00:23:39–00:27:20): `st[0]` is the first character, `st[1:]` is everything from index 1 on. Turning `'2'` into `2`: `int(...)`, [[01 Simple data types]].

| `s` | `s[0]` | `s[1:]` | `int(s[1:])` |
|---|---|---|---|
| `'S2'` | `'S'` | `'2'` | `2` |

A slice of a string is still a string (`'2'`); only `int(...)` makes the number `2`.

### Step 2 — the plan (from doing it by hand)

| White spiders on B1 | Position |
|---|---|
| `S1` (`ws1`) | (-1, -1) |
| `S2` (`ws2`) | (0, 0) |

1. Split the name: letter `s[0]`, number `int(s[1:])`.
2. Keep only the pieces of **that side and that kind**.
3. Put them in numbering order (lower row first, then left to right).
4. Take the one at that number; `None` if there aren't that many.

### Step 3 — the side from the letter

| `s[0]` | side |
|---|---|
| `'S'`, `'Q'` | `True` (White) |
| `'s'`, `'q'` | `False` (Black) |

One line: `side = s[0] == 'S' or s[0] == 'Q'` ✅ (`or` from [[01 Simple data types]] 00:19:34–00:21:51). First try was `s[0] == 'W'`, which is always `False`: names never start with `W`.

### Step 4 — the kind

A `Piece` has no `kind` attribute; its class (`Spider` / `Queen`) is the kind.

> [!note] Not from the lecture
> No recording tests an object's class. Chosen: `type(p) == Spider` (`type(...)` is shown in 07/08/45 to *display* a type; comparing it with a class is not). Alternative `isinstance(p, Spider)` also works here; it differs only for parent classes (`isinstance(ws1, Piece)` is `True`, `type(ws1) == Piece` is `False`).

| `s[0]` | kind |
|---|---|
| `'S'`, `'s'` | `Spider` |
| `'Q'`, `'q'` | `Queen` |

```python
  if s[0] == 'S' or s[0] == 's':
    kind = Spider
  else:
    kind = Queen
```
✅ First try was `if s[0] == 'S':` — traced `'s1'`: `False` → `else` → `Queen` ✗. Fixed with `or`.

> [!note] Not from the lecture
> Storing a class in a variable (`kind = Spider`). Lecture 46 does the same with functions.

### Step 5 — keep only that side and kind

Method: list comprehension with a trailing `if`, [[45 Functional programming and comprehensions]] (00:10:27–00:11:23): `[x for x in collection_a if x >= 2]`.

For `'S2'` on B1 (`side = True`, `kind = Spider`):

| `p` in `B1` | `p.side == side` | `type(p) == kind` | kept? |
|---|---|---|---|
| `ws1` | ? | ? | ? |
| `bq1` | ? | ? | ? |
| `ws2` | ? | ? | ? |
| `bs1` | ? | ? | ? |
| `wq1` | ? | ? | ? |

| Piece | White? | Spider? | Keep? |
|---|---|---|---|
| `ws1` | yes | yes | ✅ |
| `bq1` | no | no | no |
| `ws2` | yes | yes | ✅ (first said no) |
| `bs1` | no | yes | no |
| `wq1` | yes | no | no |

```python
  same = [p for p in B if p.side == side and type(p) == kind]   # [ws1, ws2] for 'S2'
```
✅ Slips on the way: first tried `p.x == s[1] and p.y == s[2]` — the name holds no coordinates, and `'S2'[2]` is `IndexError: string index out of range`.

### Step 6 — numbering order

> [!note] The recording skips this
> [[48 Map filter and built-in functions]] (00:11:26–00:13:37) shows `sorted` only on a list of numbers. Sorting `Piece` objects by row then column needs `sorted(..., key=...)`, which no lecture teaches.

Chosen: **sort** (the alternative was counting how many pieces come before each one).

> [!note] Not from the lecture
> - `sorted(same, key=...)`: `key` is a function applied to each item; the list is ordered by what it returns.
> - `lambda p: (p.y, p.x)` is a one-line function with no name (lecture 46 passes named functions as arguments the same way).
> - Tuples compare item by item: first `y`; only if the `y`s are equal, then `x`. That is exactly "lower row first, then left to right".

| Piece | `(p.y, p.x)` |
|---|---|
| `ws1` | (-1, -1) |
| `ws2` | (0, 0) |

So `ws1` sorts first (`-1 < 0`).

**Decision:** `lambda` (confirmed: not in any transcript). Considered and dropped: a named helper `row_then_col` (brief allows extra functions, but you preferred no helper), and counting with no sort (all taught).

```python
  ordered = sorted(same, key=lambda p: (p.y, p.x))   # [ws1, ws2]
```
✅ First typed `(p.x, p.y)`. Checked on A (1,0), C (0,1): `(p.x, p.y)` puts C first ✗, `(p.y, p.x)` puts A (lower row) first ✅. The first item in the pair decides the order.

### Step 7 — number → index

| `n` | index |
|---|---|
| 1 | 0 |
| 2 | 1 |

Index = `n - 1` ✅ (first said `n`).

### Step 8 — too big a number → `None`

`'S3'` on B1: `ordered[2]` → `IndexError: list index out of range` (a crash, not "nothing").

`'S0'`: `n = -1`, `ordered[-1]` is the **last** item (lecture [[07 Lists and sets]] 00:05:36–00:06:14) → wrongly gave `ws2`, no error. Fix: also `None` when `n < 0`.

| name | `n` (index) | `n < 0` | `len(ordered) <= n` | `or` |
|---|---|---|---|---|
| `'S0'` | -1 | True | False | True → `None` |
| `'S1'` | 0 | False | False | False → `ws1` |
| `'S2'` | 1 | False | False | False → `ws2` |
| `'S3'` | 2 | False | True | True → `None` |

## The finished function

```python
def get_piece(s: str, B : Board) -> Piece | None:
  side = s[0] == 'S' or s[0] == 'Q'
  if s[0] == 'S' or s[0] == 's':
    kind = Spider
  else:
    kind = Queen
  same = [p for p in B if p.side == side and type(p) == kind]
  ordered = sorted(same, key=lambda p: (p.y, p.x))
  n = int(s[1:]) - 1
  if len(ordered) <= n or n < 0:
    return None
  else:
    return ordered[n]
```

Your own choices: `n` as the index (`- 1` at the start); `s[1:]` (works for `'S10'`). You first wrote it as `return None if ... else ...` (one-line conditional, **not in the recordings**), then switched to the lecture 03 block.

Tutor run on B1: `S1`→ws1, `S2`→ws2, `S3`→None, `s1`→bs1, `s2`→None, `q1`→bq1, `Q1`→wq1, `Q2`→None, `S0`→None, empty board→None.

## Tests

| # | call | expected | what kind of case |
|---|---|---|---|
| 1 | `get_piece('S2', B1)` | `ws2` | normal (row 1 given by tutor) |
| 2 | `get_piece('s1', B1)` | `bs1` | a Black piece |
| 3 | `get_piece('q1', B1)` | `bq1` | a queen (first wrote `'Q1'` → `bq1`: capital is **White**) |
| 4 | `get_piece('S3', B1)` | `None` | no such piece (first wrote `get_piece([], B1)`: `s` must be a name string) |
| 5 | `get_piece('S1', [])` | `None` | empty board |

`test_get_piece` in `test_hive.py`. First run: `NameError: name 'B1' is not defined` (list was named `B`; each test only sees its own local variables, [[26 Functions and memory]]). Fixed → `python -m pytest`: **2 passed** (tutor-run).

## Still open
- Revisit `lambda` / `key=` (not in the recordings) — the alternative is counting how many pieces come before.
- Not handled: a malformed name: `''` and `'Sx'` crash (`s[0]`, `int(...)`); `'X1'` is read as a Black queen. The brief says the program must never crash; decide whether `get_piece` or `main` guards this when we reach `main`.


`~/Projects/project-ii` is now a git repo on `main`, with nothing committed yet. Its Codio `.gitignore` already skips `__pycache__` and `.pytest_cache`.

I pulled the notes repo, which was already up to date. I also read `hive.py`, `test_hive.py` and the brief, and I created and linked **Worksheet 04 `get_piece`**. Open `Learning/Principles of Programming/Hive/Worksheet 04 get_piece.md` in Obsidian.

**Where you left off:** the three constructors, `piece_at` and `test_piece_at` are written, and the test passes.

**Today's function:** `get_piece('S2', B)` returns a piece, or `None` if there isn't one. A piece doesn't store its own name. It only has `x`, `y` and `side`. The name `S2` comes from its place in the numbering. The brief orders pieces of one side and kind bottom-left to top-right: a lower row gets the smaller number, and within a row the left piece gets it.

**Current board, B1:**
```
  . s q      ← y = 1
 Q S .       ← y = 0
S . .        ← y = -1
```
`ws1` is at (-1,-1), `wq1` at (-1,0), `ws2` at (0,0), `bs1` at (0,1) and `bq1` at (1,1).

**First question:** what is the name of each of these five pieces, for example `S1` or `q1`? Fill in the "Its name" column of paper item 1 in the worksheet.

---
---


Sure, take your time. The project is in `~/Projects/project-ii`. The worksheet is at `~/Projects/ai-tutor/notes/Learning/Principles of Programming/Hive/Worksheet 04 get_piece.md`.

I haven't changed anything since the last message. Tell me when you're ready.

---
---


We're back on Hive, Project 2. Open **`Learning/Principles of Programming/Hive/Worksheet 04 get_piece.md`** in Obsidian. I've linked it to this session. `git pull` found nothing new.

**Where you are:** `piece_at` is written and its test passes. Today's function is `get_piece('S2', B)`. A piece doesn't store a name. It only has `x`, `y` and `side`. The name comes from the brief's numbering. You take one side and one kind of piece and number from bottom-left to top-right: a lower row gets the smaller number, and in the same row the left piece does.

**Board B1:**
```
  . s q      ← y = 1
 Q S .       ← y = 0
S . .        ← y = -1
```

| Piece | Position | Its name |
|---|---|---|
| `ws1` | (-1, -1) | ? |
| `wq1` | (-1, 0) | ? |
| `ws2` | (0, 0) | ? |
| `bs1` | (0, 1) | ? |
| `bq1` | (1, 1) | ? |

**Question:** what is the name of each piece, for example `S1` or `q1`? Fill in the "Its name" column on the worksheet and send it with `/sd`.

The notes repo already had some uncommitted changes when I started: worksheets 05, 29, SVD and logic, plus a few untracked practice folders. I'll leave those out of today's commit.

---
---


Yes, I know where they are. I also added both paths to the hub note `project-2.md`.

## Where the files are
- **On this Arch desktop:** `~/Projects/project-ii/`. It holds `hive.py` (your code), `test_hive.py` (your tests), `Project brief.docx`, and the sample boards `board_examp.txt` and `new_board.txt`.
- **On the Windows laptop:** `C:\Users\suraj\Documents\project-ii`.

`project-ii` is a git repo, but it has **no commits and no remote yet**. The brief says earlier versions are reviewed, so your commit history counts toward the mark. You might want to make a first commit of what you have. I'll leave that to you.

## The game (Hive)
- **The board** is an endless honeycomb. Each cell has 6 neighbours: E `(x+1,y)`, W `(x-1,y)`, NE `(x,y+1)`, SW `(x,y-1)`, NW `(x-1,y+1)` and SE `(x+1,y-1)`.
- **The pieces:** one queen per side (`Q` white, `q` black) and any number of spiders (`S`/`s`). Pieces are never added. You only move the ones already on the board.
- **The players:** you play White by typing moves, and the computer plays Black.
- **Moving:**
  - Rule 0: every step lands on an empty cell that touches another piece.
  - Rule 1: the piece must fit through the gap.
  - Rule 2: the hive must stay connected.
  - Rule 3: a queen moves exactly 1 step.
  - Rule 4: a spider moves exactly 3 steps, all to different cells, and never back to where it started.
- **The end:** a side whose queen is surrounded on all 6 sides loses. If both queens are surrounded, or nobody can move, it's a draw.

## The plan
- **The approach:** build one function at a time in dependency order, 18 parts in all (the table is in `project-2.md`). For each one: draw a board, predict the result, then you write the code and its 5 tests straight away.
- **Three passes:** first make it work, then bring tests up to at least 5 per function (25% of the mark), then tidy up using your Battleships feedback checklist.
- **The rules we work by:** you write every line, I give hints only, and methods come from the lectures.

## Done so far (11/12)
1. ✅ Worksheet 00: the game rules, checked on real boards.
2. ✅ Worksheet 01: the six directions.
3. ✅ Worksheet 02: the `Piece`, `Queen` and `Spider` constructors (using `super().__init__`).
4. ✅ Worksheet 03: `piece_at`, plus `test_piece_at` with 5 asserts, which passes.
5. ▶ **Now: Worksheet 04, `get_piece`.** It turns a name like `'S2'` into the piece itself. We stopped on the first question, which you haven't answered yet.

**Board B1:**
```
  . s q      ← y = 1
 Q S .       ← y = 0
S . .        ← y = -1
```

| Piece | Position | Its name |
|---|---|---|
| `ws1` | (-1, -1) | ? |
| `wq1` | (-1, 0) | ? |
| `ws2` | (0, 0) | ? |
| `bs1` | (0, 1) | ? |
| `bq1` | (1, 1) | ? |

**Question:** what is each piece's name? Remember that you number one side and one kind at a time, with the lower row first, then left to right. Send your answers with `/sd`.

I haven't checked that the Windows copy matches the one on this desktop. There's no remote, so nothing syncs the two.

---
---


You have the **kind** of each piece right. A name has one more part, though:

**name = letter + number**
- **The letter shows the kind and the side.** Upper case is White (`Q`, `S`) and lower case is Black (`q`, `s`).
- **The number is its place in the count.** You count one side and one kind at a time, lower row first, then left to right. Each queen is always number 1.

So `wq1` is a white queen, and its name is **`Q1`**.

```
  . s q      ← y = 1
 Q S .       ← y = 0
S . .        ← y = -1
```

| Piece | Position | Kind   | Its name |
| ----- | -------- | ------ | -------- |
| `ws1` | (-1, -1) | Spider | S1       |
| `wq1` | (-1, 0)  | Queen  | `Q1`     |
| `ws2` | (0, 0)   | Spider | S2       |
| `bs1` | (0, 1)   | Spider | s1       |
| `bq1` | (1, 1)   | Queen  | q1       |

**Question:** what are the names of the other four pieces? Fill in the "Its name" column on the worksheet.

---
---


`ws1` = `S1` and `ws2` = `S2` are both right. The lower row comes first, so the spider at y = -1 gets number 1.

`bs1` and `bq1` both need fixing. Two hints:
1. `bs1` and `bq1` are **Black** pieces. What does that change about the letter?
2. Each side is counted **separately**, and each side has only one queen. So what number does the black queen get?

```
  . s q      ← y = 1
 Q S .       ← y = 0
S . .        ← y = -1
```

| Piece | Position | Kind | Its name |
|---|---|---|---|
| `ws1` | (-1, -1) | Spider | `S1` ✅ |
| `wq1` | (-1, 0) | Queen | `Q1` ✅ |
| `ws2` | (0, 0) | Spider | `S2` ✅ |
| `bs1` | (0, 1) | Spider | `S1` ✗ |
| `bq1` | (1, 1) | Queen | `Q2` ✗ |

**Question:** what are the correct names for `bs1` and `bq1`?

---
---


All five are correct.

| Piece | Position | Name |
|---|---|---|
| `ws1` | (-1, -1) | `S1` |
| `wq1` | (-1, 0) | `Q1` |
| `ws2` | (0, 0) | `S2` |
| `bs1` | (0, 1) | `s1` |
| `bq1` | (1, 1) | `q1` |

Now turn it round. `get_piece` takes a name and gives back the **piece object**, or `None` if no piece has that name.

```
  . s q      ← y = 1
 Q S .       ← y = 0
S . .        ← y = -1
```

| Call (on B1)          | Returns |
| --------------------- | ------- |
| `get_piece('S2', B1)` | 0,0     |
| `get_piece('s1', B1)` | 0,1     |
| `get_piece('S3', B1)` | None    |

**Question:** what does each call return? Answer with a variable name such as `ws1`, or `None`. Fill in the "Predict" table on the worksheet.

---
---


You picked the right cells, and `S3` → `None` is correct. One thing to fix: the function hands back the **piece itself**, not its position. The contract says so:

```python
def get_piece(s: str, B : Board) -> Piece | None:
```

`(0, 0)` is just a pair of numbers. The thing sitting at (0, 0) is the object `ws2`, which has `.x`, `.y` and `.side`. That's what the function returns. Later on, `rel2coords` is the one that returns `(x, y)` pairs.

| Call (on B1)          | Returns                |
| --------------------- | ---------------------- |
| `get_piece('S2', B1)` | the piece at (0,0) →   |
| `get_piece('s1', B1)` | the piece at (0,1) → ? |
| `get_piece('S3', B1)` | `None` ✅               |

**Question:** what are the first two answers as variable names?

---
---


Close. Those are the **kinds**. I'm asking for the **variable names** from B1's setup:

```python
ws1 = Spider(-1,-1,True)
wq1 = Queen(-1,0, True)
ws2 = Spider(0,0, True)
bs1 = Spider(0,1,False)
bq1 = Queen(1,1, False)
```

So `get_piece('S2', B1)` returns `ws2`, the actual object made on line 3. That's why a test can say `assert get_piece('S2', B1) == ws2`.

| Call (on B1) | Returns |
|---|---|
| `get_piece('S2', B1)` | `ws2` |
| `get_piece('s1', B1)` | ? |
| `get_piece('S3', B1)` | `None` |

**Question:** what goes in the `'s1'` row?

---
---


Correct. `'s1'` gives `bs1`. I've added the corrected table to the worksheet.

**Building it, step 1: split the name.** `get_piece` receives a string like `'S2'`, and it needs both parts:
- the **letter** `S`, which says the kind and the side
- the **number** `2`, which says the place in the count

Method: string indexing and slicing, from lecture 08 (00:23:39–00:27:20). `st[0]` is the first character, and `st[1:]` is everything from index 1 to the end. Then `int(...)` turns a digit string into a number (lecture 01).

| `s`    | `s[0]` | `s[1:]` | `int(s[1:])` |
| ------ | ------ | ------- | ------------ |
| `'S2'` | S      | 2       | 2            |

**Question:** what goes in the three `?` cells? Write each one exactly as Python would show it, quotes or no quotes.

---
---


The values are right. Only the quotes are missing, and they matter here:

| `s` | `s[0]` | `s[1:]` | `int(s[1:])` |
|---|---|---|---|
| `'S2'` | `'S'` | `'2'` | `2` |

A slice of a string is still a string, so `s[1:]` is `'2'`, with quotes. Only `int(...)` turns it into the number `2`. You need the real number because you're going to count with it.

**Step 2: the plan, before any code.** You've already found `S2` by hand on B1:

```
  . s q      ← y = 1
 Q S .       ← y = 0
S . .        ← y = -1
```

**Question:** describe in a few plain steps what you did to get from `'S2'` to the piece at (0, 0), as if you were telling someone else how to do it. No code yet.

---
---


That works when you already know the answer is at (0, 0). But `get_piece` is only given `'S2'` and the board list. Nothing tells it "(0, 0)".

Start from the name instead. `'S'` means white spider, so first look only at those:

```
  . s q      ← y = 1
 Q S .       ← y = 0
S . .        ← y = -1
```

| White spiders on B1 | Position |
| ------------------- | -------- |
| S1                  | -1,-1    |
| S2                  | 0,0      |

**Question:** which pieces are the white spiders, and where are they? Then, using the numbering rule (lower row first, then left to right), how do you decide which one is number 2?

---
---


Both white spiders and their numbers are right. You put `(-1,-1)` first because it's on the lower row. That's the numbering rule doing its job.

What you just did by hand gives the plan. It's now in the worksheet:

1. **Split** the name: the letter is `s[0]` and the number is `int(s[1:])`.
2. **Keep** only the pieces of that side and that kind.
3. **Order** them: lower row first, then left to right.
4. **Take** the one at that number, or return `None` if there aren't that many.

**Step 3: the side from the letter.** A `Piece` stores `side` as `True` for White and `False` for Black. So the code needs to turn the letter into that `True`/`False`:

| `s[0]` | side |
|---|---|
| `'S'`, `'Q'` | `True` |
| `'s'`, `'q'` | `False` |

A comparison such as `==` already gives back `True` or `False` (lecture 01, Boolean expressions).

**Question:** write one line, `side = ...`, that gives `True` for an upper-case letter and `False` for a lower-case one.

---
---


Write it straight into `hive.py`, inside `get_piece`, as the first line of the body. The file is `~/Projects/project-ii/hive.py`, about line 31:

```python
def get_piece(s: str, B : Board) -> Piece | None:
  '''implement according to specification'''
  side = ...        ← your line here, indented 2 spaces like the rest of the file
```

You can leave the docstring line there. Save the file and say "done", and I'll read it from the file.

**Current question:** what is the `side = ...` line that gives `True` for `'S'`/`'Q'` and `False` for `'s'`/`'q'`?

---
---


I can see the line:

```python
  side = s[0] == 'W'
```

Using `==` is the right idea. Now trace it with a real name. For `s = 'S2'`:

| `s`    | `s[0]` | `s[0] == 'W'` | Should be             |
| ------ | ------ | ------------- | --------------------- |
| `'S2'` | `'S'`  | S             | `True` (white spider) |

**Question:** what does `s[0] == 'W'` give for `'S2'`, and does it match what it should be? Which letters can `s[0]` actually be?

---
---


`==` doesn't give back a letter. It asks a yes/no question, "are these two the same?", and answers `True` or `False`:

| Expression   | Same? | Result  |
| ------------ | ----- | ------- |
| `'S' == 'S'` | yes   | `True`  |
| `'q' == 'S'` | no    | `False` |
| `'S' == 'W'` | no    | False   |

**Question:** what goes in the last row? From that, will your line ever give `True` for a white piece?

---
---


Right, it's `False`. Names only ever start with `Q`, `q`, `S` or `s`, never `W`. So `s[0] == 'W'` is `False` every time, and every piece would come out as Black.

White pieces are the ones whose letter is `'S'` **or** `'Q'`:

| `s[0]` | wanted `side` |
|---|---|
| `'S'` | `True` |
| `'Q'` | `True` |
| `'s'` | `False` |
| `'q'` | `False` |

**Question:** change the line in `hive.py` so it gives the column above. Then save it and say done.

---
---


No problem. Here's a different way in: build it from two small questions joined together.

**Method:** logical operators, lecture 01 (00:19:34–00:21:51). `a or b` is `True` if **either** side is `True`.

"White" means the letter is `'S'`, **or** the letter is `'Q'`. Each half is its own `==` check:

| `s[0]` | `s[0] == 'S'` | `s[0] == 'Q'` | joined with `or` |
| ------ | ------------- | ------------- | ---------------- |
| `'S'`  | `True`        | `False`       | `True`           |
| `'Q'`  | False         | True          | True             |
| `'s'`  | False         | False         | False            |

**Question:** fill in the two `?` rows. Then write the joined line in `hive.py` as `side = ... or ...`, and say done.

---
---


The table is all correct. `'s'` matches neither check, so `or` gives `False`, which is right for Black.

`hive.py` still has the old line:

```python
  side = s[0] == 'W'
```

**Question:** replace it with the joined version, `side = <first check> or <second check>`, using the two column headers from your table. Save it and say done.

---
---


That line is correct:

```python
  side = s[0] == 'S' or s[0] == 'Q'
```

The worksheet plan says step 2 is "keep only the pieces of **that side and that kind**". Side is done. Kind is the hard part, because a `Piece` has no `kind` attribute. The only thing that makes a spider a spider is its **class**, `Spider` or `Queen`.

**The recordings don't show this.** I searched the transcripts, and no lecture tests which class an object belongs to. The closest two options are:

| Option | Where it comes from |
|---|---|
| `type(p) == Spider` | `type(...)` is used in lectures 07, 08 and 45 to *show* a type, e.g. `type([])` → `list`. Comparing it with a class is not shown. |
| `isinstance(p, Spider)` | Not in the recordings I have. Standard Python: "is `p` a `Spider`?" |

Both give `True` for `ws1` and `False` for `wq1` on our board. I'd go with `type(p) == Spider`, because it builds on `type(...)`, which you've already seen.

**Question:** which one do you want to use? I'll mark it "not from the lecture" in the worksheet either way.

---
---


Here are both on B1, with the results each line gives:

**Option A: `type(...) == ...`**
```python
type(ws1)              # <class 'hive.Spider'>
type(ws1) == Spider    # True
type(wq1) == Spider    # False   (it's a Queen)
type(bq1) == Queen     # True
```
This reads as "is the class of this piece exactly `Spider`?"

**Option B: `isinstance(...)`**
```python
isinstance(ws1, Spider)   # True
isinstance(wq1, Spider)   # False
isinstance(bq1, Queen)    # True
isinstance(ws1, Piece)    # True   ← also true for the parent class
```
This reads as "is this piece a `Spider`, or a subclass of `Spider`?"

**The difference, on our board:** none, for Spider and Queen. It only shows with the parent class. `isinstance(ws1, Piece)` is `True`, but `type(ws1) == Piece` is `False`. `get_piece` only ever asks about `Spider` or `Queen`, so either option works.

| | A: `type(p) == Spider` | B: `isinstance(p, Spider)` |
|---|---|---|
| Closest to the lectures | ✅ (`type()` has been shown) | ✗ |
| Works for `get_piece` | ✅ | ✅ |
| Not from the lecture | comparing with a class | the whole function |

**Question:** A or B?

---
---


Done. Using `type` is recorded in the worksheet and marked "not from the lecture".

Next, the code has to know **which** class to look for, and that comes from the letter:

| `s[0]` | kind |
|---|---|
| `'S'`, `'s'` | `Spider` |
| `'Q'`, `'q'` | `Queen` |

You can store a class in a variable just like a number, e.g. `kind = Spider`. Then later `type(p) == kind` asks "is `p` that class?" (Not from the lecture: lecture 46 stores *functions* in variables the same way, but never classes.)

The method is `if`/`else` from lecture 03:

```python
  side = s[0] == 'S' or s[0] == 'Q'
  if ...:
    kind = Spider
  else:
    kind = Queen
```

**Question:** what condition goes after `if`? Write it in `hive.py` under your `side` line, save, and say done.

---
---


The structure is right. Now trace it with a **black** spider, `s = 's1'`:

| `s[0]` | `s[0] == 'S'` | goes to | `kind`   | should be  |
| ------ | ------------- | ------- | -------- | ---------- |
| `'S'`  | `True`        | `if`    | `Spider` | `Spider` ✅ |
| `'s'`  | False         |         |          | `Spider`   |

**Question:** what goes in the `'s'` row? If it's wrong, how would you change the condition? Hint: think back to how you fixed `side`.

---
---


`False` is right. Follow it through: a `False` condition skips the `if` block and runs the `else`:

| `s[0]` | `s[0] == 'S'` | goes to | `kind` | should be |
|---|---|---|---|---|
| `'S'` | `True` | `if` | `Spider` | `Spider` ✅ |
| `'s'` | `False` | `else` | `Queen` | `Spider` ✗ |

So a black spider would be looked for as a queen. The condition has to be `True` for `'S'` **or** `'s'`, the same `or` pattern you used for `side`.

**Question:** change the `if` line so the `'s'` row goes to `if`. Save it and say done.

---
---


That's correct. `'S'` and `'s'` both give `Spider` now, and `'Q'` and `'q'` give `Queen`.

```python
  side = s[0] == 'S' or s[0] == 'Q'
  if s[0] == 'S' or s[0] == 's':
    kind = Spider
  else:
    kind = Queen
```

**Step 5: keep only that side and kind.** Method: a list comprehension with an `if` on the end, lecture 45 (00:10:27–00:11:23):

```python
list_a = [x for x in collection_a if x >= 2]
```

A piece is kept only if **both** checks pass. Fill this in on the worksheet for `'S2'` on B1, where `side = True` and `kind = Spider`:

| `p` in `B1` | `p.side == side` | `type(p) == kind` | kept? |
| ----------- | ---------------- | ----------------- | ----- |
| `ws1`       | ?                | ?                 | ?     |
| `bq1`       | ?                | ?                 | ?     |
| `ws2`       | ?                | ?                 | ?     |
| `bs1`       | ?                | ?                 | ?     |
| `wq1`       | ?                | ?                 | ?     |

**Question:** fill in the table. Which pieces end up in the new list?

---
---


Let's make it simpler. I'm only asking two yes/no questions about each piece:

1. Is it **white**?
2. Is it a **spider**?

You keep it only if **both** answers are yes. Here's one row done for you:

```
  . s q      ← y = 1
 Q S .       ← y = 0
S . .        ← y = -1
```

| Piece | White? | Spider? | Keep?  |
| ----- | ------ | ------- | ------ |
| `ws1` | yes    | yes     | ✅ keep |
| `bq1` | no     | no      | no     |
| `ws2` | yes    | yes     | yes    |
| `bs1` | no     | yes     | no     |
| `wq1` | yes    | no      | no     |

**Question:** fill in the other four rows.

---
---


Nearly all right. Look at the `ws2` row again:

| Piece | White? | Spider? | Keep? |
|---|---|---|---|
| `ws1` | yes | yes | ✅ keep |
| `bq1` | no | no | no ✅ |
| `ws2` | yes | yes | **no** ← ? |
| `bs1` | no | yes | no ✅ |
| `wq1` | yes | no | no ✅ |

**Question:** `ws2` is white **and** a spider, the same as `ws1`. What should its "Keep?" be?

---
---


Right, so the new list is `[ws1, ws2]`, which is exactly the two white spiders.

Now turn each yes/no question into code:

| In words | In code |
|---|---|
| White? (the side we want) | `p.side == side` |
| Spider? (the kind we want) | `type(p) == kind` |
| both yes | `... and ...` (lecture 01) |

Put that condition at the end of the comprehension (lecture 45, 00:10:27):

```python
  same = [p for p in B if ...]
```

**Question:** write that line in `hive.py` under your `if`/`else`, with the `...` filled in. Save it and say done.

---
---


Good start. `p.side == side` and the `and` are right. The other two checks use the **name** as if it held coordinates, though. Trace it for `s = 'S2'`:

| Expression | Value                                    |
| ---------- | ---------------------------------------- |
| `s[1]`     | `'2'` (the spider's number, as a string) |
| `s[2]`     | None                                     |

Remember from step 2 that the name never tells you `x` or `y`. That's why we sort the pieces later. So this line needs only the two checks from the table:

| White? | `p.side == side` ✅ you have it |
|---|---|
| Spider? | `type(p) == kind` ✗ missing |

**Question:** what does `s[2]` give for `'S2'`, a string with only 2 characters? Then fix the line so the condition is just the two checks in the table. Save it and say done.

---
---


Close. It isn't "nothing", though. Python **stops with an error**. I ran it:

```
>>> 'S2'[2]
IndexError: string index out of range
```

`'S2'` only has index 0 (`'S'`) and index 1 (`'2'`). There's no index 2, so the old line would crash.

Your line is now:

```python
  same = [p for p in B if p.x == s[1]]
```

That still compares `x` with the name, and both checks from the table are missing. Here's the line with the first check already in. The blank is the "Spider?" check:

```python
  same = [p for p in B if p.side == side and ________]
```

| White? | `p.side == side` |
|---|---|
| Spider? | `type(p) == kind` |

**Question:** replace your line with this one and fill the blank from the table. Save it and say done.

---
---


Yes, that line is right:

```python
  same = [p for p in B if p.side == side and type(p) == kind]
```

For `'S2'` on B1 it gives `[ws1, ws2]`.

**Step 6: putting them in numbering order.** Here the recordings stop. Lecture 48 (00:11:26) only shows `sorted` on a list of plain numbers, like `[5, 7, 3, 8, 1]`. Sorting pieces by row and then by column would need `sorted(..., key=...)`, which no lecture teaches.

There are two ways forward:

| | A: count (recommended) | B: sort |
|---|---|---|
| Idea | A piece's number is 1 + how many pieces in `same` come **before** it (a lower row, or the same row and further left) | Sort `same` by `(y, x)`, then take position `n - 1` |
| Uses | a comprehension, `len`, `and`/`or`, all taught | `sorted(..., key=lambda ...)`, not taught |
| Bonus | `piece2repr` (the next function) needs exactly this count | |

**Question:** A or B?

---
---


OK, we'll sort. Everything in this step is **not from the lecture**, and the worksheet marks it that way.

**The idea.** `sorted` can't compare two pieces on its own. You give it a `key`, a small function that turns each piece into something it *can* compare. In our case that's the pair `(y, x)`:

```python
sorted(same, key=lambda p: (p.y, p.x))
```

- `lambda p: (p.y, p.x)` is a one-line function with no name. It reads as "given a piece `p`, give back `(p.y, p.x)`".
- Pairs are compared by their **first** item, which is `y`. Only if the `y`s are equal is the second item, `x`, compared. That's exactly the rule "lower row first, then left to right".

```
  . s q      ← y = 1
 Q S .       ← y = 0
S . .        ← y = -1
```

| Piece | `(p.y, p.x)` |
| ----- | ------------ |
| `ws1` | -1,-1        |
| `ws2` | 0,0          |

**Question:** what pair does each spider give? Which one comes first after sorting?

---
---


Both pairs are right. `-1 < 0`, so `ws1` comes first, then `ws2`:

```python
ordered = sorted(same, key=lambda p: (p.y, p.x))   # [ws1, ws2]
```

Add that line to `hive.py` under your `same` line.

**Step 7: pick the one with the right number.** The number comes from the name: `n = int(s[1:])`, which is `2` for `'S2'`.

| index | 0 | 1 |
|---|---|---|
| `ordered` | `ws1` (`S1`) | `ws2` (`S2`) |

**Question:** spider number `n` sits at which index of `ordered`? Write it in terms of `n`.

---
---


`lambda` is a quick way to write a small function **without giving it a name**. These two mean the same thing:

```python
def row_then_col(p):          # a normal named function
  return (p.y, p.x)

lambda p: (p.y, p.x)          # the same function, no name, one line
```

| Part | Meaning |
|---|---|
| `lambda` | "here comes a function" (like `def`) |
| `p` | its parameter |
| `:` | then |
| `(p.y, p.x)` | what it returns (no `return` word needed) |

`sorted` calls this function **once for each piece** and orders the pieces by what comes back. For example, `ws1` gives `(-1, -1)` and `ws2` gives `(0, 0)`.

Lecture 46 passes named functions into other functions, so `key=row_then_col` would work too if you prefer a `def`. The `lambda` just saves writing it out separately. Neither form appears with `sorted` in the recordings.

**Back to the question:**

| index | 0 | 1 |
|---|---|---|
| `ordered` | `ws1` (`S1`) | `ws2` (`S2`) |

Spider number `n` sits at which index of `ordered`? Write it in terms of `n`.

---
---


Right, it isn't. I searched every transcript and "lambda" doesn't appear once. The lecture 49 prep notes also list it as not worked in the recordings. The worksheet already marks it "not from the lecture".

If you'd rather stay closer to what was taught, use a named function instead. Lecture 46 passes named functions into other functions, so only the `key=` part would be new:

| | Code | Not from the lecture |
|---|---|---|
| A: lambda | `sorted(same, key=lambda p: (p.y, p.x))` | `lambda` and `key=` |
| B: named function | `def row_then_col(p):`<br>`  return (p.y, p.x)`<br>then `sorted(same, key=row_then_col)` | `key=` only |

Both give `[ws1, ws2]`. A is one line. B is closer to the lectures, and `piece2repr` could reuse `row_then_col` later.

**Question:** A or B?

---
---


OK, we'll use a named function, B. You know `def` well, so `key=` is the only new part. I've noted `lambda` in the worksheet as something to come back to.

Add two things to `hive.py`:

**1. A small helper function, above `get_piece`** (at the left margin, like `piece_at`):

```python
def row_then_col(p: Piece) -> tuple[int,int]:
  return (p.y, p.x)
```

**2. Inside `get_piece`, under your `same` line:**

```python
  ordered = sorted(same, key=row_then_col)
```

Note that `key=row_then_col` has **no brackets**. You're handing `sorted` the function itself, and `sorted` calls it once per piece. Lecture 46 passes functions in the same way.

Save it and say done.

---
---


You don't *have* to add one. The brief allows it, though: "You can use additional classes/functions/methods." There are three ways to get the numbering order:

| | Extra function? | New syntax |
|---|---|---|
| **B: named helper** `row_then_col` + `sorted(same, key=row_then_col)` | yes, 2 lines | `key=` |
| **A: lambda** `sorted(same, key=lambda p: (p.y, p.x))` | no | `lambda`, `key=` |
| **C: count, no sorting**: piece number = 1 + how many in `same` come before it | no | none, all taught (comprehension, `len`, `and`/`or`) |

If you want no helper and only familiar syntax, **C** is the only one that does both. It's also exactly what `piece2repr` (the next function) needs.

**Question:** B, A or C?

---
---


OK, A it is: the lambda, with no helper. The worksheet notes it as not from the lecture.

Add this line in `hive.py` under your `same` line:

```python
  ordered = sorted(same, key=lambda p: (p.y, p.x))
```

For `'S2'` on B1 it gives `[ws1, ws2]`.

| index | 0 | 1 |
|---|---|---|
| `ordered` | `ws1` (`S1`) | `ws2` (`S2`) |

**Question:** once the line is in, spider number `n` sits at which index of `ordered`? Write it in terms of `n`.

---
---


Check it with a number. For `'S2'`, `n = 2`:

| index | 0 | 1 |
|---|---|---|
| `ordered` | `ws1` (`S1`) | `ws2` (`S2`) |

`ordered[2]` would be index 2, and there's nothing there. `ws2` is at index **1**. Likewise `S1` (n = 1) is at index 0.

| `n` | index |
|---|---|
| 1 | 0 |
| 2 | 1 |

**Question:** what do you do to `n` to get the index?

---
---


Yes, the index is `n - 1`.

Before going on, look at the line you typed:

```python
  ordered = sorted(same, key=lambda p: (p.x, p.y))
```

It has `(p.x, p.y)`, and I gave `(p.y, p.x)`. On B1 both orders happen to give `[ws1, ws2]`. Try a board where they differ: two white spiders, `A` at (1, 0) and `C` at (0, 1).

```
 . C      ← y = 1
. . A     ← y = 0
```

| Spider     | `(p.x, p.y)` | `(p.y, p.x)` |
| ---------- | ------------ | ------------ |
| `A` (1, 0) | (1, 0)       | 0,1          |
| `C` (0, 1) | (0, 1)       | 1,0          |

**Question:** by the rule "lower row first", which spider should be `S1`? Which key gets that right?

---
---


Both pairs are right. Now compare them. The smaller pair comes first, and the first number decides it:

| Spider           | `(p.x, p.y)` | `(p.y, p.x)` |
| ---------------- | ------------ | ------------ |
| `A` (1, 0)       | (1, 0)       | (0, 1)       |
| `C` (0, 1)       | (0, 1)       | (1, 0)       |
| **sorted first** | C            | A            |

`A` is on the lower row (y = 0), so the rule says `A` is `S1`.

**Question:** which spider comes first in each column? Which key matches the rule?

---
---


Right. `(p.x, p.y)` puts `C` first, which is wrong. `(p.y, p.x)` puts `A` first, which matches the rule. Whatever goes **first** in the pair decides the order, so `y` has to go first.

**Question:** change the line in `hive.py` to `(p.y, p.x)`, save it, and say done.

---
---


That's correct now:

```python
  ordered = sorted(same, key=lambda p: (p.y, p.x))
```

**Step 8: the `None` case.** You predicted `get_piece('S3', B1)` returns `None`. Follow the code for `'S3'`:

| | value |
|---|---|
| `n` | `3` |
| `ordered` | `[ws1, ws2]` |
| `ordered[n - 1]` = `ordered[2]` | ? |

**Question:** what happens with `ordered[2]`? Think back to what `'S2'[2]` did.

---
---


Not nothing. It **crashes**, the same as `'S2'[2]` did:

```
>>> [ws1, ws2][2]
IndexError: list index out of range
```

Python never quietly gives back "nothing" for a missing index. It stops with an error, and the brief says the program must never crash. So before using the index, the code has to check that there are **enough** pieces in `ordered`:

| name | `n` | `len(ordered)` | piece exists? |
|---|---|---|---|
| `'S1'` | 1 | 2 | yes |
| `'S2'` | 2 | 2 | yes |
| `'S3'` | 3 | 2 | no → `None` |

**Question:** what comparison between `n` and `len(ordered)` is `True` exactly when the piece exists?

---
---


Yes, it gives a Boolean, `True` or `False`. Now which comparison? Here are the comparison operators from lecture 01 (00:17:54). Test each one on the three rows:

| name   | `n` | `len(ordered)` | exists? | `n < len` | `n <= len` | `n == len` |
| ------ | --- | -------------- | ------- | --------- | ---------- | ---------- |
| `'S1'` | 1   | 2              | yes     | True      | True       | False      |
| `'S2'` | 2   | 2              | yes     | False     | True       | True       |
| `'S3'` | 3   | 2              | no      | False     | False      | False      |

**Question:** fill in the `True`/`False` cells. Which column matches "exists?" on every row (yes = `True`, no = `False`)?

---
---


Every cell is right, and only `n <= len(ordered)` matches "exists?" on all three rows. `n < len` wrongly rejects `'S2'`, the last piece in the list.

**The last step: write the end of `get_piece`.** It needs to do three things:

1. Get the number from the name. You did this in step 1.
2. If `n <= len(ordered)`, return the piece at index `n - 1`.
3. Otherwise, return `None`.

`piece_at` already has this shape: a `return` inside an `if`, then `return None` at the end.

**Question:** write those lines under your `ordered` line in `hive.py`, save, and say done.

---
---


Your version works. I ran it on B1:

| call | returns |
|---|---|
| `'S1'` | `ws1` ✅ |
| `'S2'` | `ws2` ✅ |
| `'S3'` | `None` ✅ |
| `'s1'`, `'q1'`, `'Q1'` | `bs1`, `bq1`, `wq1` ✅ |

You made `n` the **index** itself (`- 1` at the start), so `len(ordered) <= n` is the right test for "too big". (`x if cond else y` on one line is not in the recordings. It's fine, and I'll mark it in the worksheet.)

One call gives the wrong answer, though:

```
get_piece('S0', B1)  →  ws2
```

There's no spider 0, so it should be `None`. Trace it:

| | value |
|---|---|
| `n = int('0') - 1` | `-1` |
| `len(ordered) <= n` → `2 <= -1` | `False` |
| so it returns `ordered[-1]` | ? |

**Question:** what does a negative index like `ordered[-1]` give in Python? Why does that turn `'S0'` into `ws2`?

---
---


The one-line form and the `if`/`else` block from lecture 03 do exactly the same thing:

```python
  return None if len(ordered) <= n else ordered[n]
```

```python
  if len(ordered) <= n:
    return None
  else:
    return ordered[n]
```

`piece_at` uses the same pattern without the `else`. The first `return` ends the function, so the last line only runs if the `if` was `False`:

```python
  if len(ordered) <= n:
    return None
  return ordered[n]
```

All three give the same results. Pick whichever you can read back most easily.

**Still open:** `get_piece('S0', B1)` returns `ws2` instead of `None`.

| | value |
|---|---|
| `n = int('0') - 1` | `-1` |
| `len(ordered) <= n` → `2 <= -1` | `False` |
| so it returns `ordered[-1]` | ? |

**Question:** what does `ordered[-1]` give? A negative index counts from the **end** of the list.

---
---


That's a good guess, but it doesn't crash. Lecture 07 (00:05:36–00:06:14) covers this: negative indexes count from the **end**.

```
 index        0     1
 negative    -2    -1
 ordered = [ ws1,  ws2 ]
```

So `ordered[-1]` is `ws2`, the last spider, and that's why `'S0'` quietly gives back the wrong piece. A wrong answer with no error is harder to notice than a crash.

The `None` check needs to catch numbers that are **too small** as well as too big. Valid indexes are `0` up to `len(ordered) - 1`:

| name | `n` (index) | valid? |
|---|---|---|
| `'S0'` | -1 | no, too small |
| `'S1'` | 0 | yes |
| `'S2'` | 1 | yes |
| `'S3'` | 2 | no, too big (you already catch this) |

**Question:** what extra condition catches the "too small" case? Add it to your `None` test with `or`. Save it and say done.

---
---


Yes, that's the right condition. `n < 0` is `True` only for the `'S0'` row:

| name | `n` | `n < 0` | `len(ordered) <= n` | joined with `or` | want `None`? |
|---|---|---|---|---|---|
| `'S0'` | -1 | `True` | `False` | `True` | yes ✅ |
| `'S1'` | 0 | `False` | `False` | `False` | no ✅ |
| `'S2'` | 1 | `False` | `False` | `False` | no ✅ |
| `'S3'` | 2 | `False` | `True` | `True` | yes ✅ |

**Question:** add it to your line in `hive.py` with `or`, save, and say done.

---
---


`get_piece` is finished. You also switched `int(s[1])` to `int(s[1:])` on your own, which is a good catch, because it means `'S10'` works too. I ran it on B1:

| call | returns |
|---|---|
| `S1`, `S2` | `ws1`, `ws2` ✅ |
| `s1`, `q1`, `Q1` | `bs1`, `bq1`, `wq1` ✅ |
| `S3`, `s2`, `Q2`, `S0` | `None` ✅ |
| `'S1'` on an empty board `[]` | `None` ✅ |

The finished function is now on the worksheet.

**Next, by our agreed habit: 5 tests straight away.** This works like `test_piece_at`: build B1, then `assert get_piece(...) == ...`. Make them **varied**:
- a normal case
- a Black piece
- a queen
- a "no such piece" case
- an edge case

| #   | call | expected | kind of case |
| --- | ---- | -------- | ------------ |
| 1   | ?    | ?        | ?            |
| 2   | ?    | ?        | ?            |
| 3   | ?    | ?        | ?            |
| 4   | ?    | ?        | ?            |
| 5   | ?    | ?        | ?            |

**Question:** fill in the test table on the worksheet. You can use any of the calls above or make up your own.

---
---


Here's row 1, a plain normal case:

| #   | call                  | expected | kind of case                                       |
| --- | --------------------- | -------- | -------------------------------------------------- |
| 1   | `get_piece('S2', B1)` | `ws2`    | normal: a white spider                             |
| 2   | get_piece('s1' , B1)  | bs1      | a **Black** piece                                  |
| 3   | ?                     | ?        | a **queen**                                        |
| 4   | ?                     | ?        | no such piece → `None`                             |
| 5   | ?                     | ?        | an edge case (a strange number, or an empty board) |

In `test_hive.py`, row 1 becomes:

```python
    assert get_piece('S2', B1) == ws2
```

**Question:** fill in rows 2 to 5 by following the hint in the last column. The results table in my last message has calls you can pick from.

---
---


Row 2 is right: `'s1'` gives `bs1`.

```
  . s q      ← y = 1
 Q S .       ← y = 0
S . .        ← y = -1
```

| #   | call                  | expected | kind of case                                       |
| --- | --------------------- | -------- | -------------------------------------------------- |
| 1   | `get_piece('S2', B1)` | `ws2`    | normal: a white spider ✅                           |
| 2   | `get_piece('s1', B1)` | `bs1`    | a Black piece ✅                                    |
| 3   | get_piece('Q1' , B1)  | bq1      | a **queen**                                        |
| 4   | get_piece([], B1)     | None     | no such piece → `None`                             |
| 5   | get_piece('S1', [])   | None     | an edge case (a strange number, or an empty board) |

**Question:** row 3. Which call asks for a queen, and which piece comes back?

---
---


Row 5 is right: an empty board has no spider 1, so the result is `None`.

Two rows need another look. Row 3 first:

```
  . s q      ← y = 1
 Q S .       ← y = 0
S . .        ← y = -1
```

| #   | call                  | expected | kind of case                      |
| --- | --------------------- | -------- | --------------------------------- |
| 1   | `get_piece('S2', B1)` | `ws2`    | normal ✅                          |
| 2   | `get_piece('s1', B1)` | `bs1`    | Black piece ✅                     |
| 3   | `get_piece('q1', B1)` | `bq1`    | a queen                           |
| 4   | `get_piece([], B1)`   | `None`   | no such piece (next one to check) |
| 5   | `get_piece('S1', [])` | `None`   | edge case ✅                       |

**Question:** `'Q1'` has a capital `Q`. Which side is that, so which queen comes back?

---
---


No. Upper case is **White**. That's your own `side` line:

```python
  side = s[0] == 'S' or s[0] == 'Q'
```

| `s[0]` | `side` | meaning |
|---|---|---|
| `'Q'` | `True` | White queen → `wq1` |
| `'q'` | `False` | Black queen → `bq1` |

On the board, `Q` is at (-1, 0) and `q` is at (1, 1).

So row 3 can be either:
- `get_piece('Q1', B1)` → `wq1`, or
- `get_piece('q1', B1)` → `bq1`

**Question:** which one do you want for row 3? Fix it on the worksheet. Row 2 already tests a Black piece, so `'Q1'` → `wq1` adds more variety.

---
---


Row 3 is right now: `'q1'` gives `bq1`. You can drop the ✗.

**Row 4.** The first argument has to be a **name string** such as `'S2'`, because the contract says `s: str`. `[]` is an empty list. Watch what your first line does with it:

```python
  side = s[0] == 'S' or s[0] == 'Q'     # s = []  →  [][0]  →  IndexError
```

So that call crashes instead of returning `None`. "No such piece" means a **proper name** for a piece that isn't on the board.

| # | call | expected | kind of case |
|---|---|---|---|
| 3 | `get_piece('q1', B1)` | `bq1` | a queen ✅ |
| 4 | `get_piece(?, B1)` | `None` | no such piece |

**Question:** what name could you use for row 4? There are only 2 white spiders on B1.

---
---


Yes. `'S3'` → `None`, because B1 only has 2 white spiders.

| # | call | expected | kind of case |
|---|---|---|---|
| 1 | `get_piece('S2', B1)` | `ws2` | normal |
| 2 | `get_piece('s1', B1)` | `bs1` | a Black piece |
| 3 | `get_piece('q1', B1)` | `bq1` | a queen |
| 4 | `get_piece('S3', B1)` | `None` | no such piece |
| 5 | `get_piece('S1', [])` | `None` | an empty board |

**Now write them into `test_hive.py`.** Add a new function under `test_piece_at`, with the same shape:

```python
def test_get_piece():
    # build B1 here (copy the 6 lines from test_piece_at)
    assert get_piece('S2', B1) == ws2
    # ... rows 2–5
```

Then run `python -m pytest` in `~/Projects/project-ii` and say done. I'll check the result myself.

---
---


I ran it: **1 failed, 1 passed**.

```
FAILED test_hive.py::test_get_piece - NameError: name 'B1' is not defined
```

Here's the important part of your test:

```python
    B = [ws1, bq1, ws2, bs1, wq1]
    assert get_piece('S2', B1) == ws2
```

Each test function only sees the variables made **inside it**. `B1` lives inside `test_piece_at`, so `test_get_piece` can't see it (lecture 26, functions and memory: local variables).

**Question:** what one-character change fixes it? Make it, run `python -m pytest` again, and say done.

---
---


`get_piece` is done and your tests pass. I ran it myself: **2 passed** (`test_piece_at` and `test_get_piece`).

Things you got to yourself today:
- changing `int(s[1])` to `int(s[1:])`
- making `n` the index directly
- choosing `n < 0` to catch `'S0'`

The worksheet now holds the finished function, the test table, and every slip along the way. It also lists two open points:
1. We'll come back to `lambda` and `key=` later, since neither is in the recordings.
2. A badly formed name is still a problem. `''` and `'Sx'` crash, and `'X1'` is read as a Black queen. The brief says the program must never crash, so we'll decide whether `get_piece` or `main` guards against this when we reach `main`.

`~/Projects/project-ii` still has **no commits**. Your history counts toward the mark, so this is a good point for a first commit. I'll leave that to you.

**Question:** do you want to go on to the next function, `piece2repr` (piece → `'s2'`, the reverse of today), or stop here? If you stop, I'll write up the progress note and session rating, then commit and push the notes.

---
---
