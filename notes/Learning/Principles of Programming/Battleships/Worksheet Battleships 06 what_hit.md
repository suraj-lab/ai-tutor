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

| Shot | Predicted result |
|---|---|
| `(3, 5)` | ? |
| `(3, 4)` | ? |
| `(7, 2)` | ? |
| `(0, 0)` | ? |

2. Why would returning only `"a destroyer"` fail to meet this contract? ?
3. What is the difference between Python's `None` and the string `"None"`? ?

## Part 2: relate it to earlier work

4. Which of your earlier functions can tell you whether a proposed shot counts as water? How does that decision constrain this function's result? ?
5. The selected ship may be anywhere in the fleet. What would an early “not found” return inside your loop risk missing? ?

> [!hint]- If you are unsure what to return
> Imagine the caller needs both the hit ship's type and its current hits set. Compare the information in a ship tuple with the information in its type string.

## Part 3: implement and check

6. Read the prototype's `what_hit`. Design a test involving a sunk battlecruiser's untouched square. What result does the guide require? ?
7. Write your implementation. Describe how it distinguishes a new hit from a repeated shot. ?
8. Test the table and a battlecruiser case. Confirm both the returned value and its type, and check that merely asking has not recorded the shot. Results: ?

> [!warning] Common slips
> `ship_type` and `what_hit` have different return contracts. A ship occupying a square is not enough to prove that firing there produces a new hit.

## Session record

- Return value reasoning: ?
- Test results: ?
- Uncertainty: ?

## Next

[[Worksheet Battleships 07 what_sunk]]
