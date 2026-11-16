---
topic: "Battleships lesson 03: ok_to_place_ship_at"
source: "Guide page 1: Fleet; Guide page 3: placement contract"
lecture: "Revision: conditions (03), loops (04), lists and sets (07)"
---
# Lesson 03: `ok_to_place_ship_at(ship, fleet)`

[[Battleships lessons|Lesson map]] · Previous: [[Worksheet Battleships 02 ship_from_input]]

> [!question] The question
> Return `True` if the proposed ship can be placed in the ocean within the given fleet; return `False` otherwise.

**Your answer:** your own placement checker, returning a Boolean value.

> [!tip] Focus
> Test a proposed placement against each rule, without adding the ship to the fleet.

## How we will approach this

Build on your conditions, Boolean expressions, coordinate comparisons, sets and loops. Your progress records return placement as a weak point: use a concrete fleet to explain when a result is justified, rather than memorising where a return belongs.

Start with one pair of squares, then extend to the collection. Rejected placements are expected game results. Distinguish them from programming mistakes instead of adding an error wrapper.

## Part 1: apply the rules on paper

Guide page 1 requires all squares within rows and columns 0–9, no overlap, and no horizontal or vertical contact between different ships. Diagonal contact is allowed.

An existing destroyer occupies `{(4, 4), (4, 5)}`. Each row below is a separate proposed destroyer; the fleet does not accumulate proposals.

1. Predict whether each placement is valid and name the rule you used.

| Proposed squares | Valid? | Reason |
|---|---|---|
| `{(4, 5), (4, 6)}` | ? | ? |
| `{(5, 4), (6, 4)}` | ? | ? |
| `{(5, 6), (5, 7)}` | ? | ? |
| `{(9, 0), (10, 0)}` | ? | ? |

2. For squares `(4, 4)` and `(4, 5)`, what stays the same and what changes? Compare with `(4, 4)` and `(5, 5)`. ?
3. With an empty fleet, which rules still need checking? ?

## Part 2: make the reasoning cover every square

4. Could checking just two squares prove that a five-square battlecruiser fits? Draw a counterexample. ?
5. A placement fails against the third ship in a fleet. What would go wrong if you returned `True` after checking only the first ship? ?

> [!hint]- If the loops feel tangled
> Start with one proposed square and one existing square. Decide their relationship on paper. Then ask what must change when you have a set of squares and a list of ships to inspect.

## Part 3: implement and check

6. Inspect the prototype's placement checker. Find an assumption about ship size that you would need to remove. ?
7. Write your own checker. Use only conditions and loops you understand. Your plain-language plan: ?
8. Test the table, an empty fleet, and a battlecruiser whose problem square is not among the first two you inspect. Record expected and actual results. ?

> [!warning] Common slips
> The anchor being inside the board does not prove that the entire ship fits. Do not reject diagonal-only contact. Avoid treating arbitrary set iteration order as part of the ship's geometry.

## Session record

- Counterexample I drew: destroyer proposing `{(3,1),(3,2)}` against a fleet of `{(1,1),(2,1)}` → `False`, because `(3,1)` sits directly above `(2,1)`. No shared square, so rule 2 is satisfied and rule 3 is the one that rejects it.
- Test results: 10/10 locally — the six assertions published on Guide page 4, plus four edge cases (square at `(9,10)` outside → `False`; corner `(0,0)+(0,1)` → `True`; diagonal contact between two destroyers → `True`; empty fleet → `True`).
- Uncertainty: `return True` was placed inside the square loop, so the function answered after the first square; it took a case whose *second* square was illegal to expose it. `occupied` was created but never filled, so both rules silently passed everything. The four-direction offset list and the `occupied` collection had to be supplied, and "union loop" / `|` are not terms from the lessons — nested `for` with `.add` is the plain version.

## Next

[[Worksheet Battleships 04 is_sunk]]


Worksheet 03 is linked — open `Worksheet Battleships 03 ok_to_place_ship_at` in Obsidian.

