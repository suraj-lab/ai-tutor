---
topic: "Hive project — piece_at"
lecture: "[[04 Loops]] (for over a list); [[44 Extra features of classes]] (00:08:05 None); [[45 Functional programming and comprehensions]] (00:10:27 filter with if)"
source: "Project brief: piece_at; Example for Board (B1)"
---
# Worksheet 03 — piece_at

Back to [[project-2]] · previous: [[Worksheet 02 constructors]]

## The contract

```python
def piece_at(x : int, y : int, B: Board) -> Piece | None:
  '''
  returns the piece at coordinates (x,y) of board B;
  returns None if the piece is not present
  '''
```

## The example board B1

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
| `piece_at(0, 1, B1)` | `bs1` (the black spider object) ✅, after reading the list instead of the picture (first answer `None` ❌) |
| `piece_at(1, 0, B1)` | `None` ✅ |

## Building it

1. The plan in words: go down the list and, for each piece, ask "do its x **and** y match?". Side doesn't matter.
2. The condition: first try `if in_x == 0 and if in_y == 1` had three slips: two `if`s, constructor names, and hard-coded numbers. Fixed: `if p.x == x and p.y == y:` ✅
3. Loop and returns from [[04 Loops]].

> [!warning] Slip caught by tracing
> `return None` indented **inside** the loop returns after checking only the first piece. It belongs **after** the loop: "checked everything, found nothing".

## Result ✅

Your code (lines 24–28). Tutor-run checks on B1:

| Call | Got |
|---|---|
| `piece_at(0, 1, B1) is bs1` | `True` |
| `piece_at(1, 0, B1)` | `None` |
| `piece_at(-1, 0, B1) is wq1` | `True` |
| `piece_at(5, 5, [])` (empty board) | `None` |

`p` vs `P`: Python is case-sensitive. Lower case is the convention for variables.

## Tests (≥ 5, required by the brief)

From [[31 Unit tests and test driven development]] (00:05:10): every test = **input**, **expected result**, then `assert` that actual == expected. Make them **varied**: different situations, not five copies of the same one.

pytest 9.2.0 installed (user-level) to run them: `python -m pytest` in the project folder.

| # | Situation | Call | Expected |
|---|---|---|---|
| 1 | Black spider | `piece_at(0, 1, B1)` | `bs1` |
| 2 | empty cell next to pieces | `piece_at(1, 0, B1)` | `None` |
| 3 | White queen | `piece_at(-1, 0, B1)` | `wq1` |
| 4 | far from every piece | `piece_at(3, 7, B1)` | `None` |
| 5 | empty board | `piece_at(0, 0, [])` | `None` |

You planned 3–5 after seeing rows 1–2 as examples. First pick for #4, `(1, -1)`, was inside the picture (same kind as #2), so you swapped it for `(3, 7)`.

### First run: 1 failed

```
>       assert piece_at(0,-1,B1) == bs1
E       assert None == <hive.Spider object at 0x...>
```

- `>` = the failing line. Left of `==` = **actual**, right = **expected**.
- pytest stops a test function at its **first** failing assert.
- The bug was in the **test** (typed `-1` for `1`), not in `piece_at`. A failure means "actual ≠ expected". Check both sides.

### After the fix: `1 passed` ✅ (tutor reran it)

Next: [[Worksheet 04 get_piece]].


✅ Both work. I ran them:

```
Queen(-1, 0, True)   →  -1 0 True
Spider(0, 1, False)  →  0 1 False
```

**All three constructors are done**, and the `AttributeError` from earlier is gone. Worksheet 02 records it.

## Next: `piece_at`

I've linked **Worksheet 03 piece_at**. This is the first real function, and nearly everything else uses it.

```python
def piece_at(x : int, y : int, B: Board) -> Piece | None:
  '''returns the piece at coordinates (x,y) of board B;
     returns None if the piece is not present'''
```

`B` is a list of piece objects. This is board B1 from the brief:

```python
B1 = [ws1, bq1, ws2, bs1, wq1]
#     S(-1,-1)  q(1,1)  S(0,0)  s(0,1)  Q(-1,0)
```

```
  . s q      ← y = 1
 Q S .       ← y = 0
S . .        ← y = -1
```

**Predict:** what does `piece_at(0, 1, B1)` return?

---
---


Not quite. Instead of the picture, check the **list**. Each piece was created with its coordinates:

```python
ws1 = Spider(-1, -1, True)
bq1 = Queen(  1,  1, False)
ws2 = Spider( 0,  0, True)
bs1 = Spider( 0,  1, False)
wq1 = Queen( -1,  0, True)
```

`piece_at(0, 1, B1)` asks: **"is there a piece whose x is 0 and whose y is 1?"**

**Which of those five pieces has x = 0 and y = 1?**

