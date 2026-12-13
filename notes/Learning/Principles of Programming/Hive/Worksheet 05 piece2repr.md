---
topic: "Hive project — piece2repr"
lecture: "[[01 Simple data types]] (str() and + on strings); [[45 Functional programming and comprehensions]] (comprehension with if); reuses get_piece's steps"
source: "Project brief: piece2repr and coords2rel; Enumeration of pieces"
---
# Worksheet 05 — piece2repr

Back to [[project-2]] · previous: [[Worksheet 04 get_piece]]

## The contract

```python
def piece2repr(P: Piece, B: Board) -> str:
    '''
    return s of the form '@i' representing P on B;
    assumes P is present on B
    '''
```

The reverse of `get_piece`: a piece **object** in, its **name** out.

| | `get_piece` | `piece2repr` |
|---|---|---|
| in | `'S2'`, `B` | `ws2`, `B` |
| out | `ws2` | ? |

"Assumes P is present on B": we don't need a `None` case.

## Paper item — B1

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

## Predict

| Call | Returns |
|---|---|
| `piece2repr(ws2, B1)` | ? |
| `piece2repr(bq1, B1)` | ? |
| `piece2repr(ws1, B1)` | ? |

Answers: `'S2'`, `'q1'` (first wrote `Q1`: Black is lower case), `'S1'`. Strings, so with quotes.

## Building it

### Step 1 — the plan

`get_piece` steps, for comparison:
1. letter → `side` and `kind`
2. keep that side and kind (`same`)
3. sort (`ordered`)
4. number → index → piece

`piece2repr` steps (copy from `get_piece`, then change):

| `get_piece` step | in `piece2repr` |
|---|---|
| 1. letter → `side`, `kind` | **changes**: read them from `P` |
| 2. `same = [...]` | copy |
| 3. `ordered = sorted(...)` | copy |
| 4. number → piece | **reversed**: piece → position → number, and build the letter |

### Step 2 — side and kind from `P`

| expression | `P` is `ws2` | `P` is `bq1` |
|---|---|---|
| `P.side` | `True` | `False` |
| `type(P)` | `Spider` | `Queen` |

```python
  side = P.side
  kind = type(P)
```

### Step 3 — copy `same` and `ordered`

For `ws2` on B1: `ordered = [ws1, ws2]`. ✅ written.

### Step 4 — piece → position → number

| `P` | index in `ordered` | number |
|---|---|---|
| `ws1` | 0 | 1 |
| `ws2` | 1 | 2 |

Number = index + 1.

Method: loop over **positions** with `range(len(...))`, [[04 Loops]]; same idea as [[14 Codio - Even positions]]. Shape like `piece_at`: `return` inside the `if`.

## The finished function

```python
def piece2repr(P: Piece, B: Board) -> str:
  side = P.side
  kind = type(P)
  same = [p for p in B if p.side == side and type(p) == kind]
  ordered = sorted(same, key=lambda p: (p.y, p.x))
  if kind == Spider and side == True:
    letter = 'S'
  elif kind == Queen and side == False:
    letter = 'q'
  elif kind == Spider and side == False:
    letter = 's'
  else:
    letter = 'Q'
  for i in range(len(ordered)):
    if ordered[i] == P:
      return letter + str(i+1)
```

Joining: `"hello" + str(2)`, [[01 Simple data types]].

Slips: first `if` condition was `ordered[i] == int(s[1:]) - 1` (copied from `get_piece`; there is no `s` here); letter block placed inside the loop and `for` missing its `:`; needed the first branch given to start the letter block; asked "what is P again?".

Tutor run on B1: `ws1`→`'S1'`, `wq1`→`'Q1'`, `ws2`→`'S2'`, `bs1`→`'s1'`, `bq1`→`'q1'`; and `get_piece(piece2repr(p, B1), B1)` gives back `p` for all five.

## Tests

| # | call | expected | kind of case |
|---|---|---|---|
| 1 | `piece2repr(ws1, B1)` | `'S1'` | white spider |
| 2 | `piece2repr(bs1, B1)` | `'s1'` | black spider |
| 3 | `piece2repr(wq1, B1)` | `'Q1'` | white queen |
| 4 | `piece2repr(bq1, B1)` | `'q1'` | black queen |
| 5 | `piece2repr(ws2, B1)` | `'S2'` | spider number 2 |

Row 5 slip: first said "`s` at (0,1), name `ws2`" (mixed the black spider with white spider 2, and variable name with name string).