**The contract** (from the spec): `ok_to_place_ship_at(ship, fleet)` returns `True` if `ship` can be placed in the ocean given the fleet, `False` otherwise. `6%`, three tests.

**The three rules** from Guide page 1, section *Fleet*:

1. No square of the ship outside the 10×10 field.
2. No square shared with another ship (overlap).
3. No square vertically or horizontally adjacent to a square of another ship. Diagonal contact **is** allowed.

One thing to notice before you write anything: the `ship` argument arrives **already built** — its `squares` set already holds absolute `(row, column)` positions, rotation and all. So this function never touches `rotation_inp` or the anchor. It compares sets.

First test on Guide page 4:

```python
f = [("a destroyer", {(1, 1), (2, 1)}, set())]
ok_to_place_ship_at(("a destroyer", {(3, 1), (3, 2)}, set()), f) == False
```

No squares are shared between the two ships, so rule 2 is satisfied. Yet it's `False`.

Which rule rejects it, and which two squares are responsible?

---
---


Rule 3, yes. Now the specific pair: which square of the new ship `{(3,1), (3,2)}` is adjacent to which square of the fleet's `{(1,1), (2,1)}`?

---
---


Right — `(3,1)` sits directly above `(2,1)`, same column, rows one apart. Overlap would be a shared square; adjacency is *neighbouring* squares, which is a different comparison.

Now think about the data you have. Each ship's `squares` is a **set**. For rule 2 (no shared square) and rule 3 (no touching), you're comparing one set against another set.

For rule 2 first, which is the easiest: how would you ask Python "do these two sets have any square in common?" — and what does it give you when they don't? (You covered set operations in the collections lecture; if the operator name escapes you, describe what you want instead and I'll name it.)

---
---


In Python that's set intersection — the `&` operator:

```python
>>> {(1, 2)} & {(1, 2), (3, 4)}
{(1, 2)}          # they share (1,2)
>>> {(1, 2)} & {(5, 5)}
set()             # nothing shared — empty set, which counts as false
```

So `if new_squares & old_squares:` is true exactly when they share a square. That's rule 2 in one line. (`not a.isdisjoint(b)` says the same thing, but `&` reads better.)

Rule 1 next, and it's the easy one. For a single square `(r, c)`: what condition makes it inside the 10×10 field?

---
---


Close, but re-read the ocean diagram on Guide page 1 — the rows and columns are numbered **0 to 9**, not 1 to 10. Ten values, starting at zero.

So for `(r, c)` = `(0, 0)` — is that inside or outside the field?

---
---


Right — `(0, 0)` is the top-left corner, inside. And `(9, 9)` is the bottom-right, inside. So each square needs `0 <= r <= 9` and `0 <= c <= 9`.

Now the ship has 2 or 5 squares and the function can't assume which. What do you need to do to test that condition against **every** square, and stop at the first one that fails?

---
---


Think of it as a loop with a verdict at the end:

```python
  for sq in ship[1]:      # ship[1] is the squares set
    r = sq[0]
    c = sq[1]
    if r < 0 or r > 9 or c < 0 or c > 9:
      return ?            # this one square is outside the field
  return ?                # the loop finished — what does that mean?
```

There are two `return`s and one rule of thumb: **stop as soon as you know the answer, otherwise answer at the end.**

If the loop never hits that `if`, then every square passed the test. So the last line should say… what?

---
---


True — so rule 1 ends with `return True` after the loop.

You've used exactly this idea already: in `ship_from_input` you computed "one square in each direction from the anchor". Rule 3 needs the same four directions, but for checking rather than building.

For a square `(r, c)`, what are its four vertical/horizontal neighbours, written as `(row, column)` expressions?

---
---


Right. Now, those four neighbours must be compared against something: a given neighbour counts as touching **if it's occupied by any ship in the fleet**. The fleet is a list, so `fleet` itself has no squares — you need the handful of items inside it.

`fleet` is a list of ships. What do you need to build from it so you can ask one question — "is this square occupied?" — without caring which ship occupies it?

---
---


You need **one collection of everything occupied**, so a single membership test answers "is this square taken?". Build it by union — `|`, the sibling of `&`:

