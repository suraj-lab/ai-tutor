---
topic: "Battleships project: lesson map"
source: "Project 1, Guide pages 1–5"
---
# Battleships: lessons

Work on one function at a time. You write the code; the tutor asks questions and gives hints when you need them. These worksheets contain no implementations or answer keys. Fill in `?` cells before running your checks.

## Sources and boundaries

- Project folder: `/home/suraj/Documents/Project 1/`
- Rules and shapes: `.guides/secure/Guide page 1`
- Interaction and exact output: `Guide page 2`
- Function contracts (required inputs and return values): `Guide page 3`
- Published examples: `Guide page 4`; full-game scenarios: `Guide page 5`
- Your implementation: `battleships.py`; optional comparison: `prototype_battleships.py`

> [!note] Not from the lecture
> The project guide supplies the game rules. The questions and lesson order here are tutor-created. Python revision links point to your existing course notes; they are not additional language requirements.

> [!warning] Corrections to the earlier overview
> The older overview has now been corrected while retaining its appended session history. These bullets record the corrections; the guide remains authoritative.
> - There are nine specified helper functions, plus `main()`.
> - Battlecruisers have a staggered five-square shape, not a T shape. See lesson 02.
> - Diagonal contact between different ships is allowed; overlap and horizontal/vertical contact are forbidden.
> - A repeated shot counts as water, even if the ship has not sunk.
> - `what_hit` and `what_sunk` return a **ship tuple** or Python's **`None`**, not a type string or `"None"`.
> - `what_sunk` predicts what the proposed shot will sink using the fleet before that shot.
> - A tuple can contain a mutable set. The specification does not require a fresh tuple or a deep copy for every update.

## Lesson sequence

All lessons are prepared, but understanding and implementation are not yet checked. We can change the pace after your first attempt.

| Lesson | Function | Worksheet |
|---|---|---|
| 01 | Read one ship's type | [[Worksheet Battleships 01 ship_type]] |
| 02 | Build a ship from input | [[Worksheet Battleships 02 ship_from_input]] |
| 03 | Check a placement | [[Worksheet Battleships 03 ok_to_place_ship_at]] |
| 04 | Decide whether a ship has sunk | [[Worksheet Battleships 04 is_sunk]] |
| 05 | Decide whether a shot is water | [[Worksheet Battleships 05 is_water]] |
| 06 | Identify the ship a shot hits | [[Worksheet Battleships 06 what_hit]] |
| 07 | Predict whether a shot sinks a ship | [[Worksheet Battleships 07 what_sunk]] |
| 08 | Check whether the game can continue | [[Worksheet Battleships 08 are_unsunk_left]] |
| 09 | Record a shot | [[Worksheet Battleships 09 update_fleet]] |
| 10 | Connect the functions into the game | [[Worksheet Battleships 10 main]] |

```mermaid
flowchart TD
    A[Ship tuple: type, squares, hits] --> B[Read type]
    A --> C[Build and place ships]
    A --> D[Recognise a sunk ship]
    D --> E[Recognise water and a new hit]
    E --> F[Predict a sinking shot]
    D --> G[Find any surviving ship]
    A --> H[Record a shot]
    B --> I[Complete game]
    C --> I
    E --> I
    F --> I
    G --> I
    H --> I
```

## Working agreement

1. Start from the progress record and your current difficulty. Do not repeatedly probe an idea you have already demonstrated.
2. Predict from one concrete example. Explain in plain words, one reasoning step and one question per chat turn.
3. If you are stuck, change format to a trace, boxes or a drawing. After repeated confusion, offer a pause and save the stopping point.
4. Write your own function when ready. The tutor can clarify the file, indentation and caller context without taking over the implementation.
5. Before a check, identify its supplied input and expected result. Afterward show the actual result and explain differences, not just PASS/FAIL.
6. Inspect the prototype against the guide, not as an answer key. Record working code separately from demonstrated understanding.
7. Draw on the complete course so far, choosing relevant familiar methods rather than forcing a new topic into each function. Keep future project implementations and answer keys out of these worksheets.

Keep the required signatures and data types. Keep the provided `if __name__ == "__main__": main()` guard at the bottom; do not put interactive prompts outside functions. Syntactically invalid input handling is outside the assignment's requirements.

## Current starting point

Your saved `ship_type` passed three local checks, but the call-and-return explanation is still to be checked. Resume the caller/parameter/return diagram in [[Worksheet Battleships 01 ship_type]], building on your earlier functions and memory work. Do not re-ask the ship-type identification questions as though you had not answered them.

**Status 15/11:** `ship_from_input` written and passing all five published checks (5/5); `ok_to_place_ship_at` written and passing 10/10 local assertions (6 published plus 4 edge cases). Next is [[Worksheet Battleships 04 is_sunk]] — 15%, and the first function where the ship's type changes a rule: a destroyer needs all its squares hit, a battlecruiser only its long side.

**Status 16/11:** `is_sunk` written and passing 15/15 (both types, all four battlecruiser rotations, diagonal three-hit pattern). Next is [[Worksheet Battleships 05 is_water]].

**Status 16/11 (later):** `is_water` written and passing 14/14 — it calls `is_sunk` rather than repeating the sinking rules. Next is [[Worksheet Battleships 06 what_hit]].

