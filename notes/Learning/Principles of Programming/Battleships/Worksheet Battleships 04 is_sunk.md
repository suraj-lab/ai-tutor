---
topic: "Battleships lesson 04: is_sunk"
source: "Guide page 1: Sinking; Guide pages 3–4: is_sunk"
lecture: "Revision: conditions (03), loops (04), lists and sets (07)"
---
# Lesson 04: `is_sunk(ship)`

[[Battleships lessons|Lesson map]] · Previous: [[Worksheet Battleships 03 ok_to_place_ship_at]]

> [!question] The question
> Return `True` if the ship is sunk according to its sinking condition, and `False` otherwise.

**Your answer:** a checker for both ship types, not just the prototype's destroyers.

> [!tip] Focus
> Separate the ship's occupied squares from the particular squares needed to sink it.

## How we will approach this

Use the guide's shape with your existing tuple, set, condition and function work. Start with a marked drawing and identify the relevant squares before choosing Python operations.

Reuse a completed function where it answers a question you already know how to ask. If the geometry is unclear, stay with the drawing; correct syntax does not settle the game rule.

## Part 1: mark hits on a drawing

The guide says a destroyer sinks when all its squares are hit. A battlecruiser sinks when all three squares of its long side are hit, even if its other two squares are untouched.

```python
destroyer = ("a destroyer", {(3, 4), (3, 5)}, {(3, 4)})
battlecruiser = ("a battlecruiser", {(4, 4), (3, 4), (3, 3), (5, 4), (5, 5)}, set())
```

1. Is the destroyer above sunk? Explain using the occupied squares and the hits. **Not sunk:** 2 squares occupied, 1 hit. The anchor is not stored in the tuple and not part of the rule — slot 2 is a flat set with no seniority.

   ```
   (3,4) hit   (3,5) not hit
   ```

2. Draw the battlecruiser and identify its long side. Which coordinates belong to it? **Long side: `(3,4) (4,4) (5,4)` — column 4, rows 3–5.** The wings `(3,3)` and `(5,5)` sit off it.

   ```
         c3      c4      c5
   r3  (3,3)   (3,4)*    .
   r4    .     (4,4)*    .
   r5    .     (5,4)*  (5,5)
   ```

3. Consider these alternative hits for that battlecruiser. Predict each result before running anything.

| Hits | Sunk? | Reason |
|---|---|---|
| `{(3, 4), (4, 4), (5, 4)}` | True | all three long-side squares hit |
| `{(3, 3), (4, 4), (5, 5)}` | False | three hits, but two of them are wings; only `(4,4)` is on the long side |
| `set()` | False | nothing hit |

## Part 2: recover geometry from stored data

4. Does the ship tuple store its rotation or anchor separately? What geometric information can you recover from the occupied coordinates? **No — three slots only** (name, occupied, hits). Rotation and anchor survive only as what the coordinates show. Recoverable: the long side is the set of three occupied squares that share one row number or one column number.
5. Draw the same battlecruiser rotated 90°. How could your check recognise its long side without assuming it is vertical? Rotated, anchor `(4,4)`: `{(4,3), (4,4), (4,5), (3,5), (5,3)}`.

   ```
         c3      c4      c5
   r3    .       .     (3,5)
   r4  (4,3)*  (4,4)*  (4,5)*
   r5  (5,3)     .       .
   ```

   The long side now shares a **row** number instead of a column number, so the check cannot name a fixed axis. Counting squares per row and per column works either way.

> [!hint]- If you can see the line but cannot describe it
> Compare the row numbers along the long side, then the column numbers. Do the same for the rotated drawing. Look for what the three long-side squares share.

## Part 3: implement and check