```python
occupied = set()
for s in fleet:
  occupied = occupied | s[1]     # union: every square of every ship, no duplicates
```

Then `(r, c) in occupied` is a plain yes/no.

For adjacency: each of your new ship's squares has four neighbours, and if **any** of them is in `occupied`, it's a bad placement. So the check is a loop over the new ship's squares, and inside it something that tests four other squares — and stops at the first hit.

You have the four neighbour expressions written out. How would you test all four without writing four near-identical `if` lines?

---
---


Then put the directions in a list and let the loop do the repetition — the "offsets as data" idea from `ship_from_input`:

```python
  for square in ship[1]:
    r = square[0]
    c = square[1]
    if square in occupied:            # rule 2: overlap
      return ?
    for dr, dc in ?:                  # the four directions, as data
      if (r+dr, c+dc) in occupied:    # rule 3: touching
        return ?
```

Two blanks. The first is what an overlap means for the answer; the second is the same for a touching square.

---
---


Yes. And the second is also `False` — a touching square is as fatal as an overlapping one.

Last blank: `for dr, dc in ?`. You want the four neighbour expressions from before, but stored as *offsets* from `(r, c)` so the loop can add them. Write the list.

---
---


Take them one at a time. `(row+1, column)` means "add 1 to the row, add 0 to the column", so its offset pair is `(1, 0)`.

Now the other three: `(row-1, column)` → `(?, ?)`, `(row, column+1)` → `(?, ?)`, `(row, column-1)` → `(?, ?)`.

---
---


That's the set: `(1,0), (-1,0), (0,1), (0,-1)` — down, up, right, left.

You have every piece now. The function, in words:

1. Build `occupied` — union of `s[1]` for every `s` in `fleet`.
2. For each square of `ship`:
 - outside `0..9` in either coordinate → `False`
 - already in `occupied` → `False`
 - any of its four neighbours in `occupied` → `False`
3. After the loop → `True`.

All three checks can sit in that one loop; the order doesn't matter, since any failure is `False` anyway.

Write it into `battleships.py`, save, then run the six published assertions:

```
cd "/home/suraj/Documents/Project 1" && python3 -c "
from battleships import ok_to_place_ship_at as ok
d1 = ('a destroyer', {(1,1),(2,1)}, set())
b1 = ('a battlecruiser', {(5,5),(5,6),(5,7),(6,5),(4,7)}, set())
b2 = ('a battlecruiser', {(4,4),(4,5),(3,4),(2,4),(2,3)}, set())
cases = [
 (('a destroyer',     {(3,1),(3,2)}, set()), [], True),
 (('a battlecruiser', {(3,3),(3,2),(3,4),(4,2),(2,4)}, set()), [], True),
 (('a destroyer',     {(3,1),(3,2)}, set()), [d1], False),
 (('a battlecruiser', {(3,5),(3,6),(2,5),(1,5),(1,4)}, set()), [d1,b1], True),
 (('a battlecruiser', {(2,4),(1,4),(1,5),(1,6),(0,6)}, set()), [d1,b2], False),
 (('a battlecruiser', {(5,6),(4,6),(4,7),(4,8),(3,8)}, set()), [('a battlecruiser', {(6,4),(6,5),(5,4),(4,4),(4,3)}, set())], True),
 (('a battlecruiser', {(4,1),(3,1),(3,2),(3,3),(2,3)}, set()), [('a battlecruiser', {(6,4),(6,5),(5,4),(4,4),(4,3)}, set()), ('a battlecruiser', {(5,6),(4,6),(4,7),(4,8),(3,8)}, set())], False),
]
ok_n = 0
for ship, f, exp in cases:
  got = ok(ship, f)
  ok_n += got == exp
  print('PASS' if got == exp else 'FAIL', got, 'expected', exp)
print(f'{ok_n}/{len(cases)}')
"
```

Tell me what it prints.

---
---


It's a list of two-item tuples — square brackets for the list, round brackets for each pair:

```python
[(1, 0), (-1, 0), (0, 1), (0, -1)]
```

Order inside each pair matters: first is the change to the **row**, second the change to the **column** — the same order as `(r, c)`.

Then `for dr, dc in [(1, 0), (-1, 0), (0, 1), (0, -1)]:` unpacks each pair into the two names on the first trip round `dr = 1, dc = 0`, then `dr = -1, dc = 0`, and so on. So inside the loop, `(r+dr, c+dc)` gives you down, up, right, left in that order.

---
---


`NameError: name 'occupied' is not defined`. Four separate things:

1. **`occupied` is never built.** It needs the union loop before your square loop.
2. **Rule 1 is missing** — nothing checks the `0..9` bounds.
3. **Line 9 says `return True`** when a neighbour is occupied. That's the touching case, the one the whole loop exists to reject.
4. **No final `return True`.** If the loop finishes without returning anything, the function returns `None` — and `None != True`, so every valid placement fails.

Question on number 3 before you patch it: the guide's test expects `False` when `(3,1)` touches `(2,1)`. So when `(r+dr, c+dc)` *is* in `occupied`, what should the function return?

---
---


Correct on both counts: neither is in your file. Only lines 2–9 got written. The `occupied` union loop and the bounds check existed in the chat skeleton and never made it in.

What's missing, and where:

- **Before** `for square in ship[1]:` — build `occupied`: empty set, then `for s in fleet: occupied = occupied | s[1]`.
- **Inside** the square loop, right after `c = square[1]` — the bounds test: if `r < 0 or r > 9 or c < 0 or c > 9`, return `False`.

And my earlier question is still open, about your line 9: when `(r+dr, c+dc)` **is** in `occupied`, does the function return `True` or `False`?

---
---


Yes — `False`. A neighbour that's occupied means the placement is illegal, so the moment you find one you're done and the answer is `False`.

But your edits aren't on disk. `battleships.py` was last saved **20:58**, it's now **21:03**, and the function on disk is still the same nine lines: no `occupied`, no bounds check, line 9 still `return True`.

Check the editor tab — if there's a dot or an asterisk next to the filename, it's unsaved. Also worth confirming the tab's full path ends in `Project 1/battleships.py`, not `prototype_battleships.py`.

Once it's saved, two things still to add besides what you wrote: change line 9 to `return False`, and put a `return True` after the outer loop (unindented to the `for`, so it runs only when nothing was rejected).

---
---


Both return `None`, which tells you exactly what's wrong:

1. **`occupied` is created but never filled.** Line 2 is `occupied = set()` and line 3 already starts the square loop — the union over `fleet` never happens, so `occupied` stays empty and neither rule 2 nor rule 3 can ever fire.
2. **No final `return True`.** Falling off the end of a function returns `None`, which is why both calls gave `None` instead of `False` and `True`.

Go back to the shape I gave earlier:

```python
occupied = set()
for s in fleet:
  occupied = occupied | s[1]     # ← missing
```

What goes between your line 2 and line 3?

---
---


I did, in the message where I introduced union — but no matter, here it is directly:

```python
occupied = set()
for s in fleet:
  occupied = occupied | s[1]
```

`s[1]` is that ship's `squares` set, and `|` glues it onto what you already have. After the loop, `occupied` holds every square of every ship in the fleet.

Add those two lines between your `occupied = set()` and your square loop, plus a final `return True` after the square loop, then re-run:

```
python3 -c "from battleships import ok_to_place_ship_at as ok; print(ok(('a destroyer', {(3,1),(3,2)}, set()), [('a destroyer', {(1,1),(2,1)}, set())]))"
```

Expected `False`.

---
---


Fair — "union loop" is jargon I made up, and `|` is the sets-lecture notation. Drop both. Use what you already used in `ship_from_input`: a loop and `add`.

You want one set holding every square of every ship. Two loops, plainly:

```python
occupied = set()            # an empty set to collect into
for s in fleet:             # each ship is a tuple
  for square in s[1]:       # its squares set
    occupied.add(square)    # put each square into occupied
```