**Status 16/11 (end of session):** `what_hit` written and passing 12/12 — it reuses `is_water`'s condition and returns the ship object, `None` when the shot is water. Next is [[Worksheet Battleships 07 what_sunk]].

The older [[27 Codio - Battleships]] overview has now been corrected while preserving its appended session history. No function is marked as independently understood, and the new lecture worksheets are prepared rather than taught.


Linked `Battleships lessons.md` in the vault (the lesson map). Open that in Obsidian.

Next step is lesson 02, `ship_from_input`: three strings in, one ship tuple out. That's where collections (sets, tuples), conditions and rotation all combine.

One question before we start: in your own words, what does `ship_from_input` need to produce — the anchor alone, or all the squares the ship covers?

---
Skipped: Guide pages 4–5 (function examples and full scenarios) — not needed for the overview. Risk: the exact rotation numbering for each type is worth confirming against the guide's figures when you actually write the offsets.

---
---


Fair — noted. From here on, for each function I only ask questions and give hints when you're stuck: no offsets, no call order, no pseudo-code, no "here's the shape of it". Where the guide fixes something (names, arguments, return types, exact message text) I'll state it, because that's the assignment, not the solution. Everything else is yours to derive.

So, the question still stands and it's the only thing I need before lesson 02:

In your own words — when `ship_from_input("D", "90", "4 3")` runs, does it need to return just the anchor square, or every square the ship covers?

---
---


Let's not guess — use the spec's own data type; it settles it.

A ship is `(type, squares, hits)`. You already know `type` is `"a destroyer"` and `hits` starts empty. The open question is what `squares` holds.

Take the guide's sinking rule for a destroyer: *"destroyer is sunk when all of its squares are hit"*.

If `squares` were only the anchor `{(4, 3)}`, how many times would Player 2 have to hit that destroyer to sink it?

---
---


Let's put real numbers on it instead of "a lot".

Suppose, wrongly, `squares = {(4, 3)}` — only the anchor. Player 2 fires at `(4, 3)`. Now:

```
squares = {(4, 3)}
hits    = {(4, 3)}
```

The sinking rule says: sunk when every square in `squares` is also in `hits`.

Looking at those two sets — is every square of `squares` in `hits` right now, yes or no?

---
---


Yes — so with only the anchor in `squares`, one hit sinks it.

Now check that against the guide's own example run:

```
Player 2, enter the square in the ocean you fire at: 5 3
You hit a destroyer!
Player 2, enter the square in the ocean you fire at: 4 3
You hit a destroyer!
You sunk a destroyer!
```

Two separate hits before the sink. So for that destroyer, `squares` can't be the anchor alone.

Which squares were in that destroyer's `squares`, and so how many squares does `ship_from_input` have to produce?

---
---


Right — 2 squares, so `squares` holds every square the ship covers (anchor included), not just the anchor. That's the whole answer to my original question: `ship_from_input` must return the full set of covered squares.

Now the first real piece of work. Guide page 1, the destroyer figure: the anchor `o` has one `⯀` next to it at rotation 0.

For `ship_from_input("D", "0", "4 3")`: which two squares go into `squares`? Give me them as `(row, column)` pairs.

---
---


That's the anchor. I need the other one too, so two pairs, e.g. `(4, 3)` and `(?, ?)`.

The guide states: *"Anchor of destroyer is at its left square."*

So the second square sits to the **right** of the anchor. Same row, or same column?

---
---


Good. So write out the two pairs for anchor `(4, 3)`:

`squares = { (?, ?), (?, ?) }`

---
---


`(4, 3)` means row 4, column 3. The tuple is `(row, column)`, and the input string `"4 3"` is also in row-then-column order, so the string and the tuple line up.

(The guide numbers rows top→bottom, columns left→right, so row 4 is the fifth row down, column 3 the fourth column across.)

So the anchor is row 4, column 3. The second square is the same row, one column to the right.

What is it, as `(row, column)`?

---
---


`squares = {(4, 3), (4, 4)}` — a set, so order doesn't matter.

You now have the first element and the second. Third element is `hits`.

Player 1 has just placed the ship; nobody has fired yet. What should `hits` be?

---
---


The idea is right (nothing hit yet), but the *type* has to be a set of squares, same as `squares`. The spec says both are "sets of squares".

So it's an **empty set**, not `0`.

Here's the Python trap: `{}` is not an empty set. What is `{}` instead, and what do you write to get an empty set?

---
---


An empty set exists — it's just spelled differently from every other empty container.

```
{}        # empty dict, NOT a set
set()     # empty set
```

Verify it yourself rather than take my word — paste this into the terminal (or a scratch file):

```python
print(type({}), type(set()), len(set()))
```

Once that prints, tell me: what exactly will you write for the `hits` element of a freshly placed ship?

---
---


Exactly: `{}` is a dict, `set()` is the set.

Now put it together — one question:

Write the full return value of `ship_from_input("D", "0", "4 3")`, all three elements.

---
---


Sorry — let me restate where we are.

**Current state:** we're building the return value of `ship_from_input("D", "0", "4 3")`. The ship tuple has three elements:

| Element | Value | Status |
|---|---|---|
| 1. `type` | ? | **not yet decided** |
| 2. `squares` | `{(4, 3), (4, 4)}` | settled by you |
| 3. `hits` | ? | you found `set()` is the empty set |

So the only undecided thing right now is element 1.