`test_piece2repr` in `test_hive.py`: first version had 4 asserts (missed `ws1`), fixed → 5. `python -m pytest`: **3 passed** (tutor-run).


The next function is `piece2repr`. Open **`Hive/Worksheet 05 piece2repr.md`** in Obsidian. I've linked it to this session.

**The contract, from the brief:**
```python
def piece2repr(P: Piece, B: Board) -> str:
    '''return s of the form '@i' representing P on B;
       assumes P is present on B'''
```

It's the reverse of `get_piece`: a piece object goes in, and its name comes out. The brief says "assumes P is present on B", so there's no `None` case this time.

|     | `get_piece`  | `piece2repr` |
| --- | ------------ | ------------ |
| in  | `'S2'`, `B1` | `ws2`, `B1`  |
| out | `ws2`        | S2           |

**Board B1:**
```
  . s q      ← y = 1
 Q S .       ← y = 0
S . .        ← y = -1
```

| Call                  | Returns |
| --------------------- | ------- |
| `piece2repr(ws2, B1)` | S2      |
| `piece2repr(bq1, B1)` | Q1      |
| `piece2repr(ws1, B1)` | S1      |

**Question:** what does each call return? It's a string this time, so include the quotes. Fill in the Predict table on the worksheet.

---
---


`ws2` → `'S2'` and `ws1` → `'S1'` are right. Since it returns a string, write them with quotes: `'S2'`.

Look at the middle row again:

| Call | Returns |
|---|---|
| `piece2repr(ws2, B1)` | `'S2'` ✅ |
| `piece2repr(bq1, B1)` | `'Q1'` ✗ |
| `piece2repr(ws1, B1)` | `'S1'` ✅ |

**Question:** `bq1` is the **Black** queen. What does that change about its letter?

---
---


Yes, it's `'q1'`. Lower case means Black.

**Step 1: the plan.** `get_piece` worked in four steps:

1. letter → `side` and `kind`
2. keep only that side and kind → `same`
3. sort → `ordered`
4. number → index → piece

`piece2repr` runs the other way. It starts with the **piece** `P`, so it can read `P.side` and `type(P)` straight from it.

**Question:** in plain words, what steps get from `P` to `'S2'`? Which of the four steps above can you reuse, and what's new? Write them in the "Step 1" section of the worksheet.

---
---


Yes, partly. Copying is fine for pass 1. In pass 3 we'd move the shared part into one place, as your Battleships checklist says.

Here's what carries over and what doesn't:

| `get_piece` step | in `piece2repr` |
|---|---|
| 1. letter → `side`, `kind` | **changes**: there's no letter yet, but `P` already has `.side` and a class |
| 2. `same = [...]` | **copy** almost unchanged |
| 3. `ordered = sorted(...)` | **copy** unchanged |
| 4. number → piece | **reversed**: piece → its position in `ordered` → number, plus building the letter |

Start with step 1. In `get_piece`, you worked out the side and kind from the letter:

```python
  side = s[0] == 'S' or s[0] == 'Q'
  if s[0] == 'S' or s[0] == 's':
    kind = Spider
  else:
    kind = Queen
```

**Question:** in `piece2repr` you're given the piece `P` itself. What two short expressions give its side and its kind directly, with no letter?

---
---


Let's use one real piece. When you write `ws2 = Spider(0, 0, True)`, the constructor stores:

```
ws2
 ├─ .x    = 0
 ├─ .y    = 0
 └─ .side = True
```

So `ws2.side` is `True`. Inside `piece2repr`, the piece is called `P`:

| expression | when `P` is `ws2` | when `P` is `bq1` |
| ---------- | ----------------- | ----------------- |
| `P.x`      | `0`               | `1`               |
| `P.side`   | True              | False             |

**Question:** fill in the two `?` cells. (Kind comes after this, one at a time.)

---
---


Both are right. So the side is just `side = P.side`, with no working out needed.

**Now the kind.** In `get_piece` you tested each piece `p` with `type(p) == kind`. On its own, `type(...)` gives the class:

| expression | when `P` is `ws2` | when `P` is `bq1` |
| ---------- | ----------------- | ----------------- |
| `P.side`   | `True`            | `False`           |
| `type(P)`  | Spider            | Queen             |

**Question:** fill in the two `?` cells. Your choices are `Spider` and `Queen`.

---
---


Both are right. So step 1 shrinks to two lines:

```python
  side = P.side
  kind = type(P)
```