Read it as: "start with nothing; for each ship, for each of its squares, add that square to my set." After that, `occupied` contains every square any ship occupies.

Then your existing loop compares against it, and after it, `return True`.

So three things to add to your function: that nested loop, the `return True` at the end, and nothing else.

---
---


`6/7` — and the one failure is exactly the indentation of that last line.

```python
  for square in ship[1]:
    ...
    for dr, dc in [...]:
      if (r+dr, c+dc) in occupied:
        return False
    return True        ← 4 spaces: INSIDE the square loop
```

At 4 spaces, `return True` runs after the **first** square is checked, and the loop stops there. My earlier three quick cases passed by luck: whichever square Python handed back first happened to be fine, so the answer looked right.

The failing case needs the *second* square checked:

```
fleet: battlecruiser {(6,4),(6,5),(5,4),(4,4),(4,3)}
new:   battlecruiser {(4,1),(3,1),(3,2),(3,3),(2,3)}   → expected False
got True because the first square inspected was clear
```

`return True` belongs at **2 spaces**, level with `for square in ship[1]:` — the place that runs only once every square has been checked and none was rejected. Dedent it by two spaces and re-run.

---
---


10/10, including two extra edge cases I added:

```
PASS  outside the ocean (9,10)          → False
PASS  corner (0,0)+(0,1)                → True
PASS  diagonal contact (1,1) vs (2,2)    → True   (diagonal is allowed)
```

`ok_to_place_ship_at` is done — 6%. Three functions now, 16% of the project.

The bug you just fixed is the same one from 31/10: `best = 0` inside vs outside the loop. Here it was `return True` inside vs outside the `for` — inside means "answer after the first square", outside means "answer after all of them". Same question every time: *is this line about one item, or about the whole bunch?*

Next is `is_sunk(ship)` — **15%**, the biggest single function, one argument only. It's the first one needing the type to matter in a different way: a destroyer needs all its squares hit, a battlecruiser only its long side.

Keep going, or stop here and I'll record progress?

---
Skipped: the guide's own `Check It!` buttons (I approximated them locally); the three real tests may include cases I didn't invent. Risk: my `occupied` build uses `add` per square rather than `|`, which is fine here but worth remembering if `fleet` ever gets large — irrelevant at this size.

---
---


Your final version:

```python
def ok_to_place_ship_at(ship, fleet):
  occupied = set()
  for s in fleet:
    for square in s[1]:
      occupied.add(square)
  for square in ship[1]:
    r = square[0]
    c = square[1]
    if r < 0 or r > 9 or c < 0 or c > 9:
      return False
    if square in occupied:
      return False
    for dr, dc in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
      if (r+dr, c+dc) in occupied:
        return False
  return True
```

**Lines 1–5 — collect what's already taken.**

| Line | What it does |
|---|---|
| `def ok_to_place_ship_at(ship, fleet):` | Two arguments: the ship *proposing* to be placed, and the fleet already placed. Order is fixed by the spec. |
| `occupied = set()` | A name for an empty set. Nothing in it yet. It's created **once**, before any loop, because it must survive across every ship. |
| `for s in fleet:` | One trip per ship. `fleet` is a list, so `s` is one whole ship tuple. |
| `for square in s[1]:` | `s[1]` is that ship's `squares` set — the middle element. So `square` is one occupied square at a time. |
| `occupied.add(square)` | Puts it in the collection. By the end, every square of every ship is in `occupied`. |

After those five lines, with `fleet = [("a destroyer", {(1,1),(2,1)}, set())]`, the contents are:

```
occupied = {(1, 1), (2, 1)}
```

**Lines 6–15 — test the proposal, one square at a time.**

