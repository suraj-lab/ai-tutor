---
topic: "Battleships lesson 06: what_hit"
source: "Guide page 1: Firing at fleet; Guide pages 3–4: what_hit"
lecture: "Revision: functions (05), lists and sets (07), tuples (08)"
---
# Lesson 06: `what_hit(row, column, fleet)`

[[Battleships lessons|Lesson map]] · Previous: [[Worksheet Battleships 05 is_water]]

> [!question] The question
> Return a tuple representing the ship hit by fire at the given square; return `None` if that fire produces no hit.

**Your answer:** a ship-finding function with the return type the guide requires.

> [!tip] Focus
> Once you know whether a shot is a new hit, identify which ship it hits.

## How we will approach this

Build on function inputs and returns, lists, tuples and sets. In a call diagram, label the returned object as a ship tuple or `None`, not a name string. Compare that promise with your completed `ship_type`.

Before a test, write the supplied fleet and predicted returned object. Afterward compare the actual result and its type. Use a fresh case to check your reasoning, not just a repetition of the worked example.

## Part 1: identify the requested result

```python
fleet = [
    ("a destroyer", {(3, 4), (3, 5)}, {(3, 4)}),
    ("a destroyer", {(7, 1), (7, 2)}, set())
]
```

1. What should each independent call return? Write the full value, not just “hit” or “miss”.

| Shot     | Predicted result |
| -------- | ---------------- |
| `(3, 5)` | `("a destroyer", {(3,4),(3,5)}, {(3,4)})` — the ship tuple, unchanged |
| `(3, 4)` | `None` — already in its hits |
| `(7, 2)` | `("a destroyer", {(7,1),(7,2)}, set())` |
| `(0, 0)` | `None` — no ship occupies it |

2. Why would returning only `"a destroyer"` fail to meet this contract? Two ships can be the same type, so the string identifies nothing; and the caller needs the hits set to go on and test `is_sunk`.
3. What is the difference between Python's `None` and the string `"None"`? `None` is Python's "no value" object, type `NoneType`, and `x is None` is true for it. `"None"` is a four-character string that is truthy and is not `None` — the guide explicitly requires `None`.

## Part 2: relate it to earlier work

4. Which of your earlier functions can tell you whether a proposed shot counts as water? How does that decision constrain this function's result? `is_water`. Water → `None`; not water → the shot is a fresh hit on exactly one ship, which is the object to return. Both functions use the same three conditions, so their answers cannot disagree.
5. The selected ship may be anywhere in the fleet. What would an early “not found” return inside your loop risk missing? A ship later in the list could hold the square; returning `None` on the first ship that isn't it would miss that.

> [!hint]- If you are unsure what to return
> Imagine the caller needs both the hit ship's type and its current hits set. Compare the information in a ship tuple with the information in its type string.

## Part 3: implement and check

6. Read the prototype's `what_hit`. Design a test involving a sunk battlecruiser's untouched square. What result does the guide require? The prototype unpacks `ship_squares[0]` and `ship_squares[1]`, so it can only ever recognise two of a battlecruiser's five squares; and it infers "already hit" from the size of the hits set. Sunk battlecruiser `{(4,3),(4,4),(4,5),(3,5),(5,3)}` with hits `{(4,3),(4,4),(4,5)}`, shot at the untouched wing `(5,3)`: the guide requires `None` (water), and the prototype cannot even find the square.
7. Write your implementation. Describe how it distinguishes a new hit from a repeated shot. Same condition as `is_water`: occupied, not in `ship[2]`, not `is_sunk(ship)`. In its hits → repeated shot, skipped; sunk → skipped.
8. Test the table and a battlecruiser case. Confirm both the returned value and its type, and check that merely asking has not recorded the shot. Results: **12/12**; returned types `tuple` / `NoneType`; the returned ship's hits set is unchanged, since `what_hit` only reads.

> [!warning] Common slips
> `ship_type` and `what_hit` have different return contracts. A ship occupying a square is not enough to prove that firing there produces a new hit.

## Session record

- Return value reasoning: `what_hit` is `is_water` with "fresh hit → `return ship`" instead of "fresh hit → `return False`", and `None` in place of `True` after the loop. The condition is copied, not re-derived.
- Test results: 12/12, including a wing hit on a live battlecruiser, an untouched wing of a sunk one, an empty fleet, and a hit on the second ship of the fleet.
- Uncertainty: the input shape (`row`, `column` as two ints) had to be restated; the first table answered "hit/miss" instead of the returned object.

## The code

```python
def what_hit(row, column, fleet):
  for ship in fleet:
    if (row, column) in ship[1] and (row, column) not in ship[2] and not is_sunk(ship):
      return ship
  return None
```

## Next

[[Worksheet Battleships 07 what_sunk]]
