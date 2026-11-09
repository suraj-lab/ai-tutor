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
| `(0, 0)` | ? | ? |
| `(3, 4)` | ? | ? |
| `(3, 5)` | ? | ? |

2. Now suppose both destroyer squares are in its hits set. What should a shot at `(3, 5)` report? ?
3. A battlecruiser has sunk, but one wing square has never been hit. What should firing there report? Explain from the guide. ?

## Part 2: consider the whole fleet

4. How could you reuse your completed `is_sunk` rather than rewriting its rules here? ?
5. A shot misses the first ship but targets the second. Why is checking one ship not enough? ?

> [!hint]- If you keep missing one kind of water
> For one ship, ask three separate questions on paper: does it occupy the square, has this square been hit, and has the ship sunk? Fill in the examples above before combining conditions in code.

## Part 3: implement and check

6. Inspect the prototype. Which parts assume a two-square ship? Describe a battlecruiser example that challenges that assumption. ?
7. Write the function. Before running it, predict its result for an empty fleet. Prediction and reason: ?
8. Test every water situation and a fresh hit, including a hit on a ship later in the fleet. Record expected and actual values. ?

> [!warning] Common slips
> “Occupied” and “a new hit” are different questions. Repeated shots count as water before the ship sinks as well as afterward. This query should not record a hit.

## Session record

- Rule I initially overlooked: ?
- Test results: ?
- Uncertainty: ?

## Next

[[Worksheet Battleships 06 what_hit]]
