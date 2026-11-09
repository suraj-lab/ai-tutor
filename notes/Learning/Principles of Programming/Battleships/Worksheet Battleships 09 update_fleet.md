---
topic: "Battleships lesson 09: update_fleet"
source: "Guide page 1: Firing at fleet; Guide pages 3–4: update_fleet"
lecture: "Dictionaries, tuples and strings 00:21:11; Lists and sets 00:26:09"
---
# Lesson 09: `update_fleet(row, column, fleet)`

[[Battleships lessons|Lesson map]] · Previous: [[Worksheet Battleships 08 are_unsunk_left]]

> [!question] The question
> Return a list of ships representing the fleet after a fire at the given square.

**Your answer:** your own state update, consistent with the game's water/hit/sink rules.

> [!tip] Focus
> Identify which stored information the shot can change, and which information must remain intact.

## How we will approach this

Your collections, mutation, aliasing and function-call work are the foundation. Draw the fleet list, each tuple, and its contained hits set as separate boxes before choosing what to change.

Separate changing a shared object from rebinding a local name, and separate a method's result from the fleet this function must return. We will not assume every tuple must be rebuilt or teach copying beyond what your actual writes require.

## Part 1: predict the changed data

```python
fleet = [
    ("a destroyer", {(3, 4), (3, 5)}, {(3, 4)}),
    ("a destroyer", {(7, 1), (7, 2)}, set())
]
```

1. For a shot at `(3, 5)`, fill in the expected returned fleet's parts.

| Part | First ship after shot | Second ship after shot |
|---|---|---|
| Type | ? | ? |
| Occupied squares | ? | ? |
| Hits | ? | ? |

2. Starting from that result, fire at `(3, 5)` again. What should change? ?
3. Starting from the original fleet, fire at `(0, 0)`. What should change? ?

## Part 2: reason about mutation

4. The ship is a tuple containing sets. Which objects can change in place, and which cannot? Sketch the nested containers if needed. ?
5. Must the returned list contain newly constructed tuples, or can a tuple's contained set change? Separate the required final data from your implementation choice. ?

Revision: [[06 Objects, methods and mutation]], [[25 Aliasing, copy and deep copy]]. Lecture example: mutable contents inside a tuple, 00:21:11; set `add`, 00:26:09. The guide requires the returned fleet state, not a particular copying strategy.

> [!hint]- If tuple immutability seems to forbid the update
> Distinguish replacing a tuple element from changing an object that the element refers to. Consult the lecture's tuple containing a list before choosing your approach.

## Part 3: implement and check

6. Inspect the prototype. Which ship squares can its search examine? Design a five-square case that challenges it. ?
7. Write your update. Explain how the intended result treats a shot at an untouched square of an already sunk battlecruiser. Does the game's water rule allow a fresh hit there? ?
8. Test a fresh hit, repeated hit, empty-square shot and sunk-ship shot. Run a sequence that sinks a battlecruiser. Check that the fleet retains its ships, type names and occupied squares. Expected versus actual: ?

> [!warning] Common slips
> A mutating method may return `None`; do not assume its result is the updated container. If you mutate your input during testing, build a fresh starting fleet for each independent case.

## Session record

- Objects I chose to change: ?
- Test results: ?
- Uncertainty: ?

## Next

[[Worksheet Battleships 10 main]]