**Step 2: the copy.** Write `piece2repr` in `hive.py` like this:
1. Put the two lines above at the top.
2. Copy your `same = ...` and `ordered = ...` lines from `get_piece` underneath. They work unchanged, because they only use `side`, `kind` and `B`.

For `ws2` on B1 that gives `ordered = [ws1, ws2]`. Leave the end empty for now.

Save it and say done.

---
---


Yes, that's exactly it.

```python
  side = P.side
  kind = type(P)
  same = [p for p in B if p.side == side and type(p) == kind]
  ordered = sorted(same, key=lambda p: (p.y, p.x))
```

**Step 3: piece → number.** This is the reverse of `get_piece`'s last step. There you went from the number to the index (`n - 1`) and then to the piece. Here you need to find **where `P` sits** in `ordered`:

| index | 0 | 1 |
|---|---|---|
| `ordered` | `ws1` | `ws2` |

| `P`   | index in `ordered` | number in the name |
| ----- | ------------------ | ------------------ |
| `ws1` | 0                  | ?                  |
| `ws2` | ?                  | ?                  |

**Question:** fill in the `?` cells. How do you get the number from the index?

---
---


`P` is the **first parameter** of `piece2repr`, the piece you're asking about:

```python
def piece2repr(P: Piece, B: Board) -> str:
```

When you call `piece2repr(ws2, B1)`, Python sets `P = ws2` and `B = B1`, matched by position. That's the same idea as the argument diagram from the constructors worksheet.

| call | `P` is | `B` is |
|---|---|---|
| `piece2repr(ws1, B1)` | `ws1` | `B1` |
| `piece2repr(ws2, B1)` | `ws2` | `B1` |

So the function's job is to find where **this particular piece** sits in `ordered`.

| index | 0 | 1 |
|---|---|---|
| `ordered` | `ws1` | `ws2` |

| `P`   | index in `ordered` | number in the name |
| ----- | ------------------ | ------------------ |
| `ws1` | 0                  | 1                  |
| `ws2` | 1                  | 2                  |

**Question:** fill in the `?` cells.

---
---


Both rows are right. **number = index + 1**, the reverse of `get_piece`'s `n - 1`.

**Now find the index in code.** Method: a loop over **positions** with `range(len(...))`, from lecture 04. It's the same "values or positions?" choice as Codio 14, Even positions. Here we want positions, because the position *is* the answer.

```python
  for i in range(len(ordered)):
    if ...:
      ...
```

Trace it for `P = ws2`:

| `i` | `ordered[i]` | is it `P`? |
|---|---|---|
| 0 | `ws1` | no |
| 1 | `ws2` | yes → found, number is `i + 1` = 2 |

**Question:** what goes in the `if` condition? It's the "is it `P`?" column written in Python.

---
---


That's the `get_piece` line coming back. There's no `s` in `piece2repr`. The name is what we're trying to **build**, so we don't have it yet:

```python
def piece2repr(P: Piece, B: Board) -> str:      # only P and B come in
```

The condition is the "is it `P`?" column, so compare the piece in the list with the piece you were given:

| `i` | `ordered[i]` | is it `P` (= `ws2`)? |
|---|---|---|
| 0 | `ws1` | `ws1 == ws2`? no |
| 1 | `ws2` | `ws2 == ws2`? yes |

**Question:** write the `if` condition using `ordered[i]` and `P`.

---
---


That's right:

```python
  for i in range(len(ordered)):
    if ordered[i] == P:
      ...
```

**What to return:** a string like `'S2'`, which is the letter + the number. The number is `i + 1`. The letter comes from `side` and `kind`:

| `kind` | `side` | letter |
|---|---|---|
| `Spider` | `True` | `'S'` |
| `Spider` | `False` | `'s'` |
| `Queen` | `True` | `'Q'` |
| `Queen` | `False` | `'q'` |

Work out the letter **before** the loop, using `if`/`elif`/`else` (lecture 03). Each branch sets `letter = ...`.

**Question:** write the letter block in `hive.py` under your `ordered` line, then the loop with your `if`. Save it and say done. We'll do the `return` line after that.

---
---


Then let's do it one branch at a time. Here's the first branch, taken from row 1 of the table:

```python
  if kind == Spider and side == True:
    letter = 'S'
  elif ...:
    letter = 's'
  elif ...:
    letter = 'Q'
  else:
    letter = 'q'
```