The spec says `type` is a string with an article, e.g. `"a destroyer"` — and the guide's hit message is `You hit a destroyer!`.

What string does `"D"` turn into?

---
---


Careful — `ship[0]` is what `ship_type` **reads** from a finished ship. Here you're **building** the tuple; nothing exists yet, so there's nothing to read. You have to choose the text that goes in position 0.

So the question is: for `"D"`, does position 0 hold `"D"`, or `"a destroyer"`?

Ask yourself which one the rest of the program will need — the spec says `type` is "a string storing the type of the ship, e.g., `"a destroyer"`".

---
---


Guide page 4, the very first `ship_from_input` test:

```python
ship_from_input("D", "90", "9 0") == ("a destroyer", {(9, 0), (10, 0)}, set())
```

Three things to notice before you answer:

1. Position 0 of the returned tuple is written out in full.
2. `hits` is `set()` — matches your empty-set conclusion.
3. `(10, 0)` is outside the 10×10 ocean, and that's fine: the spec says squares aren't restricted to 0..9.

So: for input `"D"`, does position 0 hold `"D"` or `"a destroyer"`?

---
---


Correct. So the first example is complete:

```python
("a destroyer", {(4, 3), (4, 4)}, set())
```

Now rotation. Track only the **second** square's position relative to the anchor, one quarter-turn at a time:

| rotation | where the second square is |
|---|---|
| `"0"` | right of anchor — `(4, 4)` for anchor `(4, 3)` |
| `"90"` | below anchor — the test shows `(9, 0)` → `(10, 0)` |
| `"180"` | ? |
| `"270"` | ? |

Each step turns the same way (the guide says rotations are clockwise).

What are the last two, for anchor `(4, 3)`?

---
---


180 is not below — that's where 90 put it. Let's use the quarter-turn picture.

From the guide's own rotation example:

> *"A destroyer with anchor at row i and column j, rotated 270° is shown below"* — occupying `(i-1, j)` and `(i, j)`.

So `"270"` puts the second square **above** the anchor. And the test on Guide page 4 showed `"90"` puts it **below**.

Below and above are two quarter-turns apart — they're opposites. `"180"` must also be opposite `"0"`.

`"0"` is to the right of the anchor. What's opposite right?

---
---


Yes — `"180"` is left: `(4, 2)`.

You now have all four destroyer offsets from the anchor:

| rotation | second square |
|---|---|
| `"0"` | `(r, c+1)` |
| `"90"` | `(r+1, c)` |
| `"180"` | `(r, c-1)` |
| `"270"` | `(r-1, c)` |

Next: the battlecruiser, 5 squares. Guide page 1's figure has it at rotation 0, with the anchor `o` at the middle of the long side and `⯀` marks on either side. The guide page 4 tests confirm the shape, and you can check yourself against this one:

```python
ship_from_input("B", "0", "2 2") == ("a battlecruiser", {(2,2), (1,2), (1,1), (3,2), (3,3)}, set())
```

For anchor `(2, 2)` and rotation `"0"` — take that set of five squares and tell me, in words, what each one is relative to the anchor: which are on the long side, and where the two extra ones sit.

---
---


That's it exactly. Anchor `(2, 2)`, rotation 0:

- long side (3 squares, vertical): `(1,2)`, `(2,2)`, `(3,2)`
- extra 1 above-left: `(1,1)`
- extra 2 below-right: `(3,3)`

So as offsets from the anchor: long side `(-1,0), (0,0), (+1,0)`, extras `(-1,-1)` and `(+1,+1)`.

Now rotate those five squares 90° clockwise around the anchor. Do it for anchor `(3, 3)` and write out the five `(row, column)` squares — then check your answer against `test_ship_from_input_3` on Guide page 4. The interesting part is what happens to the long side.

---
---


Right, and that matches the published test. So battlecruiser:

- `"0"` — long side vertical, extras above-left and below-right
- `"90"` — long side horizontal, extras above-right and below-left

Last rotation question, and it's a short one. Rotate the extras one more quarter turn: above-left goes to above-right, below-right goes to below-left. Do that **again** (so `"180"`) and compare what you get with the `"0"` set.

As a set of squares, is the battlecruiser at `"180"` different from `"0"`, or the same?

---
---


There's no local harness — your `test.py` is just the scratch line you ran a minute ago. Your real checks are the `Check It!` buttons in Codio (Guide page 4), or you can call the function from the terminal:

```
python -c "from battleships import ship_from_input; print(ship_from_input('D','90','9 0'))"
```

Now you write it. `ship_from_input(type_inp, rotation_inp, anchor_inp)` — keep the name and the three parameters exactly as they are, and remember the file must keep 2-space indentation (your `ship_type` already does).

Before you type: in one or two sentences, what are the steps inside it, in order?

---
---


Here's everything we settled, as facts (not as code):

## The three elements of the ship tuple

| Element | Decided |
|---|---|
| `type` | the full string with the article: `"a destroyer"` / `"a battlecruiser"` |
| `squares` | a **set** of *every* square the ship covers, anchor included |
| `hits` | `set()` — empty set, because nothing has been fired at yet |

Evidence for `type`: `ship_from_input("D", "90", "9 0") == ("a destroyer", ...)` on Guide page 4.

## The anchor input

`"9 0"` arrives as **one string**. `.split()` gives two strings, `int()` on each gives row then column. The tuple order `(row, column)` matches the input order.

