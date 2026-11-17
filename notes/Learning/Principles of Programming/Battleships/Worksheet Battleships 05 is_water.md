---
topic: "Battleships lesson 05: is_water"
source: "Guide page 1: Firing at fleet; Guide pages 3–4: is_water"
lecture: "Revision: conditions (03), loops (04), lists and sets (07)"
---
# Lesson 05: `is_water(row, column, fleet)`

[[Battleships lessons|Lesson map]] · Previous: [[Worksheet Battleships 04 is_sunk]]

> [!question] The question
> Return `True` if firing at the given square results in water, and `False` otherwise.

**Your answer:** a Boolean query about a proposed shot.

> [!tip] Focus
> The game uses “water” for some occupied squares too. Read its definition before designing a check.

## How we will approach this

Use your earlier conditions, membership, loops and function calls. Trace one supplied coordinate against an unchanged fleet, keeping “the game calls this water” separate from “no square is occupied”.

Your loop/return difficulty matters here: a decision about the first ship is not automatically a decision about the fleet. Begin with the concrete table, then explain a second-ship example before writing the search.

## Part 1: predict a shot

Guide page 1 counts three situations as water: no ship occupies the square, the square was already fired at, or the square belongs to a ship that has already sunk.

```python
fleet = [("a destroyer", {(3, 4), (3, 5)}, {(3, 4)})]
```

1. Predict each independent call using this unchanged fleet.

| Shot | Water? | Reason |
|---|---|---|
| `(0, 0)` | True | rule 1: no ship occupies it |
| `(3, 4)` | True | rule 2: already in the destroyer's hits |
| `(3, 5)` | **False** | occupied, alive, no hit yet — a fresh hit |

2. Now suppose both destroyer squares are in its hits set. What should a shot at `(3, 5)` report? **Water, rules 2 and 3 at once** — it was fired at, and the ship has sunk. Either reason alone is enough.
3. A battlecruiser has sunk, but one wing square has never been hit. What should firing there report? Explain from the guide. **Water, rule 3 only.** Rule 1 does not apply: the square *is* occupied. "Occupied" and "sunk" are separate questions.

## Part 2: consider the whole fleet

4. How could you reuse your completed `is_sunk` rather than rewriting its rules here? Call `is_sunk(ship)` per ship instead of re-deriving the long side. The other two facts: occupies it = `(row, column) in ship[1]`, already fired at = `(row, column) in ship[2]`.
5. A shot misses the first ship but targets the second. Why is checking one ship not enough? The function returns one answer for the whole fleet, so "not this ship" must not end the search — a later ship may hold the square.

> [!hint]- If you keep missing one kind of water
> For one ship, ask three separate questions on paper: does it occupy the square, has this square been hit, and has the ship sunk? Fill in the examples above before combining conditions in code.

## Part 3: implement and check

6. Inspect the prototype. Which parts assume a two-square ship? Describe a battlecruiser example that challenges that assumption. It unpacks `ship_squares[0]` and `ship_squares[1]` and compares only those two, so a battlecruiser's other three squares are never examined — firing at one of them reports water while the ship is alive.
7. Write the function. Before running it, predict its result for an empty fleet. Prediction and reason: **True** — the loop body never runs, so nothing returns `False` and control falls through to the final `return True`.
8. Test every water situation and a fresh hit, including a hit on a ship later in the fleet. Record expected and actual values. **14/14.**

   | case | expected | actual |
   |---|---|---|
   | empty fleet | True | True |
   | no ship there (rule 1) | True | True |
   | already hit (rule 2) | True | True |
   | fresh hit on a live ship | False | False |
   | hit square of a sunk ship (2+3) | True | True |
   | untouched square of a sunk ship (3) | True | True |
   | unhit wing of a sunk battlecruiser | True | True |
   | unhit wing of a sunk battlecruiser, rotated | True | True |
   | shot on the second ship of the fleet | False | False |
   | square occupied by no ship, two-ship fleet | True | True |

> [!warning] Common slips
> “Occupied” and “a new hit” are different questions. Repeated shots count as water before the ship sinks as well as afterward. This query should not record a hit.

## Session record

- Rule I initially overlooked: **rule 3**, a sunk ship's squares are water even where they were never hit — and its mirror, that an *occupied* square is not automatically water (a fresh hit is not water).
- Test results: 14/14, including both ship types, a rotated battlecruiser and a hit on the second ship of a two-ship fleet.
- Uncertainty: the "keep looking vs. return now" decision needed the three-question table before it landed; the empty-fleet case was answered by rule list rather than by the loop never running.

## The code

```python
def is_water(row, column, fleet):
  for ship in fleet:
    if (row, column) in ship[1] and (row, column) not in ship[2] and not is_sunk(ship):
      return False
  return True
```

One condition, the table's only `False` row: occupied, not yet hit, ship alive. Everything else keeps the loop moving; reaching the end means water.

## Next

[[Worksheet Battleships 06 what_hit]]