---
---


✅ Yes, `bs1`, the black spider. `piece_at` returns that **piece object** itself, not its letter.

On the picture it's the middle cell of the top row. Rows are y, and x runs from -1 to 1 left to right:

```
       x: -1 0 1
  . s q      ← y = 1     (0, 1) is the s
 Q S .       ← y = 0
S . .        ← y = -1
```

**Next prediction:** what does `piece_at(1, 0, B1)` return?

---
---


✅ Correct. No piece in the list has x = 1 and y = 0, so the answer is `None`, Python's "nothing here" value from lecture 44 (00:08:05).

```
       x: -1 0 1
  . s q      ← y = 1
 Q S .       ← y = 0     (1, 0) is the empty .
S . .        ← y = -1
```

So `piece_at` needs to do what you just did by eye. Before any code, **describe in plain words the steps you followed to find `bs1` in the list.**

---
---


That's how you'd read the **picture**. The function doesn't get a picture, though. It only gets the **list** `B`.

```python
B1 = [ws1, bq1, ws2, bs1, wq1]

ws1 = Spider(-1, -1, True)
bq1 = Queen(  1,  1, False)
ws2 = Spider( 0,  0, True)
bs1 = Spider( 0,  1, False)
wq1 = Queen( -1,  0, True)
```

When you found `bs1` a moment ago, you went down this list one piece at a time.

**For each piece, what did you check to decide "yes, this is the one" or "no, keep going"?**

---
---


You're nearly there. You checked whether **each piece's coordinates matched** `(0, 1)`. That's the key step.

The `True`/`False` at the end of each line is the piece's **side**, and `piece_at` doesn't care about that. A White or Black piece at `(0, 1)` both count.

So the check for each piece is two questions:

```
is this piece's x equal to 0?   AND   is this piece's y equal to 1?
```

Inside the function, the coordinates you're looking for are the parameters `x` and `y`. If one piece is called `p`, its coordinates are `p.x` and `p.y`.

**Write that check as one Python condition**, the kind that would go after an `if`.

---
---


Just here in the chat for now. It's one line, like:

```python
if ... :
```

Fill in the `...`. Once the condition is right, we'll put the whole function into `hive.py` together.

---
---


You've got two parts right: `==` to compare, and `and` to join the two checks. Three things to fix:

1. **Only one `if`.** It's `if A and B:`, not `if A and if B:`.
2. **`in_x` belongs to the constructor.** Those names only exist inside `__init__`. Here we're looking at a piece called `p`, so its coordinates are `p.x` and `p.y`.
3. **Don't write `0` and `1` into the code.** `piece_at` is called with all sorts of coordinates: `piece_at(0, 1, B1)`, `piece_at(1, 0, B1)`, and so on. Whatever was asked for arrives in the parameters `x` and `y`:

```python
def piece_at(x : int, y : int, B: Board) -> Piece | None:
```

So the shape is:

```python
if p.x == ___ and p.y == ___:
```

**What goes in the two blanks?**

---
---


✅ That's the check. It works for **any** coordinates, because `x` and `y` are whatever the caller asked for.

Now, where does `p` come from? We need to go through `B` one piece at a time and call each one `p`. That's a `for` loop over a list, from lecture 04 (Loops):

```python
def piece_at(x : int, y : int, B: Board) -> Piece | None:
  ____________________:              ← gives you each piece, one at a time, as p
    if p.x == x and p.y == y:
      ____________                   ← found it, so what do you hand back?
  ____________                       ← loop finished without finding one
```

**Fill in all three blanks.**

---
---


Very close. There's one bug, and it's about **indentation**. Let's trace it.

The way you've written it, `return None` is indented to the same level as the `if`, which puts it **inside** the loop:

```python
for p in B:
  if p.x == x and p.y == y:
    return p
  return None          ← inside the loop
```

Trace `piece_at(0, 1, B1)`. The first piece in the list is `ws1`, at `(-1, -1)`:

1. `p = ws1`. Is `-1 == 0 and -1 == 1`? No, so skip the `return p`.
2. The next line is `return None` …

**What happens at step 2? Does the loop ever get to look at `bs1`?**

---
---


Lower-case `p`. Two reasons:

- **Python is case-sensitive**, so `p` and `P` are two different names. Whichever you pick in `for p in B:` has to be used exactly the same way in `p.x`, `p.y` and `return p`.
- By convention, variables are lower case and class names start with a capital (`Piece`, `Queen`). A lower-case `p` reads as "one piece", not "the Piece class".