## Destroyer — 2 squares, anchor on the left

| rotation | second square |
|---|---|
| `"0"` | `(r, c+1)` right |
| `"90"` | `(r+1, c)` below |
| `"180"` | `(r, c-1)` left |
| `"270"` | `(r-1, c)` above |

## Battlecruiser — 5 squares, anchor mid-long-side

As offsets from the anchor `(r, c)`:

| rotation | long side (3) | extras (2) |
|---|---|---|
| `"0"` | `(-1,0), (0,0), (+1,0)` vertical | above-left `(-1,-1)`, below-right `(+1,+1)` |
| `"90"` | `(0,-1), (0,0), (0,+1)` horizontal | above-right `(-1,+1)`, below-left `(+1,-1)` |
| `"180"` | **same set as `"0"`** | |
| `"270"` | **same set as `"90"`** | |

## Two facts worth keeping

- `ship_from_input` does **no** validity checking. The published test returns `(10, 0)`, outside the ocean. Rejecting bad placements is `ok_to_place_ship_at`'s job.
- Both rotations and squares stay as strings/ints exactly as described — no rounding, no clamping.

## How you'll know it's right

Five tests on Guide page 4, `test_ship_from_input_1` … `_5`. Worth 10%.

---

Now the question I asked, for a function you haven't written: what are the steps inside it, in order? Rough is fine — a list like "get the row and column; ...; ..."

---
---


Good plan overall — three of those steps are exactly right:

- branch on the type to decide the shape ✔
- convert the strings to ints as you go ✔
- look up the squares we already worked out ✔

Two corrections:

**1. "Split the input to get the ship" — only one of the three inputs needs splitting.**
- `type_inp` is already one value: `"D"`.
- `rotation_inp` is already one value: `"90"` — just `int()` it.
- `anchor_inp` is the only one holding two numbers in one string, so it's the only one you `.split()`.

**2. The loop is the part I doubt.** A `while` loop is for something that repeats until a condition changes. Ask yourself: inside this function, is there anything that repeats? You compute 2 squares for a destroyer and 5 for a battlecruiser, but the number is fixed either way, not unknown.

So: name the thing that would repeat. If you can't name one, drop the loop — and then tell me how you build up a set one square at a time.

---
---


Not needed — and worse, it would hang your program.

Two things there:

1. `=` is assignment; comparison is `==`. `while type_inp = D` is a syntax error as written.
2. `type_inp` never changes anywhere inside the function, so a `while type_inp == "D"` would be **true forever** and the loop would never end. A condition that can't change belongs in an `if`:

```python
if type_inp == "D":
    ...
elif type_inp == "B":
    ...
```