| `kind` | `side` | letter | branch |
|---|---|---|---|
| `Spider` | `True` | `'S'` | `if kind == Spider and side == True` ✅ given |
| `Spider` | `False` | `'s'` | `elif ?` |
| `Queen` | `True` | `'Q'` | `elif ?` |
| `Queen` | `False` | `'q'` | `else` (the only case left) |

**Question:** what goes after each of the two `elif`s? Follow the pattern of the first line.

---
---


The four branches are all correct. You put them in a different order, but every case lands on the right letter, and `else` catches `Queen`/`True`, the only one left.

Two things in the layout need fixing:

```python
  for i in range(len(ordered))        ← 1. missing ':' (Python will refuse to run the file)
    if kind == Spider and side == True:   ← 2. letter block is inside the loop
      ...
```

1. A `for` line always ends with `:`.
2. The letter is the same on every pass of the loop, because it only depends on `P`. So the block belongs **before** the `for`, at the same indent as `ordered`. The loop body should hold your `if ordered[i] == P:` instead.

The target shape is:

```python
  ordered = ...
  if kind == Spider and side == True:     ← letter block, 2 spaces
    ...
  for i in range(len(ordered)):           ← then the loop
    if ordered[i] == P:
      ...                                 ← return goes here (next step)
```

**Question:** rearrange `hive.py` into this shape. Save it and say done.

---
---


The shape is right now.

**The last line: the `return`.** You need `'S'` and `2` joined into `'S2'`. Lecture 01 shows how, and why you need the conversion:

```python
"hello" + 2         # TypeError: can only join a string to a string
"hello" + str(2)    # 'hello2'
```

| | value for `ws2` |
|---|---|
| `letter` | `'S'` |
| `i` | `1` |
| number | `i + 1` = `2` |
| result | `'S2'` |

**Question:** write the `return` line inside the `if`. Save it and say done.

---
---


`piece2repr` works. I ran it on all five pieces of B1:

| `P` | returns |
|---|---|
| `ws1` | `'S1'` ✅ |
| `wq1` | `'Q1'` ✅ |
| `ws2` | `'S2'` ✅ |
| `bs1` | `'s1'` ✅ |
| `bq1` | `'q1'` ✅ |

`get_piece` and `piece2repr` also undo each other. Turning each piece into its name and back gives the same piece, for all five.

**Now the 5 tests.** There's no `None` case here, since the brief says P is always on the board. So vary the pieces instead:

| #   | call               | expected | kind of case              |
| --- | ------------------ | -------- | ------------------------- |
| 1   | piece2repr(ws1,B1) | S1       | white spider              |
| 2   | piece2repr(bs1,B1) | s1       | black spider              |
| 3   | piece2repr(wq1,B1) | Q1       | white queen               |
| 4   | piece2repr(bq1,B1) | q1       | black queen               |
| 5   | ?                  | ?        | a spider that is number 2 |

**Question:** fill in the test table on the worksheet.

---
---


Rows 1 to 4 are right. In the test file, write the expected values as strings, with quotes: `== 'S1'`.

```
  . s q      ← y = 1
 Q S .       ← y = 0
S . .        ← y = -1
```

| # | call | expected | kind of case |
|---|---|---|---|
| 1 | `piece2repr(ws1, B1)` | `'S1'` | white spider ✅ |
| 2 | `piece2repr(bs1, B1)` | `'s1'` | black spider ✅ |
| 3 | `piece2repr(wq1, B1)` | `'Q1'` | white queen ✅ |
| 4 | `piece2repr(bq1, B1)` | `'q1'` | black queen ✅ |
| 5 | ? | ? | a spider that is number 2 |

**Question:** row 5. Which piece on B1 is spider number 2, and what's its name?

---
---


You've mixed two things up. Look at the board:

```
  . s q      ← y = 1      s at (0,1) = bs1, the only black spider → 's1'
 Q S .       ← y = 0      S at (0,0) = ws2, white spider number 2 → 'S2'
S . .        ← y = -1     S at (-1,-1) = ws1 → 'S1'
```

The `s` at (0, 1) is the only **black** spider, so it's `s1`. Spider number 2 is the white `S` at (0, 0).

Also keep the two columns apart:
- **call**: you pass the **variable**, e.g. `piece2repr(ws2, B1)`.
- **expected**: what comes back is the **name string**, e.g. `'S2'`.

| #   | call                  | expected |
| --- | --------------------- | -------- |
| 5   | `piece2repr(ws2, B1)` | `S2`     |

**Question:** fill in row 5.

---
---


Row 5 is right: `piece2repr(ws2, B1) == 'S2'`.

