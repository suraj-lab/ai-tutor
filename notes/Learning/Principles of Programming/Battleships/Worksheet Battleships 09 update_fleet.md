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
| Type | `"a destroyer"` | `"a destroyer"` |
| Occupied squares | `{(3,4), (3,5)}` — unchanged | `{(7,1), (7,2)}` — unchanged |
| Hits | `{(3,4), (3,5)}` — grew by one | `set()` — unchanged |

2. Starting from that result, fire at `(3, 5)` again. What should change? Nothing. `(3,5)` is already in the hits set, and adding it again leaves the set identical. The ship also stays in the fleet — the guide's test 1 keeps an already-sunk destroyer in the expected list. Being sunk is recorded in the hits set; no ship is ever removed.
3. Starting from the original fleet, fire at `(0, 0)`. What should change? Nothing — but it still **returns the fleet** (2 ships, same squares, same hits). "Nothing changed" is not "returns nothing": `main()` will do `fleet = update_fleet(...)` on every shot, so `None` there would wipe the fleet.

## Part 2: reason about mutation

4. The ship is a tuple containing sets. Which objects can change in place, and which cannot? Sketch the nested containers if needed. The **sets** change in place, with `.add(...)` — the same call used in `ship_from_input`. The **tuple** cannot: `ship[0] = ...` raises `TypeError`. But a set inside a tuple is still reachable through the tuple and still mutable, so `ship[2].add((3,6))` works.
5. Must the returned list contain newly constructed tuples, or can a tuple's contained set change? Separate the required final data from your implementation choice. The guide asks only for the fleet **state**, so both are legal. Mutation is the honest choice here: recording the shot is the function's job (unlike `what_sunk`, which only predicted and so had to leave the caller's set alone).

Revision: [[06 Objects, methods and mutation]], [[25 Aliasing, copy and deep copy]]. Lecture example: mutable contents inside a tuple, 00:21:11; set `add`, 00:26:09. The guide requires the returned fleet state, not a particular copying strategy.

> [!hint]- If tuple immutability seems to forbid the update
> Distinguish replacing a tuple element from changing an object that the element refers to. Consult the lecture's tuple containing a list before choosing your approach.

## Part 3: implement and check

6. Inspect the prototype. Which ship squares can its search examine? Design a five-square case that challenges it. It converts each ship's squares to a list and compares only `ship_squares[0]` and `ship_squares[1]` — the first two squares in set order, which is arbitrary. A five-square battlecruiser breaks it: a shot at its third, fourth or fifth square is never recorded. It also has no `is_sunk` guard, so it records hits on already-sunk ships.
7. Write your update. Explain how the intended result treats a shot at an untouched square of an already sunk battlecruiser. Does the game's water rule allow a fresh hit there? No. Rule 3 of the water rule says a sunk ship's squares are water, so the shot changes nothing and the fleet comes back untouched. That is what the `not is_sunk(ship)` part of the guard is for.
8. Test a fresh hit, repeated hit, empty-square shot and sunk-ship shot. Run a sequence that sinks a battlecruiser. Check that the fleet retains its ships, type names and occupied squares. Expected versus actual: 8/8 — the guide's three published sequences, a water shot, a repeated shot (hits stayed `{(3,4),(3,5)}`, not doubled), a sunk battlecruiser's untouched wing (no hit recorded), the second ship untouched, and the ship count kept.

> [!warning] Common slips
> A mutating method may return `None`; do not assume its result is the updated container. If you mutate your input during testing, build a fresh starting fleet for each independent case.

## Session record

- Objects I chose to change: the ship's slot-2 hits set, in place, with `.add()`. The ship tuples and the fleet list are kept as they are; `return fleet` hands back the same list.
- Test results: 8/8.
- Uncertainty: asked how the structure worked before writing, so the list/tuple/set boxes and a two-blank skeleton were given. A (the guard) was right on the first attempt; B (`ship[2].add((row, column))`) was left as a placeholder and was given directly.

## Next

[[Worksheet Battleships 10 main]]

## The code
```python
def update_fleet(row, column, fleet):
  for ship in fleet:
    if (row, column) in ship[1] and (row, column) not in ship[2] and not is_sunk(ship):
      ship[2].add((row, column))
  return fleet
```