`while` earns its place when something changes each trip round (a counter, a shrinking list, a player's next input). Nothing changes here, so no loop.

Which means you'll write the squares out statement by statement — for the destroyer 2 squares, for the battlecruiser 5. You start from `set()` and add one at a time.

What's the method that adds one element to a set? (You used sets in the collections lecture — if you don't remember the name, say so and I'll give it to you rather than have you guess.)

---
---


`add` is the set one — `append` belongs to lists.

```python
s = set()
s.add((2, 2))     # works
s.append((2, 2))  # AttributeError: 'set' object has no attribute 'append'
```

Sets have no order and no duplicates, which is why they don't take `append`: "add this if it's not already in there" is the only thing that means.

So the shape of your body is: convert the anchor and rotation, branch on the type, then a handful of `add` calls computed from the anchor's row and column.

Go and write it in `battleships.py` — keep the `def ship_from_input(type_inp, rotation_inp, anchor_inp):` line exactly as it is, 2-space indentation. When it's there, run one of the page 4 checks and tell me what it printed.

---
---


I won't write the expressions — that's the part you're being marked on. But I'll give you the skeleton with the blanks marked, in your file's 2-space style. Fill the `?`s.

```python
def ship_from_input(type_inp, rotation_inp, anchor_inp):
  parts = ?                      # anchor_inp split into two strings
  row = ?                        # first part as an int
  column = ?                     # second part as an int
  rotation = ?                   # rotation_inp as an int
  squares = set()                # empty set, ready to fill

  if type_inp == "D":
    if rotation == 0:
      squares.add((?, ?))        # anchor + right
      squares.add((?, ?))        # the other one
    elif rotation == 90:
      ...
    elif rotation == 180:
      ...
    else:                        # 270
      ...

  elif type_inp == "B":
    if rotation == 0:
      ...                        # 5 adds
    elif rotation == 90:
      ...                        # 5 adds
    elif rotation == 180:
      ...                        # same set as 0 — could reuse
    else:                        # some other rotation
      ...                        # same as 90

  return (?, squares, ?)         # type string, the set you built, hits
```

Notes on the blanks:

- `parts`: `.split()` on a string gives you a **list** of strings.
- `row`/`column`: the list items are still strings — they need converting.
- `rotation`: the guide's rotation strings are `"0"`, `"90"`, `"180"`, `"270"`, so compare against ints once you've converted.
- The return: two of its three elements you already decided.

Two design choices I'm deliberately leaving to you: whether the type string is set inside each branch or written once at the `return`, and whether you branch 4 ways or compute the offsets with arithmetic from `rotation`.

Start with the first blank: what does `anchor_inp.split()` put in `parts` when the input is `"4 3"`?

---
---


Nearly — missing the call brackets. `anchor_inp.split` (no brackets) is the *method itself*, not the result. You need `anchor_inp.split()` to actually run it.

```
>>> print("4 3".split)
<built-in method split of str object at ...>
>>> print("4 3".split())
['4', '3']
```

So `parts = anchor_inp.split()`.

And the question that matters: what exactly is in `parts` after that call — value and type of each item?

---
---


Right in spirit — but the *type* matters here, because the next two blanks depend on it.

`parts` holds two items that are **still text**. Ask Python:

```python
>>> "4 3".split()
['4', '3']
>>> type("4 3".split()[0])
<class 'str'>
```

That `'4'` in quotes is the giveaway. So `parts[0]` is not the number 4 yet.

Which means `row = parts[0]` would leave a **string** in `row`, and `(row, column)` would be `('4', '3')` instead of `(4, 3)` — which would fail the test, since `(4, 3) != ('4', '3')`.

So: write the line that turns `parts[0]` into the number 4.

---
---


`type()` answers a question, it doesn't change anything. It tells you what something *is*:

```python
>>> type('4')
<class 'str'>      # just reports: it's a string
>>> int('4')
4                  # actually produces the number
```

You want the change, so it's `int`. One function per part of the anchor.

So what do these two lines become?

```python
row = ?
column = ?
```

---
---


That'd fail — `int()` converts *one* string, not a list:

```
>>> int("4 3".split())
TypeError: int() argument must be a string, a bytes-like object or a real number, not 'list'
```

You have to pick out one item first. `parts[0]` is `'4'`, so `int(parts[0])` is `4`.

```
>>> parts = "4 3".split()
>>> int(parts[0])
4
>>> int(parts[1])
3
```

So the two lines:

```python
row = ?
column = ?
```

---
---


Exactly those two lines. And `rotation = int(rotation_inp)`.

That's the setup done. Now the first real branch — destroyer, rotation 0: two `.add()` lines using `row` and `column`.

Rubber duck it on paper first: anchor at `(4, 3)`, so `row = 4` and `column = 3`. The second square is `(4, 4)` — the same row, one more column.

Write the two lines, using `row` and `column` rather than hard-coded 4 and 3.

---
---


That's the pair: `row` stays, `column` becomes `column + 1`. So the two squares are `(row, column + 1)` and `(row, column)`.

Now put each one inside the call that puts it in the set:

```python
squares.add((?, ?))
squares.add((?, ?))
```

Note the double brackets — `add` takes one argument (the whole square tuple), so the tuple needs its own brackets inside the call.

---
---


Yes — three lines ago. Current state of your function:

```python
def ship_from_input(type_inp, rotation_inp, anchor_inp):
  parts = anchor_inp.split()
  row = int(parts[0])
  column = int(parts[1])
  rotation = int(rotation_inp)
  squares = set()

  if type_inp == "D":
    if rotation == 0:
      squares.add((?, ?))
      squares.add((?, ?))
```

`rotation` holds `0` for the input `"0"`. That's why the branch reads `if rotation == 0:` — no quotes, because it's a number now, not the string `"0"`.

Fill the two `?` pairs.

---
---


The file on disk hasn't changed — `ship_from_input` still contains only its docstring stub, and calling it returns `None`:

```python
def ship_from_input(type_inp, rotation_inp, anchor_inp):
  '''to be implemented according to specification'''
```

So your edits aren't saved to `/home/suraj/Documents/Project 1/battleships.py`.

Where are you typing? If it's the Codio editor in the browser, that's a different machine from this one, so I can't see it — paste the function here and I'll check it. If it's VS Code locally, hit save and tell me.

---
---


Two things on disk right now:

- `battleships.py` — still the original 916 B stub, last saved **Nov 9 22:53**. Your code isn't in it.
- `prototype_battleships.py` — modified **today 17:47** and 6 bytes smaller than it was when this session started. That file was untouched before.

So something got saved into the wrong file, or the editor you're typing in isn't writing to this machine at all (the Codio IDE in the browser is a separate box).

Look at the editor tab you were typing in — which filename does it say?

---
---


Yes, I can see it — the skeleton is saved with the setup lines and the `"0"` destroyer branch done.

One practical note: `python3 -c "import battleships"` currently fails:

```
    return (?, squares, ?)
            ^
SyntaxError: invalid syntax
```

`?` isn't Python. The `...` lines are legal (that's `Ellipsis`, a real value) so they won't complain, but they do nothing. So nothing can be tested until the `?` on the return line is gone.

Next blank, destroyer at rotation 90. From the published test: input `"D", "90", "9 0"` gives `{(9, 0), (10, 0)}` — anchor `(9, 0)` plus `(10, 0)`.

In terms of `row` and `column`, what are the two squares for the 90 branch?

---
---


True — I used `?` as a blank because your worksheets use `?` cells. That's fine on paper; the mistake was leaving it in a file that has to run. Replace each `?` as you fill it, and the file runs again.

So the only blocker right now is that return line. Leave it for a moment — it needs a value from the branches anyway.

Back to the 90 branch. Test says:

```python
ship_from_input("D", "90", "9 0") == ("a destroyer", {(9, 0), (10, 0)}, set())
```

Anchor is `(9, 0)`. In `row`/`column` terms (`row = 9`, `column = 0`), what are the two squares?

---
---


Two blockers left on disk:

1. Line 32: `return (?, squares, ?)` — the `?`s are still there.
2. Your `elif rotation == 90:` / `180` / `else` bodies are now **empty**. Python won't accept an empty block; each needs at least one line.

Both get fixed by filling the branches. So, the 90 branch, one line of thinking:

```
anchor (9, 0), rotation 90, destroyer  ->  the two squares are (9, 0) and (10, 0)
row = 9, column = 0  ->  so in terms of row and column: (?, ?) and (?, ?)
```

What are they?

---
---


Now the error moved to the empty `elif` bodies — so the `?`s are gone, but the bodies and the return line are still blank.

One question, and it fills two blanks at once:

For `row = 9`, `column = 0`, rotation 90, the destroyer's squares are `(9, 0)` and `(10, 0)`. Written with `row` and `column`, those become `(row, column)` and… what?

---
---


Right — so the 90 branch is:

```python
squares.add((row, column))
squares.add((row+1, column))
```

Add the anchor square first or second, doesn't matter: sets have no order.

Now the remaining two destroyer branches, in the same style — `180` sends the second square left, `270` sends it up. Write both pairs.

---
---


Correct: `180` → `(row, column-1)`, `270` → `(row-1, column)`, each with `(row, column)` as the anchor square. That finishes the destroyer.

Now the battlecruiser at rotation 0. You derived it earlier for anchor `(2, 2)`:

```
long side vertical:  (1,2)  (2,2)  (3,2)
extra above-left:    (1,1)
extra below-right:   (3,3)
```

With `row = 2`, `column = 2`, write those five as `(?, ?)` in terms of `row` and `column`.

---
---


Yes — two ways, and the choice is yours.

**Option A: a set literal, one line per branch.** Instead of `add`ing five times, build the whole set in one expression:

```python
squares = {(row, column), (row, column+1)}    # one line, all squares at once
```

So each branch becomes a single line, and you can drop `squares = set()` at the top. Clear, but every branch repeats the shape.

**Option B: store the offsets as data, then loop.** The squares are all "anchor + offset", so:

```python
offsets = [(-1, 0), (0, 0), (1, 0), (-1, -1), (1, 1)]   # some shape as data
for dr, dc in offsets:
  squares.add((row+dr, column+dc))
```

Two lines per branch instead of five, and the shape is written as plain numbers you can read against the guide's figure. It also pays off later: `is_sunk` needs the battlecruiser's *long side* only, which is the same idea as a stored offset list.

There's a one-line version of B as well (`squares |= {(row+dr, column+dc) for dr, dc in offsets}`), but it's harder to debug, so I'd only reach for it after the looped version works.

Which do you want — A's one line per branch, or B's offsets-as-data?

---
---


Good. Then the whole function becomes: convert, then one set literal per branch, then return.

You still owe me the five pairs for battlecruiser rotation 0. With `row = 2`, `column = 2` that's:

```
(1,2)  (2,2)  (3,2)   long side
(1,1)                 above-left
(3,3)                 below-right
```

Rewrite all five in terms of `row` and `column`.

---
---


All five right. Rotation 0 for the battlecruiser, as one line:

```python
squares = {(row-1, column), (row, column), (row+1, column),
           (row-1, column-1), (row+1, column+1)}
```

Now rotation 90. From the published test with anchor `(3, 3)`:

```
long side horizontal:  (3,2) (3,3) (3,4)
extra above-right:     (2,4)
extra below-left:      (4,2)
```

With `row = 3`, `column = 3`, give me those five in `row`/`column` terms.

---
---


I'll stay out of your file — that rule is the whole point of the setup, and the line is already in the chat above, so copying it costs you one keystroke:

```python
squares = {(row-1, column), (row, column), (row+1, column),
           (row-1, column-1), (row+1, column+1)}
```

Paste it into the `if rotation == 0:` branch of the `"B"` section, replacing the blank.

Then the 90 branch, which is still the open question. Anchor `(3, 3)` gave:

```
long side horizontal:  (3,2) (3,3) (3,4)
above-right:           (2,4)
below-left:            (4,2)
```

In `row`/`column` terms, what are those five?

---
---


Three problems, one of them a syntax error:

1. **`else rotation == 270:` is invalid.** `else` takes no condition — it's the leftover case. Just `else:`. If you want the 270 to be explicit, write `elif rotation == 270:`. Also compare with `==`, not `=`.
2. **`return (, squares, )`** — an empty slot before a comma isn't a value. Still needs the type string and the hits set.
3. **B's 90/180/else branches are empty** — that's the next `IndentationError` once 1 is fixed.

What's right: indentation is consistently 2 spaces per level, the destroyer branches nest correctly under `if type_inp == "D"`, and the set literal for B/0 fits on one line.

The B/90 branch is the one still blank, so:

```
anchor (3,3) → (3,2) (3,3) (3,4)   long side, horizontal
               (2,4)               above-right
               (4,2)               below-left
```

Give me those five as `(row?, column?)`.

---
---


Correct. I ran just that line against the published test values:

```
row, column = 2, 2
→ {(1,1), (1,2), (2,2), (3,2), (3,3)}   == the test's expected set ✓
```

Formatting is fine too. It's one long line (~120 chars) — valid Python. If you want it readable, wrap inside the braces:

```python
      squares = {(row-1, column), (row, column), (row+1, column),
                 (row-1, column-1), (row+1, column+1)}
```

