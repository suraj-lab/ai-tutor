---
topic: "Battleships lesson 07: what_sunk"
source: "Guide pages 1 and 3; Guide page 4: what_sunk examples"
lecture: "Revision: functions (05), mutation (06), lists and sets (07)"
---
# Lesson 07: `what_sunk(row, column, fleet)`

[[Battleships lessons|Lesson map]] · Previous: [[Worksheet Battleships 06 what_hit]]

> [!question] The question
> Return a tuple representing the ship that **will be sunk** by fire at the given square; return `None` if no ship will sink as a result of that fire.

**Your answer:** a prediction about the shot, using the fleet before recording it.

> [!tip] Focus
> Compare a ship's state now with its state if this proposed shot lands.

## How we will approach this

Use the caller/result model from functions and the shared-object boxes from your memory work. The important distinction is the existing state versus an imagined state after the proposed shot.

If this is confusing, draw two states instead of restating the same rule. Keep the promised result, the sinking condition and any mutation as separate questions. We will join them only after each part makes sense.

## Part 1: before and after on paper

```python
fleet = [("a destroyer", {(3, 4), (3, 5)}, {(3, 4)})]
```

1. For a proposed shot at `(3, 5)`, fill in the table without changing the fleet.

| State | Hits | Sunk? |
|---|---|---|
| Before proposed shot | ? | ? |
| If proposed shot is recorded | ? | ? |

2. What should `what_sunk(3, 5, fleet)` return? Should the tuple describe the existing ship or a replacement with the new hit? Check Guide page 4's first example. ?
3. For a shot at `(3, 4)` instead, should this function predict a new sinking? Why? ?

## Part 2: separate a hit from a sink

4. Start with a destroyer that has no hits. Can a new hit occur without a sinking? Predict `what_hit` and `what_sunk` separately. ?
5. Draw a battlecruiser with two long-side squares hit. Compare a shot at the remaining long-side square with a shot at a wing. ?

> [!hint]- If the time order is confusing
> Draw two copies of the hits set: “now” and “if fired”. Use your existing hit and sinking rules to reason about the difference. Do not alter the real fleet just to answer a prediction.

## Part 3: implement and check

6. Read the prototype. Is “one previous hit” a sufficient way to detect sinking for both ship types? Find a counterexample. ?
7. Explain how you will evaluate the hypothetical state without accidentally recording a hit in the caller's fleet. Then implement your function. Plan: ?
8. Test a sinking shot, a non-sinking hit, water, a repeated shot and a shot at an already sunk ship. Check that calling your prediction twice does not change the fleet. Results: ?

> [!warning] Common slips
> Return a ship tuple or `None`, not a Boolean or a name. “Is sunk now” and “will sink because of this shot” ask different questions. Shared mutable sets can make a hypothetical update leak into the real state.

## Session record

- Before/after explanation: ?
- Test results: ?
- Uncertainty: ?

## Next

[[Worksheet Battleships 08 are_unsunk_left]]