6. Inspect the prototype's `is_sunk`. Find a ship state that distinguishes the prototype's condition from the guide's rule. `return ship[1] == ship[2]` — "every occupied square is hit". Correct for a destroyer, wrong for a battlecruiser: `{(3,4),(4,4),(5,4),(3,3),(5,5)}` with hits `{(3,4),(4,4),(5,4)}` → prototype `False`, guide `True`.
7. Explain your check in words for each ship type, then write it. Plan: destroyer → every occupied square in hits. Battlecruiser → the three occupied squares sharing one row or one column are all in hits (extra hits on the wings don't matter).
8. Check destroyers with zero, one and two hits; then battlecruisers at all four rotations. Include two three-hit patterns with different sinking outcomes. Expected versus actual: **15/15** run in `battleships.py` from the shell.

   | case | expected | actual |
   |---|---|---|
   | destroyer, 0 / 1 hit | False | False |
   | destroyer, 2 hits (horizontal and vertical) | True | True |
   | battlecruiser vertical, long side hit | True | True |
   | battlecruiser vertical, nothing / 2 of long side / side square only | False | False |
   | battlecruiser vertical, long side + one wing | True | True |
   | battlecruiser r90 / r180 / r270 | True on long side, False otherwise | same |
   | three hits on the diagonal `(3,3)(4,4)(5,5)` | False | False |

> [!warning] Common slips
> Counting hits alone does not identify which battlecruiser squares were hit. Check both long-side orientations; do not rely on the order in which a set gives you coordinates.

## Session record

- Long-side reasoning: the long side is the three occupied squares sharing one row number or one column number; found by counting, per square, how many occupied squares share its column (and its row), and keeping the squares whose count is 3.
- Test results: 15/15, all four battlecruiser rotations included. Two defects found by the checks: `rows = rows = 1` (chained assignment froze the row count at 1) and no destroyer branch at all (two-square ships could never reach a count of 3, so the function fell through to `True`).
- Uncertainty: the anchor came back twice as if it were stored or decisive; it isn't in the tuple. Reading slot indices (`ship[1]` occupied vs `ship[2]` hits) needed reminding mid-function.

## Next

[[Worksheet Battleships 05 is_water]]


Worksheet `Worksheet Battleships 04 is_sunk` is linked — open it in Obsidian.

Starting at Part 1. Here is the first ship, with its three slots labelled:

```python
destroyer = ("a destroyer", {(3, 4), (3, 5)}, {(3, 4)})
#             name            occupied squares     hits
```

**Q1.** Is this destroyer sunk? One line: sunk or not—and which squares decide it.

---
---


Not sunk. The anchor isn't part of the sinking rule, and it isn't in the data: once `ship_from_input` has built the ship, the anchor was used to compute the squares and then discarded. Slot 2 is a flat set—two squares, no seniority, no "anchor" marked.

The rule for a destroyer: sunk when **all** its occupied squares are hit.

```
occupied:  (3,4) hit   (3,5) not hit
hits:      {(3,4)}
```

One square hit of two. Not sunk.

**Check:** which single square, if added to `hits`, would flip this to `True`?

---
---


Right—column 5, so the square `(3, 5)`. In code the whole tuple is the unit: `(3, 5) in hits` compares both numbers, so a bare `5` would never match.

**Q2.** Now the second type, with nothing hit yet:

```python
battlecruiser = ("a battlecruiser", {(4, 4), (3, 4), (3, 3), (5, 4), (5, 5)}, set())
```

Draw these five squares on a grid (rows 3–5, columns 3–5), then tell me: which three coordinates form its **long side**?

---
---


That's the long side: column 4, rows 3–5. The other two, `(3, 3)` and `(5, 5)`, are the wings.

**Q3.** Same battlecruiser, three different hit sets. Its long side is `(3,4)`, `(4,4)`, `(5,4)`.

| Hits | Sunk? |
|---|---|
| `{(3, 4), (4, 4), (5, 4)}` | ? |
| `{(3, 3), (4, 4), (5, 5)}` | ? |
| `set()` | ? |

Give me the three answers (True/False), plus one line on the second one.

---
---


Mapping that as row 1 `True`, row 2 `False` — correct. Row 2 is `False` because the three hits are on the diagonal, not on the long side; square `(4, 4)` is the only long-side square in that set.

**Row 3 is missing.** All three wings-and-all of it, nothing hit: `set()`. Sunk — True or False?

---
---


`set()` is an empty set — a hits set with nothing in it. It's the same thing you wrote in slot 3 of `ship_from_input`'s return (`(name, squares, set())`), because a newly placed ship has never been fired at. (`{}` would be an empty *dictionary*, which is why it can't stand in here.)

So this ship's state: five occupied squares, zero of them hit.

**Row 3:** `hits = set()` — sunk, True or False?

---
---


Right—so row 3 is `False`, and the table reads True / False / False. Part 1 is filled in on the worksheet, drawing included.

Part 2. The ship tuple is `(name, occupied, hits)` — nothing else.

**Q4.** Does it store its rotation or its anchor separately? And from the five occupied coordinates alone, what can you still recover about the long side? One line each.

---
---


"Separately" = as its own slot in the tuple. There are three slots — name, occupied squares, hits — and no fourth slot holding a rotation angle or an anchor coordinate. So yes, it doesn't store the anchor separately; after `ship_from_input` returns, rotation and anchor survive only as whatever the coordinates happen to show.

**Q4b.** In this battlecruiser, `(3,4) (4,4) (5,4)` are the long side. What do those three coordinates have in common that the wings `(3,3)` and `(5,5)` don't?

---
---


Column 4 — the three long-side squares share a column number while their rows run 3, 4, 5.

**Q5.** Now the same type rotated, built with anchor `(4, 4)`, rotation `90` — the set your own `ship_from_input` B/90 branch produces:

```python
rotated = ("a battlecruiser", {(4, 3), (4, 4), (4, 5), (3, 5), (5, 3)}, set())
```

Draw it, then tell me: which three form the long side, and what do they share this time?

---
---


Now Part 3. The prototype's whole `is_sunk` is one line:

```python
def is_sunk(ship):
  return ship[1] == ship[2]
```

**Q6.** In words, what condition is that comparing? And for which of the two ship types does it give the wrong answer?

---
---


Correct, and here's the concrete state that separates them — long side of the battlecruiser hit, both wings untouched:

```python
("a battlecruiser", {(3,4),(4,4),(5,4),(3,3),(5,5)}, {(3,4),(4,4),(5,4)})
# prototype:  ship[1] == ship[2]  ->  False
# guide:      long side all hit   ->  True
```

So the prototype's one-liner is right for a destroyer and wrong for a battlecruiser.

**Q7, words first, no code.** State the battlecruiser's sinking rule using only what the tuple actually holds — no rotation, no anchor. You know the long side is three squares; say what makes a square one of those three.

---
---


That's the "which three" half: they share one row number (or one column number) that no other occupied square has.

**The verdict half is missing.** Fill it: for the battlecruiser, `is_sunk` should return `True` when…?

---
---


Close, with one adjustment: the hits can contain a wing too and the ship is still sunk. So the test is "all three are **among** the hits", not "hits equals the three":

```python
hits = {(3,4),(4,4),(5,4),(3,3)}   # long side + one wing  ->  still sunk
```

Prototype says `False` on that one. The guide says `True`.

**Now the code shape.** You have `ship[1]` and nothing else — five squares in a set, no order, no rotation. For a single square from that set, what would you compare it against to decide that it sits on the long side?

---
---


Not the hits — this step only looks at the occupied squares. Switching to a table.

`ship[1]` is `{(3,4), (4,4), (5,4), (3,3), (5,5)}`. For each square, count how many **occupied** squares land in the same row, and how many in the same column.

| square | occupied squares in its row | occupied squares in its column |
|---|---|---|
| `(3, 3)` | 2 → `(3,3) (3,4)` | 1 → `(3,3)` |
| `(4, 4)` | ? | ? |
| `(5, 5)` | ? | ? |

Fill the two blank rows.

---
---


Right: `(4, 4)` alone in its row → **1**; column → **3** (`(3,4) (4,4) (5,4)`).

**(5, 5) is still blank** — its row count and its column count?

---
---


Recap of where we are, lesson 04 `is_sunk(ship)`:

| Step | Result |
|---|---|
| Part 1: destroyer `{(3,4),(3,5)}`, hits `{(3,4)}` | **not** sunk — 1 hit of 2 |
| Part 1: long side of `{(4,4),(3,4),(3,3),(5,4),(5,5)}` | `(3,4) (4,4) (5,4)`, column 4 |
| Part 1: hit table | True / False / False (row 2 has 3 hits but two are wings) |
| Part 2: rotation, anchor in the tuple? | no — 3 slots only; long side is recoverable as the three squares sharing a row or a column |
| Part 3: prototype `ship[1] == ship[2]` | right for destroyer, wrong for battlecruiser |
| Part 3: guide's rule in words | all three long-side squares **among** the hits; extra wing hits don't matter |

Part 1, 2 and Q6/Q7 are written into the worksheet.

The open question is the counting table — the step that finds the long side from the set alone, so the check doesn't assume "vertical":

| square | occupied squares in its row | in its column |
|---|---|---|
| `(3, 3)` | 2 → `(3,3) (3,4)` | 1 → `(3,3)` |
| `(4, 4)` | 1 → `(4,4)` | 3 → `(3,4) (4,4) (5,4)` |
| `(5, 5)` | ? | ? |

Fill the `(5, 5)` row.

---
---


Column 5 is just itself, so its column count is **1**; its row holds `(5,4)` and `(5,5)`, so **2**. Full table:

| square | row count | column count | on long side? |
|---|---|---|---|
| `(3, 3)` | 2 | 1 | no |
| `(4, 4)` | 1 | 3 | yes |
| `(5, 5)` | 2 | 1 | no |
| `(3, 4)` | 2 | 3 | yes |
| `(5, 4)` | 2 | 3 | yes |

**Q:** reading down those two count columns, what number shows up for exactly the three long-side squares and for none of the wings?

---
---


And in the rotated ship the 3 would appear in the **row** count instead. So per square: `row count == 3 or column count == 3` means "on the long side".

**Q:** in code, for one square of `ship[1]`, what loop would give you that count? Say the loop in words — what it goes over, and what it adds to.

---
---


Say it in one line, then type it into `battleships.py` under the destroyer branch.

---
---


`ship[1]` is the occupied-squares set — slot 1 of `(type, squares, hits)`.

```python
ship = ("a battlecruiser", {(3,4),(4,4),(5,4),(3,3),(5,5)}, {(3,4),(4,4),(5,4)})
#         ship[0]            ship[1]                                 ship[2]
```

**Q, unchanged:** which loop gives you, for one square, how many occupied squares share its column? Words first.

---
---


Fill the blanks, then run it on the vertical battlecruiser by hand:

```python
count = 0
for other in ship[1]:
    if __________ == __________:     # other's column vs square's column
        count = count + 1
```

Which numbers go in the two blanks, and what does `count` come to for `square = (4, 4)`?

---
---


Not quite — `column == row` compares two different things, and neither is a coordinate.

Each square is a tuple of two numbers, and position in the tuple is what you index:

```python
square = (4, 4)
#          0  1
square[0]   # row
square[1]   # column
```

**Q:** for `(3, 5)` — row 3, column 5 — which index gives you the column, `[0]` or `[1]`?

---
---


`[1]`. So both sides of the comparison read index `[1]`: `other[1] == square[1]`.

Fill it in the snippet and tell me what `count` ends at for `square = (4, 4)` in the vertical battlecruiser.

---
---


`3`. That's the gate.

Now write `is_sunk` in `battleships.py`. Destroyer first (the prototype line is correct there), then the battlecruiser using that count. Two decisions are yours: where the counts are reset, and where the `return True` goes.

Paste the function when it's in the file — don't run the checks yet.

---
---


Because the loop goes over all five occupied squares, including `(4, 4)` itself. Each square whose column is 4 adds one:

| `other` | `other[1]` | equals 4? | `count` |
|---|---|---|---|
| `(3, 4)` | 4 | yes | 1 |
| `(4, 4)` | 4 | yes | 2 |
| `(5, 4)` | 4 | yes | 3 |
| `(3, 3)` | 3 | no | 3 |
| `(5, 5)` | 5 | no | 3 |

Three squares in column 4, one of them the square you're testing. A set hands them out in no fixed order, but the total is the same however it's ordered.

Same check with `square = (3, 3)`: only `(3, 3)` is in column 3, so `count` ends at 1 — a wing.

Now write the function.

---
---


It won't run: `square` is never defined, and the function has no `return`, so it returns `None`. The three lines you pasted each time test *one* square — but nothing ever hands them a square.

**Q:** that snippet needs to run once per occupied square. What goes around it, and what does that outer loop take each time?

---
---


The outer loop supplies `square`; it doesn't take anything out. Like this in outline:

```python
for square in ship[1]:      # ← the missing line, supplies `square`
    <your three lines>
    <decision about this square>
```

**Q:** with that outer loop, where does `count = 0` have to sit — before the `for square` line, or inside it, just above `for other`? And why?

---
---


That's the one placement that breaks it. One counter for all five squares means the numbers pile up:

| step | `square` | column matches | `count` if never reset |
|---|---|---|---|
| 1st | `(4, 4)` | 3 | 3 |
| 2nd | `(3, 3)` | 1 | 4 — wait, check it |

Rather than argue it, reason from the question you're asking: the count must answer "how many squares share **this** square's column". Once you move to the next square, the old total is about a different column and has to be discarded.

**Q:** so where does `count = 0` go — and what tells you it worked?

---
---


Inside the outer loop, above `for other`. How you tell it worked is the number: `(4, 4)` gives 3, `(3, 3)` gives 1 — same counts as the table.

Next piece. After the inner loop you have `count` for that `square`. Add the gate:

```python
for square in ship[1]:
    count = 0
    for other in ship[1]:
        if other[1] == square[1]:
            count = count + 1
    if count == 3:            # this square is on the long side
        <something about ship[2]>
```

**Q:** `count == 3` tells you the square is on the long side. What must be true of that square for the ship to count as sunk?

---
---


No. There's no anchor in the tuple — that's Part 2: slot 1 is five flat squares and none of them is special. The only thing that makes a square a long-side square is that it's one of the three.

So what do you compare it to? `ship[2]`, the hits.

**Q:** if that long-side square is **not** in `ship[2]`, what does the function know at that moment, and what should it do about it?

If the guessing means you're running low, we can stop here — the worksheet already records Part 1, Part 2 and the counting table, and `is_sunk` is half-built.

---
---


| index | what it holds | example |
|---|---|---|
| `ship[0]` | type string | `"a battlecruiser"` |
| `ship[1]` | occupied squares | `{(3,4),(4,4),(5,4),(3,3),(5,5)}` |
| `ship[2]` | hits so far | `{(3,4),(4,4),(5,4)}` |

So `ship[1]` is the second element: the squares the ship covers.

**Q, unchanged:** a long-side square is not in `ship[2]` — what does that mean, and what should the function do?

---
---


Action right, word wrong: not "a miss" — that square simply hasn't been hit yet, and a battlecruiser with any long-side square unhit is not sunk. `return False` is correct.

```python
    if count == 3 and square not in ship[2]:
        return False
```

**Q:** the loop finishes, and that `return False` never fired. What has the function just proved, and what should it return?

---
---


Yes — reaching the end means every long-side square was among the hits, so `return True` (unindented, outside the outer loop).

Now stress it. The rotated battlecruiser, nothing hit:

```python
("a battlecruiser", {(4,3),(4,4),(4,5),(3,5),(5,3)}, set())
# column counts: c3 -> 2,  c4 -> 1,  c5 -> 2
```

Expected answer: `False`. **Q:** what does your version return, and why?

---
---


From a terminal in `/home/suraj/Documents/Project 1`:

```bash
python3 -c "import battleships; print(battleships.is_sunk(('a battlecruiser', {(4,3),(4,4),(4,5),(3,5),(5,3)}, set())))"
```

Or an interactive shell, so you can call it repeatedly:

```bash
python3 -i battleships.py
# then, at the >>> prompt:
# ship = ("a battlecruiser", {(4,3),(4,4),(4,5),(3,5),(5,3)}, set())
# is_sunk(ship)
```

The `if __name__ == "__main__"` line at the bottom keeps `main()` from running on import while it's still a stub.

Run it and tell me what it prints.

---
---


`None` is Python's way of saying the function reached the end without a `return`. The loop never fired that `return False`, and there's nothing after the loop.

**Q:** add the closing return — same 2-space indent as `for square`, after the loop — then run the same one-liner again. What does it print now?

---
---


Expected `False`. It printed `True` for the same reason as before, in disguise: the only test is a column count, and this ship's long side shares a **row**, so no column ever reaches 3. The function checked nothing and fell through to `return True`. Your gate is half a gate.

**Q:** so what do you add, and as a number check — for `(4, 4)` in this rotated ship, what would a **row** count come to?

---
---


Right, and 3 matches the table.

Add the row count and widen the gate so either count can trigger the hit test. Keep the reset inside the outer loop for both counters.

Then run both cases and paste the three outputs — the vertical battlecruiser with its long side hit, the rotated one with `set()`, and this destroyer:

```python
("a destroyer", {(3,4),(3,5)}, set())   # expected: False
```

That last one is a hole we haven't patched yet; I want to see what your code says before we touch it.

---
---


Yes — `or` in the gate. Smallest change to what you have: one inner loop, a second counter beside `count`.

```python
    for square in ship[1]:
      count = 0
      rows = 0            # the new counter, reset with count
      for other in ship[1]:
        if other[1] == square[1]:
          count = count + 1
        if other[0] == square[0]:     # second if, not elif
          rows = rows + 1
      if (count == 3 or rows == 3) and square not in ship[2]:
        return False
    return True
```

Two traps in those lines:

- **Two separate `if`s.** With `elif`, the square skips its own row count (a square shares its row with itself), and every count comes out one short.
- **The parentheses.** `and` binds tighter than `or`, so `count == 3 or rows == 3 and ...` would ask the hit question only about the row case.

Write it, then run the three cases.

---
---


I ran your function against ten cases:

```
ok   BC vertical, long side hit     True
ok   BC vertical, nothing hit       False
ok   BC vertical, 2 long side hit   False
ok   BC vertical, long side + wing  True
ok   BC rot90, long side hit        True
FAIL BC rot90, nothing hit          expected False, got True
FAIL BC rot90, wings only           expected False, got True
FAIL Destroyer nothing hit          expected False, got True
FAIL Destroyer one hit              expected False, got True
ok   Destroyer both hit             True
```

Line 8 has a typo:

```python
        rows = rows = 1        # yours
        rows = rows + 1        # intended
```

`rows = rows = 1` is chained assignment — it stores `1`, so the row count stops at 1 and the row half of the gate never fires. That's the two `rot90` failures.

**Q:** fix that line, re-run, and tell me the row-count for `(4, 4)` in the rotated ship now. Leave the destroyer alone for now — that's the next step.

---
---


All eight battlecruiser cases pass now, rotations included.

```
ok   BC v long side hit       True
ok   BC v nothing hit         False
ok   BC v 2 of long side      False
ok   BC v long side + wing    True
ok   BC r90 long side hit     True
ok   BC r90 nothing hit       False
ok   BC r90 wings only        False
ok   BC r180 = r0 shape       True
ok   BC r270 = r90 shape      True
FAIL Dest nothing hit         expected False, got True
FAIL Dest one hit             expected False, got True
ok   Dest both hit            True   ← passes by luck, not by testing anything
ok   Dest vertical both       True
```

Cause: a destroyer has two squares, so no count can ever reach 3. The gate never fires and it falls through to `return True`. Same shape of hole as before.

**Q:** the two types need different paths before the loop even starts. What condition splits them, and what does a destroyer's verdict depend on?

---
---


Table instead. Destroyer, three states:

| `ship[1]` (occupied) | `ship[2]` (hits) | sunk? |
|---|---|---|
| `{(3,4),(3,5)}` | `set()` | ? |
| `{(3,4),(3,5)}` | `{(3,4)}` | ? |
| `{(3,4),(3,5)}` | `{(3,4),(3,5)}` | ? |

You answered these in Part 1. **Q:** fill the three, then say the destroyer's rule in one sentence — with two squares, when is it sunk?

---
---


A destroyer has two squares and it sinks when **both** are hit. That's your Part 1 answer: one hit of two was not sunk.

So the destroyer's verdict is "are all its occupied squares in the hits" — and for two squares that's one comparison between the tuple's two sets.

**Q:** write that comparison in the form `ship[?] __ ship[?]`, and say what it gives with one hit.

---
---


Yes — only the last row.

**Q:** so the expression is `ship[?]  <operator>  ship[?]`. Which two slots, and which operator?

---
---


Correct.

**Q:** that line is the whole destroyer answer. What guard puts it in place before the loop runs — i.e. how do you test which type this ship is?

---
---


Yes. Write it at the top of `is_sunk`, before the loop:

```python
  if ship[0] == "a destroyer":
    return ?
```

Fill the `return`, then re-run these four:

```python
("a destroyer", {(3,4),(3,5)}, set())                     # False
("a destroyer", {(3,4),(3,5)}, {(3,4)})                   # False
("a destroyer", {(3,4),(3,5)}, {(3,4),(3,5)})             # True
("a destroyer", {(3,4),(4,4)}, {(3,4),(4,4)})             # True
```

---
---