That only works inside brackets; you can't split the line anywhere else.

Still open: B at rotation 90, anchor `(3,3)` → `(3,2) (3,3) (3,4)` long side, `(2,4)` above-right, `(4,2)` below-left. Five `(row?, column?)` pairs.

---
---


Let's do the substitution explicitly, using `row = 3` and `column = 3`:

| square | offset from `(3,3)` | in `row`/`column` |
|---|---|---|
| `(3, 2)` | column one less | `(row, column-1)` |
| `(3, 3)` | the anchor | `(row, column)` |
| `(3, 4)` | column one more | `(row, column+1)` |
| `(2, 4)` | row one less, column one more | `(row-1, column+1)` |
| `(4, 2)` | row one **more**, column one **less** | `?` |

Only the last row is blank. Fill it.

---
---


Correct. Full 90 branch:

```python
squares = {(row, column-1), (row, column), (row, column+1),
           (row-1, column+1), (row+1, column-1)}
```

And you found earlier that `"180"` produces the identical set to `"0"`, and `"270"` identical to `"90"` — so those two branches can just repeat the same two lines.

That leaves the return line: `return (?, squares, ?)`. You decided the three elements long ago — type string, the set, `set()` for hits.

The remaining choice is *where* the type string comes from. You have `type_inp` holding `"D"` or `"B"`, and the return needs `"a destroyer"` or `"a battlecruiser"`. Two ways: set a variable inside each branch, or work it out at the return line from `type_inp`.

Which do you want, and what would the return line look like?

---
---


Both build the same set; they differ in **how they get there**:

```python
s = set()          # start empty
s.add((2, 3))      # change that same set object
s.add((2, 4))      # {'(2,3)', '(2,4)'}   — same object, mutated twice

t = {(2, 3), (2, 4)}   # build the finished set in one expression
```

`add` **changes** a set you already have. `= {...}` **throws away** the current value of `squares` and points the name at a brand-new set. That's why, in the B branches, the `squares = set()` line at the top is wasted — you replace it immediately. Harmless, just redundant.

We chose `= {...}` because a battlecruiser is five squares: one expression shows the whole shape, readable against the guide's figure, where five `add` calls hide it across five lines.

Two consequences worth knowing:

- If every branch assigns `squares = {...}`, you can delete `squares = set()` — but only if *every* path assigns, otherwise `squares` won't exist at the return and you'd get a `NameError`.
- It matters later in `update_fleet`: `ship[2].add(...)` mutates the existing `hits` set (shared if anything else holds that ship), while `hits = hits | {square}` makes a new one. Same distinction, and it's the call-by-reference idea from worksheet 26.

Back to the open question: the return line needs `"a destroyer"` or `"a battlecruiser"`, but `type_inp` holds `"D"` / `"B"`. How do you want to get from one to the other — a variable set inside each branch, or worked out at the return?

---
---


Yes, for the **battlecruiser** only. The published tests confirm it:

- `("B","0","2 2")` and `("B","180","2 2")` → identical sets
- `("B","90","3 3")` and `("B","270","3 3")` → identical sets

So repeating the same line in both branches is correct. The **destroyer** is not like that — all four of its rotations differ, which is why you wrote four different bodies.

On to the return. Here's the thing to notice: a variable you assign *inside* an `if` branch is still visible at the `return` line, because the whole function body shares one scope. So if the `"D"` branch sets something, the return can read it.

In the `"D"` branch, what would you have to store so the return line knows it's `"a destroyer"`?

---
---


`type_inp` on its own won't do it — `type_inp` is `"D"`, and the return needs `"a destroyer"`. So if you store `type_inp`, you'd still need a second step to turn `"D"` into the long name at the return. Storing the finished string saves that step.

So the variable holds `"a destroyer"` or `"a battlecruiser"`. The question is where you assign it:

```python
if type_inp == "D":
  name = ?          # the destroyer string
  ...
elif type_inp == "B":
  name = ?          # the battlecruiser string
  ...

return (name, squares, set())
```

The alternative is one assignment before the `if`, working out the name from `type_inp` in one go.

Which do you pick — and if you pick "one assignment before the `if`", what happens if `type_inp` is neither `"D"` nor `"B"`?

---
---


Roughly — two different failures depending on which way you go:

- **Assign inside the branches only:** if `type_inp` is neither `"D"` nor `"B"`, `name` never gets created, so `return (name, ...)` raises `NameError: name 'name' is not defined`. The program crashes.
- **Assign once before the `if`** (with an `if`/`else`): nothing crashes, but an unknown type silently gets treated as whichever branch the `else` covers.

Neither is a mark risk: the guide states inputs are well-formed, so `type_inp` is always `"D"` or `"B"`. Pick whichever reads better to you.

Finish the branches and the return, save, then run all five published checks at once:

```
cd "/home/suraj/Documents/Project 1" && python3 -c "
from battleships import ship_from_input as f
cases = [
 (('D','90','9 0'),  ('a destroyer',     {(9,0),(10,0)}, set())),
 (('B','0','2 2'),   ('a battlecruiser', {(2,2),(1,2),(1,1),(3,2),(3,3)}, set())),
 (('B','90','3 3'),  ('a battlecruiser', {(3,3),(3,2),(3,4),(4,2),(2,4)}, set())),
 (('B','180','2 2'), ('a battlecruiser', {(2,2),(1,2),(1,1),(3,2),(3,3)}, set())),
 (('B','270','3 3'), ('a battlecruiser', {(3,3),(3,2),(3,4),(4,2),(2,4)}, set())),
]
for args, exp in cases:
  got = f(*args)
  print('PASS' if got == exp else 'FAIL', args, '' if got == exp else got)
"
```

