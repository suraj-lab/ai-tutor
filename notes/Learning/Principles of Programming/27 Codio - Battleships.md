---
topic: Principles of Programming (BUCI063H7), Codio project — Battleships
lecture: "Variables, assignment, input and output (02), Conditions (03), Loops (04), Functions (05), Objects, methods and mutation (06), Lists and sets (07), Dictionaries, tuples and strings (08)"
---
# Codio: Battleships

**The problem:** implement a Battleship-like game with two ship types. Player 1 places ships on a 10×10 grid; Player 2 fires at squares until all ships are sunk. The file `battleships.py` has 9 function stubs to fill in. Prototype code exists in `prototype_battleships.py` (runs the example but scores poorly).

> [!tip] The one idea
> A ship is a **tuple** `(name, squares, hits)` — a set of occupied grid positions and a set of hit positions. A fleet is a **list** of these tuples. Every function boils down to: "which squares does this ship occupy?" and "has the sinking condition been met?"

*Project files:* `/home/suraj/Documents/Project 1/battleships.py` (stub) | `prototype_battleships.py` (reference) | `.guides/secure/Guide page 4` (specifications)

---

## Ship types and representation

There are exactly two ship types. Each is defined by its anchor position, which squares it occupies, and its sinking condition.

### Destroyer
- 2 squares long
- Anchor is at one end of the ship
- **Sunk when all its squares are hit**

### Battlecruiser
- 5 squares: a "long side" of 3 + two wings of 1 (like a T shape)
- Anchor is at the **middle of the long side**
- **Sunk when all squares of its long side are hit** (not when every square is hit!)

The anchor position matters for rotation. The guide has diagrams showing how each rotation moves the ship's squares relative to the anchor.

### Ship tuple format
```
("a destroyer", {(r,c), ...}, set())
("a battlecruiser", {(r,c), ...}, set())
```
- Index 0: type name (string) — used by `ship_type()`
- Index 1: set of occupied squares — all functions check this
- Index 2: set of hit squares — initially empty, grows as shots land

---

## Part 1 — `ship_type(ship)`

**Given:** a ship tuple `(name, squares, hits)`.
**Return:** the string from index 0.

> [!hint] Hint
> It's one line: return the first element of the tuple. The test cases pass the full tuple and expect the type name back. Why does the function exist if the name is already stored? (Hint: abstraction — someday you might derive the name differently.)

---

## Part 2 — `ship_from_input(type_inp, rotation_inp, anchor_inp)`

**Given:** player input strings
- `type_inp`: `"D"` or `"B"`
- `rotation_inp`: `"0"`, `"90"`, `"180"`, `"270"`
- `anchor_inp`: `"r c"` (e.g. `"9 0"`)

**Return:** a ship tuple `(name, squares_set, set())` with all occupied squares computed from the rotation and anchor.

### How rotation works (clockwise around anchor)

The guide has diagrams. The key insight:
- Rotation 0°: ship goes "right" for destroyer
- Rotation 90°: ship goes "down" for destroyer
- Rotation 180°: ship goes "left" for destroyer
- Rotation 270°: ship goes "up" for destroyer

For the battlecruiser, the anchor is at `(0, 1)` relative to its base shape. Each rotation rotates the whole T-shape around that anchor point.

**Test cases:**
```python
ship_from_input("D", "90", "9 0") == ("a destroyer", {(9,0), (10,0)}, set())
ship_from_input("B", "0", "2 2") == ("a battlecruiser", {(2,2), (1,2), (1,1), (3,2), (3,3)}, set())
```

> [!hint] Hint 1
> Build a helper or use conditionals: given type + rotation, compute the **relative offsets** from anchor to each square. Then add those offsets to the anchor coordinates.

> [!hint] Hint 2
> For the battlecruiser at 0°: the long side is vertical through the anchor, with wings sticking left and right at the top row of the T. The test case for `B "0" "2 2"` gives squares `{(2,2), (1,2), (1,1), (3,2), (3,3)}` — work out which is which relative to anchor `(2,2)`.

> [!hint] Hint 3
> Rotation of a point `(dx, dy)` by 90° clockwise around origin: `(-dy, dx)`. Apply this cumulatively.

---

## Part 3 — `ok_to_place_ship_at(ship, fleet)`