(The brief's `piece2repr(P: Piece, ...)` uses a capital `P` as a parameter name. That works, but it's the brief's style, not a rule.)

Back to the trace of `piece_at(0, 1, B1)`:

```python
for p in B:
  if p.x == x and p.y == y:
    return p
  return None          ← inside the loop
```

1. `p = ws1` at `(-1, -1)`. The `if` is false, so it skips `return p`.
2. The next line is `return None` …

**What happens at step 2? Does the loop ever reach `bs1`?**

---
---


✅ That's right. If `return None` sits inside the loop, the function gives up after checking only the first piece. Your corrected version:

```python
def piece_at(x : int, y : int, B: Board) -> Piece | None:
  for p in B:
    if p.x == x and p.y == y:
      return p
  return None
```

I ran it on B1:

| Call | Result |
|---|---|
| `piece_at(0, 1, B1)` | `bs1` ✅ |
| `piece_at(1, 0, B1)` | `None` ✅ |
| `piece_at(-1, 0, B1)` | `wq1` ✅ |
| `piece_at(5, 5, [])` (empty board) | `None` ✅ |

**`piece_at` is done.** It's your first working function, and Worksheet 03 records how you built it.

**So far:** the game rules, the six directions, all three constructors, and `piece_at`.

Next is `get_piece`, which turns a name like `'s2'` into the actual piece. It uses the spider-numbering rule from Part 4a.

Do you want to carry on with `get_piece` now, or stop here? If you stop, I'll record the session in `00 Progress.md` and commit the notes.

---
---


pytest 9.2.0 is now installed, so you can run tests with `python -m pytest` from the project folder.

Lecture 31 (00:05:10) says a test is just three things: **an input**, **the expected result**, and an `assert` that checks the actual result matches it. The brief wants **at least 5 tests per function**, and they should be **varied**: different situations, not five copies of the same one.

Plan before code. Here's B1 again:

```
       x: -1 0 1
  . s q      ← y = 1
 Q S .       ← y = 0
S . .        ← y = -1
```

```python
ws1 = Spider(-1,-1,True)   bq1 = Queen(1,1,False)   ws2 = Spider(0,0,True)
bs1 = Spider(0,1,False)    wq1 = Queen(-1,0,True)
```

I've added a table to Worksheet 03 for this.

**List 5 different situations to test `piece_at` with.** For each one, give the call and the result you expect. Example: *"a Black spider: `piece_at(0, 1, B1)` → `bs1`"*. Write them in the worksheet or here, whichever you prefer.

---
---


No problem, I'll make it concrete. A test is just one call to `piece_at` where you already know the right answer. We did two in our heads earlier:

| # | Situation | Call | Expected |
|---|---|---|---|
| 1 | a cell with a Black spider | `piece_at(0, 1, B1)` | `bs1` |
| 2 | an empty cell | `piece_at(1, 0, B1)` | `None` |

"Varied" means each test checks something **different** that could go wrong. Here are three more situations, with the call and answer left blank:

| # | Situation | Call | Expected |
|---|---|---|---|
| 3 | a cell with a **White queen** | ? | ? |
| 4 | a cell **far away** from all the pieces | ? | ? |
| 5 | a board with **no pieces at all** (`[]`) | ? | ? |

```
       x: -1 0 1
  . s q      ← y = 1
 Q S .       ← y = 0
S . .        ← y = -1
```

**Start with #3: what's the call, and what should it return?**

---
---


The White queen is the **capital `Q`**, which is `wq1` in the list. You can find its cell either way:

- **In the list:** `wq1 = Queen(-1, 0, True)`. The first two numbers are its x and y.
- **In the picture:** find the capital `Q`, then read off its row (y) and its column (x):

```
       x: -1 0 1
  . s q      ← y = 1
 Q S .       ← y = 0
S . .        ← y = -1
```

**So for test #3, what's the call to `piece_at`, and what should it return?**

---
---


✅ Right idea, with one small fix: the board is called **`B1`**, not `W1`. So:

| # | Situation | Call | Expected |
|---|---|---|---|
| 3 | a cell with a White queen | `piece_at(-1, 0, B1)` | `wq1` ✅ |
| 4 | a cell **far away** from all the pieces | ? | ? |

For #4, pick any coordinates well outside the picture, for example something like 10 cells away.

```
       x: -1 0 1
  . s q      ← y = 1
 Q S .       ← y = 0
S . .        ← y = -1
```

**What's your call for #4, and what should it return?**

---
---


✅ Correct, `None`, because `(1, -1)` is empty. It's actually **inside** the picture, though: it's the bottom-right `.`:

```
       x: -1 0 1
  . s q      ← y = 1
 Q S .       ← y = 0
S . .        ← y = -1   ← (1, -1) is this last dot
```

That makes it the same kind of test as #2, an empty cell next to pieces. The point of #4 is a cell **way off the board**, like `(10, 10)` or `(-50, 3)`. Any coordinates work, as long as nothing is anywhere near them.

**Pick some far-away coordinates. What's the call, and what should it return?**

---
---


✅ Correct. Nothing is anywhere near `(3, 7)`.

| # | Situation | Call | Expected |
|---|---|---|---|
| 1 | Black spider | `piece_at(0, 1, B1)` | `bs1` |
| 2 | empty cell next to pieces | `piece_at(1, 0, B1)` | `None` |
| 3 | White queen | `piece_at(-1, 0, B1)` | `wq1` |
| 4 | far away from every piece | `piece_at(3, 7, B1)` | `None` |
| 5 | board with **no pieces at all** | ? | ? |

For #5, the board isn't `B1` any more. It's an empty list, `[]`.

**What's the call for #5, and what should it return?**

---
---


✅ Good choice. Those are the **same coordinates as the White queen** in #3, but on an empty board, so the answer becomes `None`. That shows the function really looks at the board it's given.

All 5 are planned:

| # | Situation | Call | Expected |
|---|---|---|---|
| 1 | Black spider | `piece_at(0, 1, B1)` | `bs1` |
| 2 | empty cell next to pieces | `piece_at(1, 0, B1)` | `None` |
| 3 | White queen | `piece_at(-1, 0, B1)` | `wq1` |
| 4 | far away from every piece | `piece_at(3, 7, B1)` | `None` |
| 5 | empty board | `piece_at(-1, 0, [])` | `None` |

## Now write them in `test_hive.py`

Lecture 32's pattern is a function whose name starts with `test_`, containing `assert` lines:

```python
def test_mod_2():
  assert mod_2(1) == 1
```

For us, the test function first has to **build B1**. Copy the brief's six lines in:

```python
def test_piece_at():
  ws1 = Spider(-1,-1,True)
  wq1 = Queen(-1,0, True)
  ws2 = Spider(0,0, True)
  bs1 = Spider(0,1,False)
  bq1 = Queen(1,1, False)
  B1 = [ws1, bq1, ws2, bs1, wq1]
  # your 5 assert lines here
```

**Your turn:** put that under the existing `from hive import *` line in `test_hive.py`, then turn each table row into one `assert` line. Row 1 is `assert piece_at(0, 1, B1) == bs1`.

Save, run `python -m pytest` in the project folder's terminal, and tell me what it prints.

---
---


I've read your file and the pytest output. This is a useful failure to learn from, so let's read it the way lecture 32 does ("make the failure visible", 00:03:30).

The important lines:

```
>       assert piece_at(0,-1,B1) == bs1
E       assert None == <hive.Spider object at 0x...>
```

How to read them:
- The `>` marks the line that failed.
- `None == <hive.Spider ...>` puts the **actual** result on the left. `piece_at` returned `None`, but the test expected a Spider (`bs1`).

Pytest stops a test function at its **first** failing `assert`, so the other four lines haven't run yet.

Compare that line with your plan:

| | Call |
|---|---|
| Table row 1 | `piece_at(0, 1, B1)` |
| Your test | `piece_at(0, -1, B1)` |

```
       x: -1 0 1
  . s q      ← y = 1
 Q S .       ← y = 0
S . .        ← y = -1
```

**Is the bug in `piece_at`, or in the test? What's actually at `(0, -1)`?**

---
---


✅ Confirmed. I reran it: **`1 passed`**.

The lesson from that failure: a red test only means **actual ≠ expected**. The mistake can be on either side. This time it was the test's expected value, not your function. When something fails, check both sides before changing code.

`piece_at` now has its code and 5 passing tests. I've recorded the working habit on the project note: **write the function, then its 5 tests straight away**. That way the 25% for tests builds up as we go.

Next is `get_piece`, which turns a name like `'s2'` into the actual piece. Do you want to carry on, or stop here? If you stop, I'll record the session in `00 Progress.md` and commit the notes.

---
---


That's a good place to stop. Your notes are saved and pushed (commit `44eb091`).

**What you did today:**
- Worked through the game's rules: 10 checks, two of which needed a second look.
- Worked out the six hex directions as `(x, y)` changes.
- Wrote all three constructors, including the `super()` call.
- Wrote `piece_at` and its first 5 tests in `test_hive.py`. `python -m pytest` gives **1 passed**.

**Next time:** we start with `get_piece`, which turns a name like `'s2'` into the actual piece. It uses the spider-numbering rule: bottom row first, then left to right. This is the first item under "Next session" in `00 Progress.md`, with a rating row for today.

**Two things to know:**
- I only committed this session's notes: the Hive worksheets, `project-2.md` and `00 Progress.md`. There are 14 other modified files in `ai-tutor` from earlier work, and I left them unstaged.
- Your code in `project-ii` has **no git history**. The brief says earlier versions of your files get reviewed. When you sync to Codio, please commit there or set up git in that folder so your progress is recorded.

---
---