| Line | What it does |
|---|---|
| `for square in ship[1]:` | Now the *candidate* ship's squares. `ship[1]` again — the middle element. |
| `r = square[0]`, `c = square[1]` | Pull the two numbers out. `square` is a pair like `(3, 1)`, so `square[0]` is the row, `square[1]` the column. |
| `if r < 0 or r > 9 or c < 0 or c > 9:` | Rule 1. Four ways to be outside. `or` means any one of them is enough. |
| `return False` | The moment a square is outside the field, the whole placement is illegal — no need to look further. |
| `if square in occupied:` | Rule 2. Is *this exact square* already taken? |
| `return False` | Overlap — illegal. |
| `for dr, dc in [(1,0), (-1,0), (0,1), (0,-1)]:` | The four directions as data: down, up, right, left. No arithmetic on four separate `if`s; one body, four trips. |
| `if (r+dr, c+dc) in occupied:` | Rule 3. The neighbour square — this square shifted by the offset. |
| `return False` | A neighbour is occupied → they'd be touching → illegal. |

**Line 16 — `return True`, at 2 spaces, outside both loops.**

This is the only exit that means "legal". It is reached only if every square of the ship got past all three rules without any `return False` firing. Two spaces of indentation is what puts it after the loop rather than inside it — the same distinction as `best = 0` inside vs outside on 31/10.

**Two things your code doesn't do, and doesn't need to:**

- It never looks at `ship[0]` (the type). A destroyer's 2 squares and a battlecruiser's 5 squares are already sitting in `ship[1]`, so the same loop handles both.
- It never looks at rotation or anchor. By the time this function is called, those have been turned into absolute squares.

**Worked trace:** `ship = ("a destroyer", {(3,1),(3,2)}, set())`, fleet as above.

```
occupied = {(1,1), (2,1)}
square (3,1): bounds ok; (3,1) not in occupied; neighbours (4,1) (2,1)✓ (3,2) (3,0)
                                      (2,1) is occupied -> return False
```

It never reaches the second square, because the first one already decided.

One check before `is_sunk` — in that trace, which line number returned `False`?

---
---


Progress saved and pushed:

```
7b8d5e1 2026-11-15 progress: battleships ok_to_place_ship_at
f2204c0 2026-11-15 progress: battleships ship_from_input
## main...origin/main   (clean, nothing unpushed)
```

What went into the notes:

- **`Worksheet Battleships 03`** — session record: the `(3,1)`/`(2,1)` adjacency counterexample, 10/10 with the four edge cases named, and the two real slips (`return True` inside the loop, `occupied` created but never filled).
- **`00 Progress.md`** — new weak-spot block: *one item or the whole bunch*. `return True` inside the `for` answered after the first square, and three earlier cases passed by luck. Plus: building a collection and never filling it; and that "union loop" / `|` isn't lesson language, nested `for` + `.add` is.
- **`Battleships lessons.md`** — status line: three functions done, next is `is_sunk`.

Two things still marked unverified: the caller/parameter/return diagram for `ship_type`, and your line-by-line read-back of `ok_to_place_ship_at` (you hadn't yet answered which line returned `False` in the trace).

That leaves the score so far at 16% written, and `is_sunk` (15%) is the biggest single one. Say when you want to start it.

---
Skipped: I didn't push anything from `/home/suraj/Documents/Project 1` — that folder isn't a git repo here, so your `battleships.py` exists only on this machine. Risk: if that folder is supposed to sync to the Windows laptop, it currently doesn't; mention it if you want that sorted.

---
---


Good stopping point. Tonight's tally:

| Function | Status |
|---|---|
| `ship_type` | done |
| `ship_from_input` | done, 5/5 |
| `ok_to_place_ship_at` | done, 10/10 |
| `is_sunk` … `main` | not started (6 functions) |

Next session starts at `is_sunk` — 15%, one argument, and the first time the ship's *type* changes a rule (destroyer: all squares; battlecruiser: long side only). Worksheet 04 is ready in the vault.

Two things left marked unverified that we can pick up whenever: the caller/parameter/return diagram for `ship_type`, and the line-by-line read-back of `ok_to_place_ship_at`.

Notes are committed and pushed, so the laptop will see them on `git pull`.

---
Skipped: no backups beyond git — `battleships.py` lives only in `/home/suraj/Documents/Project 1` on this machine. Risk: if that folder is lost, tonight's code is gone even though the notes survive.

---
---