**Given:** a new ship tuple and the current fleet (list of already-placed ships).
**Return:** `True` if the ship can be placed, `False` otherwise.

### Rules (ALL must pass):
1. **Bounds check:** every square must be within rows 0-9 and columns 0-9
2. **No overlap:** no square of the new ship is already occupied by another ship
3. **No adjacency:** no square of the new ship touches any square of another ship vertically or horizontally (including diagonals? — check the guide diagrams)

> [!hint] Hint
> Three boolean conditions joined with `and`. For adjacency: for each square of the new ship, check if any square of any existing ship is at distance 1 in either row or column. What Python construct iterates over pairs of sets efficiently?

---

## Part 4 — `is_sunk(ship)`

**Given:** a ship tuple.
**Return:** `True` if the ship is sunk per its type's sinking condition, `False` otherwise.

- Destroyer: sunk when `len(hits) == len(squares)` (all squares hit)
- Battlecruiser: sunk when all long-side squares are hit (3 specific squares from the 5)

> [!hint] Hint 1
> How do you know which ship type this is? Use the function you just wrote.

> [!hint] Hint 2
> For battlecruiser, the sinking condition depends on WHICH 3 of the 5 squares are hit. Can you determine those from the set of occupied squares alone? (Think about what's special about the long side — it forms a straight line through the anchor.)

---

## Part 5 — `is_water(row, column, fleet)`

**Given:** a row and column, plus the fleet.
**Return:** `True` if this square is water (not occupied by any unsunk ship), `False` otherwise.

"Water" means:
- No ship occupies this square, **OR**
- All ships occupying this square are already sunk

> [!hint] Hint
> Loop over each ship in the fleet. Check if `(row, column)` is in the ship's occupied squares AND the ship is not sunk. If you find such a ship, return `False`. If the loop finishes without finding one, return `True`.

---

## Part 6 — `what_hit(row, column, fleet)`

**Given:** a row and column, plus the fleet.
**Return:** the type name (string) of the ship at that square, or `"None"` if water.

> [!hint] Hint
> Same loop as `is_water`. If you find `(row, column)` in a ship's squares AND that ship is not sunk, return `ship_type(ship)`. Otherwise return the string `"None"`. Note: return a string, not the Python value `None`.

---

## Part 7 — `what_sunk(row, column, fleet)`

**Given:** a row and column, plus the fleet.
**Return:** the type name of the ship that was sunk at this square, or `"None"` if no ship is sunk by this hit.

> [!hint] Hint
> Check every unsunk ship in the fleet: does it occupy `(row, column)` AND would hitting this square complete its sinking condition? If exactly one matches, return its type name. If none match, return `"None"`.

---

## Part 8 — `are_unsunk_left(fleet)`

**Given:** a fleet.
**Return:** `True` if at least one ship remains unsunk, `False` if all ships are sunk.

> [!hint] Hint
> Loop through the fleet and check each ship with `is_sunk()`. What's the shortest way to return whether ANY ship is NOT sunk? (Think about what Python returns for a condition applied to a collection.)

---

## Part 9 — `update_fleet(row, column, fleet)`

**Given:** a row, column, and fleet.
**Return:** a new fleet (list) with the hit recorded — add `(row, column)` to the appropriate ship's set of hits.

The returned fleet should have the same length as the input, but one ship tuple will now have an additional square in its hits set.

> [!hint] Hint
> Since tuples are immutable, you need to construct new tuples for ships whose hits changed. Loop through the fleet: if `(row, column)` is in a ship's squares, create a new tuple with updated hits. For all other ships, keep them as-is. Return the modified list.

---

## Part 10 — `main()`

**The game loop.** Two phases:
1. **Player 1:** place ships interactively (type → rotation → anchor coordinates). Re-prompt if placement is invalid. Accept `"Q"` to finish placing.
2. **Player 2:** fire at squares until all ships are sunk. Report water/hit/sink after each shot. Print "Game over!" when done.

### Player 1 phase (loop)
- Prompt for ship type (`D`, `B`, or `Q`)
- If `Q`, break the loop
- Prompt for rotation (`0, 90, 180, 270`)
- Prompt for anchor position (`r c`)
- Compute ship with `ship_from_input()`
- While NOT `ok_to_place_ship_at()`: re-prompt for anchor only
- If ok, add to fleet

### Player 2 phase (loop)
- Prompt for firing position (`r c`)
- Call `is_water()` — if true, print "Water!" and continue
- Call `what_hit()` — print "You hit a [type]!"
- Call `what_sunk()` — if not `"None"`, print "You sunk a [type]!"
- Update fleet with `update_fleet()`
- Check `are_unsunk_left()` — if false, print "Game over!" and exit

> [!hint] Hint 1
> The output format is exact. Match the prompt strings from the guide examples character-for-character. A mismatched space or capital letter will fail the scenario tests.

> [!hint] Hint 2
> Player 1 input: read type first, then rotation, then anchor. Re-prompt on anchor only when invalid — do NOT re-read type or rotation.

> [!hint] Hint 3
> The fleet variable persists across the entire game. Build it up in phase 1, modify it in phase 2 with `update_fleet()`.

> [!warning] ⚠️ Important
> Do NOT modify the line `if __name__ == "__main__": main()` at the bottom of the file. The test harness relies on this exact structure.

---

## Implementation order (recommended)

1. **`ship_type`** — 1 line, builds confidence
2. **`ship_from_input`** — hardest logic; get rotation right once, everything else flows from it
3. **`is_water`** and **`what_hit`** — similar loops, reinforce understanding of fleet iteration
4. **`ok_to_place_ship_at`** — combines bounds, overlap, adjacency checks
5. **`is_sunk`** — needs `ship_type`; battlecruiser sinking is the tricky bit
6. **`what_sunk`** — combination check (occupies square + would this hit sink it)
7. **`are_unsunk_left`** — one-liner if you think about it right
8. **`update_fleet`** — tuple immutability → new tuples
9. **`main`** — orchestration; output format is exact

---

## Practice: self-check questions

### Q1: Given `ship = ("a destroyer", {(3,4), (3,5)}, {(3,4)})`, what does `is_sunk(ship)` return? Why?
> [!success]- Answer
> `False` — the destroyer needs all squares hit (both `(3,4)` and `(3,5)`), but only one is in hits.

### Q2: Write the adjacency check for two squares `(r1,c1)` and `(r2,c2)`. When are they adjacent?
> [!success]- Answer
> They are adjacent if `abs(r1-r2) <= 1` AND `abs(c1-c2) <= 1` AND they are not the same square. That captures all 8 surrounding cells (horizontal, vertical, and diagonal).

### Q3: If `fleet = [("a destroyer", {(0,0), (0,1)}, set()), ("a destroyer", {(5,5), (5,6)}, set())]`, what does `are_unsunk_left(fleet)` return?
> [!success]- Answer
> `True` — both ships have empty hits sets, so at least one is unsunk.

### Q4: You have a battlecruiser with occupied squares `{(2,1), (1,0), (1,1), (3,1), (3,0)}` and hits `{(1,0), (1,1), (3,1)}`. Is it sunk? How do you know?
> [!success]- Answer
> The long side is the 3 squares forming a vertical line through the anchor: `(1,1)`, `(2,1)`, `(3,1)` (they share column 1 with consecutive rows). Only `(1,1)` and `(3,1)` are hit — `(2,1)` is not yet hit. So it's NOT sunk. Need `(2,1)` in hits too.

### Q5: What happens if `update_fleet(3, 4, fleet)` is called and no ship in the fleet occupies `(3, 4)`?
> [!success]- Answer
> The loop checks each ship; none has `(3,4)` in their occupied squares, so a new tuple is never constructed. The function returns the original list unchanged. This is correct — firing at water doesn't modify the fleet.

### Q6: In `main()`, Player 1 enters `"D"`, then `"90"`, then `"5 5"`. The ship occupies `{(5,5), (6,5)}`. Then they re-enter anchor as `"5 4"`. What does the ship tuple look like now?
> [!success]- Answer
> Rotation 90° of a destroyer with anchor at `(5,4)` means the second square is `(6,4)` (down from anchor). So the new tuple would be `("a destroyer", {(5,4), (6,4)}, set())`.

---

## Weak spots to watch for
- [ ] Rotation math — which direction each angle maps to
- [ ] Battlecruiser sinking condition (long side only, not all squares)
- [ ] Adjacency check: diagonal counts as adjacent?
- [ ] Tuple immutability in `update_fleet` — need new tuples, not `.add()` on existing hits set
- [ ] String `"None"` vs Python `None` in return values
