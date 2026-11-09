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

1. Is the destroyer above sunk? Explain using the occupied squares and the hits. ?
2. Draw the battlecruiser and identify its long side. Which coordinates belong to it? ?
3. Consider these alternative hits for that battlecruiser. Predict each result before running anything.

| Hits | Sunk? | Reason |
|---|---|---|
| `{(3, 4), (4, 4), (5, 4)}` | ? | ? |
| `{(3, 3), (4, 4), (5, 5)}` | ? | ? |
| `set()` | ? | ? |

## Part 2: recover geometry from stored data

4. Does the ship tuple store its rotation or anchor separately? What geometric information can you recover from the occupied coordinates? ?
5. Draw the same battlecruiser rotated 90°. How could your check recognise its long side without assuming it is vertical? ?

> [!hint]- If you can see the line but cannot describe it
> Compare the row numbers along the long side, then the column numbers. Do the same for the rotated drawing. Look for what the three long-side squares share.

## Part 3: implement and check

6. Inspect the prototype's `is_sunk`. Find a ship state that distinguishes the prototype's condition from the guide's rule. ?
7. Explain your check in words for each ship type, then write it. Plan: ?
8. Check destroyers with zero, one and two hits; then battlecruisers at all four rotations. Include two three-hit patterns with different sinking outcomes. Expected versus actual: ?

> [!warning] Common slips
> Counting hits alone does not identify which battlecruiser squares were hit. Check both long-side orientations; do not rely on the order in which a set gives you coordinates.

## Session record

- Long-side reasoning: ?
- Test results: ?
- Uncertainty: ?

## Next

[[Worksheet Battleships 05 is_water]]