| # | call | expected |
|---|---|---|
| 1 | `piece2repr(ws1, B1)` | `'S1'` |
| 2 | `piece2repr(bs1, B1)` | `'s1'` |
| 3 | `piece2repr(wq1, B1)` | `'Q1'` |
| 4 | `piece2repr(bq1, B1)` | `'q1'` |
| 5 | `piece2repr(ws2, B1)` | `'S2'` |

**Now write them into `test_hive.py`** as `def test_piece2repr():`. It works the same way as `test_get_piece`:
1. Build B1 inside the function, and name the list `B1` this time.
2. Add 5 `assert` lines, with the expected names in quotes.

Run `python -m pytest` and say done.

---
---


I ran it: **3 passed**. But `test_piece2repr` has only **4** asserts:

```python
    assert piece2repr(wq1,B1) == 'Q1'
    assert piece2repr(bq1,B1) == 'q1'
    assert piece2repr(bs1,B1) == 's1'
    assert piece2repr(ws2,B1) == 'S2'
```

The brief asks for at least 5 per function, and that's 25% of the mark.

**Question:** which row of your table is missing? Add it, run `python -m pytest` again, and say done.

---
---


`test_piece2repr` now has 5 asserts, and `pytest` gives **3 passed** (I ran it).

**Done today:** `get_piece` and `piece2repr`, each with 5 tests. That's 3 of the brief's functions working and tested.

The next function is `rel2coords`. It takes a move like `'\S2'`, meaning "the cell north-west of S2", and turns it into `(x, y)`. It uses `get_piece` and your six directions from Worksheet 01.

**Question:** carry on with `rel2coords`, or stop here? If you stop, I'll write up the progress note and session rating, then commit and push the notes. I'd also suggest a first commit in `project-ii`, but that one's yours to make.

---
---


Yes. I went back through the brief and pulled out every hint. Most were already in our plan, but four were missing, so I've added them to a new table in `project-2.md` ("Every hint in the brief").

| Function | Brief's hint | Was in our plan? |
|---|---|---|
| `rel2coords` | use `get_piece` | ✅ |
| `coords2rel` | use `piece_at`, `piece2repr` | ✅ |
| `is_one_hive` | grow the reachable group one step at a time, stop when nothing new is added | ✅ |
| `Spider.generate_move` | all 1-step paths → 2-step (6×6) → 3-step, then pick one that works | ✅ |
| `exists_white_move`, `get_black_move` | use `generate_move` | ✅ |
| both `can_follow_steps` | use `can_step`, `is_one_hive` | ➕ added |
| both `generate_move` | use `can_step`, `is_one_hive` | ➕ added |
| `endgame` | use `is_surrounded`, `exists_white_move`, `get_black_move` | ➕ added |
| `main` | start with `filename = input("File name for initial configuration: ")` | ➕ added |
| tests | several correct answers → `assert result in [...]` | ✅ |

The brief also says hints "may be ignored without effect on your mark", so they're advice, not requirements. Following them still makes each function smaller.

The functions we've built so far (`piece_at`, `get_piece`, `piece2repr`) have **no hints** in the brief, so we haven't skipped any. The first hint we'll use is in `rel2coords`, the next function: use `get_piece`.

**Question:** carry on with `rel2coords`, or stop here?

I read the hints from the `.docx` text. Anything that only appears in images or tables wouldn't show up that way.

---
---


At today's pace, about **12 to 15 more sessions** like this one. Here's how I got there.

**Today's pace:** 2 functions with their tests (`get_piece` and `piece2repr`). Each one took 15 to 25 back-and-forth steps. There are **17 parts left**, and they differ a lot in difficulty:

| Difficulty | Parts | Sessions |
|---|---|---|
| Short, built from what you already have | `rel2coords`, `coords2rel`, `is_surrounded`, `exists_white_move`, `get_black_move`, `endgame`, `save_board`, `conf2str` | ~4 |
| Medium: one new idea each | `can_step` (the gap rule), `move_to` (copying the board), `Queen.can_follow_steps`, `Queen.generate_move`, `read_board` (8 kinds of bad file to reject, each with tests) | ~4–5 |
| Hard | `is_one_hive`, `Spider.can_follow_steps`, `Spider.generate_move` (3-step paths), `main` (every scenario, never crash) | ~4–5 |
| Pass 3: tidy-up with the Battleships checklist | | ~1 |