Tell me what it prints.

---
---


Here's exactly where the file stands, line by line:

| What | Status |
|---|---|
| setup: `split`, `row`, `column`, `rotation`, `squares = set()` | ✅ done |
| destroyer `0` | ✅ done |
| destroyer `90` | ✅ done |
| destroyer `180` | ✅ done |
| destroyer `270` | ✅ done — but line 21 says `else rotation == 270:`, which must be `else:` or `elif rotation == 270:` |
| battlecruiser `0` | ✅ done (the long set literal) |
| battlecruiser `90` | ❌ empty |
| battlecruiser `180` | ❌ empty |
| battlecruiser `270` (the `else`) | ❌ empty |
| return line | ❌ `return (, squares, )` |

So the destroyer is finished; your rotation work is only the three blank **battlecruiser** branches.

Start with B at 90. You worked out all five offsets a few messages ago:

```
(3,2) → (row, column-1)
(3,3) → (row, column)
(3,4) → (row, column+1)
(2,4) → (row-1, column+1)      (above-right)
(4,2) → (row+1, column-1)      (below-left)   ← you gave me this one
```

Write that as one `squares = { ... }` line in the B/90 branch.

---
---


Good — `elif rotation == 270:` is fixed, and all eight branches now assign `squares`. The only blocker left is the return line.

So: on the `"D"` path you need `"a destroyer"` stored in a variable, and on the `"B"` path `"a battlecruiser"`, then the return reads that variable.

Write those three lines — the name assignment in each branch, and the return. Show me them.

---
---


**Why a variable at all.** The `return` sits *outside* both branches and runs once. The branch is the only place that knows which type it built, so the answer has to travel from the branch to the `return` — a variable is the carrier. Nothing else is shared between an `if` body and the lines after it.

You don't *strictly* need one: you could work out the name at the return from `type_inp` directly. Then no branch variable exists. It's two lines either way, so it's taste.

**Inside or outside.** Both compile; they fail differently.

| Where | Code shape | If `type_inp` is neither `"D"` nor `"B"` |
|---|---|---|
| inside each branch | `name = ...` twice | `NameError` at the return — `name` never created |
| once, before the `if` | `if`/`else` sets `name` | silently gets the `else` value |

Scope is not an issue for the inside version: a variable assigned inside an `if` inside a function belongs to the whole function, so the `return` can see it. That's the same "the name points at a value" idea from worksheet 26 — the `if` body doesn't create a private box.

Given the guide says input is always well-formed, both are safe. Pick one.

---
---


Fine — that keeps the mapping in one place:

```
before the type branch:   if type_inp == "D": name = ... else: name = ...
inside the type branch:   the squares work you've already done
at the end:               return (?, squares, ?)
```

Write those lines into the file — the name mapping before `if type_inp == "D":`, and fill the return. Paste what you end up with.

---
---


Structure is correct — two separate `if` statements work fine: the first decides `name`, the second builds `squares`. Both run.

Only line 42 is left:

```python
return (, squares, )
```

You've got all three elements: `name` holds the long type string, `squares` is built, and hits started as an empty set.

Write the return line.

---
---


No variable for it — that's the point. `hits` isn't something you compute here; a ship built from input has never been fired at, so its third element is simply the empty set you found earlier (the one `{}` is *not*).

So the third slot takes an expression, not a variable. Type and set are variables; hits isn't.

Complete the line and paste it.

---
---


The third element is the empty set, written `set()`.

```
(name, squares, set())
```

That's the whole return value: the long type string, the squares you built, and an empty hits set. Put `return` in front of it on line 42.

---
---


Yes — line 42 *is* the return line, just with empty slots. You're fixing it in place, not adding a new line:

```python
  return (, squares, )       ← the broken line that's there now
  return (name, squares, set())   ← what it should become
```

Don't add a second return; just replace the contents of that line (2-space indent, same as the other lines directly under `def`).

---
---


5/5 — `ship_from_input` passes every published check. That's 10% of the project done.

```
PASS ('D', '90', '9 0')
PASS ('B', '0', '2 2')
PASS ('B', '90', '3 3')
PASS ('B', '180', '2 2')
PASS ('B', '270', '3 3')
5/5
```

Two notes on the finished function:

- Keep `squares = set()` at the top. The B branches replace it, but the D branches still need it — without it, `squares.add(...)` would fail.
- Wrong-order pairs would still pass some tests, so don't trust a pass as proof of understanding; the point is you can now explain where each square came from.

Next function is `ok_to_place_ship_at(ship, fleet)` — 6%, three tests, and it's the first one that has to say **no**: inside the ocean, not overlapping, not touching another ship. That one needs a new idea (comparing a square against every square of every existing ship), which is where your lectures on loops over lists and conditions come in.

Continue now, or stop here and I'll record progress in `00 Progress.md`?

---
Skipped: I didn't review the stray whitespace-only lines or the long-line style — cosmetic only. Risk: the guide's `Check It!` runs the same five assertions, but it also imports the whole module, so `main()` must stay a stub until you write it.

---
---