**Things that would speed it up:**
- The short ones go quickly because the pattern repeats. Today `piece2repr` was mostly a copy of `get_piece`.
- Once the medium functions are done, the hard ones mostly combine them.
- Writing tests straight after each function, as you're doing, means there's no big testing pass at the end.

**What could slow it down:** `is_one_hive`, the spider moves, and `main`. They each have several steps you'd need to trace by hand before writing code.

**Question:** when is the project due? Once I know, I can tell you whether this pace fits or whether we should spend more time on each session.

I based this on one session's pace, and I can't see how long today's session took in actual time.

---
---


Today is Sunday 13 Dec, and the deadline is **Sunday 3 Jan**, which gives you 20 days. The exam on the same day matters most. I'd aim to have the project **finished by Sunday 27 Dec**, so the last week is free for revision and for anything that slips.

I've put this schedule in `project-2.md`:

| When | Target |
|---|---|
| Mon 14 – Wed 16 (evenings) | `rel2coords`, `coords2rel`, `is_surrounded` (one each) |
| Thu 17 + Fri 18 (your days off) | `can_step`, `move_to`, `is_one_hive`, the two Queen methods |
| Sat 19 – Sun 20 | the two Spider methods (the hardest part) |
| Mon 21 – Wed 23 (evenings) | `read_board` + bad-file tests, `save_board`, `conf2str` |
| Thu 24 – Sun 27 | `exists_white_move`, `get_black_move`, `endgame`, `main`, tidy-up |
| Mon 28 – Sat 2 | exam revision, plus buffer |

**My honest take:** it fits, but only if most evenings actually happen. Christmas falls in the 24–27 slot, so `main` is the piece most at risk.

**On procrastinating:** you still finished two functions with tests today. On weekday evenings, keep the target small and concrete: "one function and its 5 tests, then stop". That makes it easier to start.

**Question:** do you want to do `rel2coords` now, which gets you a day ahead, or stop here? If you stop, I'll write up the session and push the notes.

I don't know whether you're free on Christmas Day or the weekends, or how much revision the exam needs. Adjust the table for both.

---
---


OK, the target is now **Sunday 20 Dec**. That leaves 21 Dec to 2 Jan, nearly two weeks, for revision. The updated schedule is in `project-2.md`:

| When | Target |
|---|---|
| Sun 13 (tonight, optional) | `rel2coords`, `coords2rel` |
| Mon 14 evening | `is_surrounded`, `can_step` |
| Tue 15 evening | `move_to`, `save_board`, `conf2str` |
| Wed 16 evening | `read_board` + bad-file tests |
| Thu 17 (day off) | `is_one_hive`, both Queen methods |
| Fri 18 (day off) | both Spider methods |
| Sat 19 | `exists_white_move`, `get_black_move`, `endgame`, start `main` |
| Sun 20 | finish `main`, test every scenario, final commit |

**What "cut depth" changes:**
- **Shorter routine:** on the short functions, I skip the hand-traced board unless something goes wrong.
- **Earlier skeletons:** you get a skeleton with blanks after one hint, not three.
- **Lighter tidy-up:** the final clean-up pass is minimal.

**What stays:** you still type every line, because of the AI policy and your commit history. You still write 5 tests per function, and `main` still must never crash.

**The risk:** the Spider methods and `main` are the hardest parts, and they come last. If Saturday ends behind, Monday 21 is the only overflow.

**Question:** do you want to start `rel2coords` tonight, or stop here so I write up the session and push the notes?

---
---


Probably **30 to 45 minutes**, including its 5 tests. It's about the size of `get_piece`, but with fewer new ideas.

**What it does:** `rel2coords('\S2', B1)` returns `(-1, 1)`, the cell next to S2 in the direction the symbol points.

| Part | New or reused? |
|---|---|
| Split `'\S2'` into a symbol and a name | slicing, like `s[0]` / `s[1:]` today |
| Find the piece | `get_piece`, already done |
| Symbol → direction → `(x, y)` change | your six directions from Worksheet 01 |
| `None` if the piece doesn't exist | the same idea as today |

**The one new idea:** the symbol can come **before** or **after** the name. For example, `\S2` and `S2\` mean different directions. That gives 6 cases, which is the `if`/`elif` part.

The brief also gives one ready-made test: `rel2coords('\\S2', B1) == (-1, 1)`.

**Question:** start it now, or stop for tonight?

This estimate comes from today's pace only. `get_piece` ran longer because of the `lambda` detour, and `rel2coords` shouldn't need one.

---
---
