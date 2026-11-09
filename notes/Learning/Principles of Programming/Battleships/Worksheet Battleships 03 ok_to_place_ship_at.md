---
topic: "Battleships lesson 03: ok_to_place_ship_at"
source: "Guide page 1: Fleet; Guide page 3: placement contract"
lecture: "Revision: conditions (03), loops (04), lists and sets (07)"
---
# Lesson 03: `ok_to_place_ship_at(ship, fleet)`

[[Battleships lessons|Lesson map]] · Previous: [[Worksheet Battleships 02 ship_from_input]]

> [!question] The question
> Return `True` if the proposed ship can be placed in the ocean within the given fleet; return `False` otherwise.

**Your answer:** your own placement checker, returning a Boolean value.

> [!tip] Focus
> Test a proposed placement against each rule, without adding the ship to the fleet.

## How we will approach this

Build on your conditions, Boolean expressions, coordinate comparisons, sets and loops. Your progress records return placement as a weak point: use a concrete fleet to explain when a result is justified, rather than memorising where a return belongs.

Start with one pair of squares, then extend to the collection. Rejected placements are expected game results. Distinguish them from programming mistakes instead of adding an error wrapper.

## Part 1: apply the rules on paper

Guide page 1 requires all squares within rows and columns 0–9, no overlap, and no horizontal or vertical contact between different ships. Diagonal contact is allowed.

An existing destroyer occupies `{(4, 4), (4, 5)}`. Each row below is a separate proposed destroyer; the fleet does not accumulate proposals.

1. Predict whether each placement is valid and name the rule you used.

| Proposed squares | Valid? | Reason |
|---|---|---|
| `{(4, 5), (4, 6)}` | ? | ? |
| `{(5, 4), (6, 4)}` | ? | ? |
| `{(5, 6), (5, 7)}` | ? | ? |
| `{(9, 0), (10, 0)}` | ? | ? |

2. For squares `(4, 4)` and `(4, 5)`, what stays the same and what changes? Compare with `(4, 4)` and `(5, 5)`. ?
3. With an empty fleet, which rules still need checking? ?

## Part 2: make the reasoning cover every square

4. Could checking just two squares prove that a five-square battlecruiser fits? Draw a counterexample. ?
5. A placement fails against the third ship in a fleet. What would go wrong if you returned `True` after checking only the first ship? ?

> [!hint]- If the loops feel tangled
> Start with one proposed square and one existing square. Decide their relationship on paper. Then ask what must change when you have a set of squares and a list of ships to inspect.

## Part 3: implement and check

6. Inspect the prototype's placement checker. Find an assumption about ship size that you would need to remove. ?
7. Write your own checker. Use only conditions and loops you understand. Your plain-language plan: ?
8. Test the table, an empty fleet, and a battlecruiser whose problem square is not among the first two you inspect. Record expected and actual results. ?

> [!warning] Common slips
> The anchor being inside the board does not prove that the entire ship fits. Do not reject diagonal-only contact. Avoid treating arbitrary set iteration order as part of the ship's geometry.

## Session record

- Counterexample I drew: ?
- Test results: ?
- Uncertainty: ?

## Next

[[Worksheet Battleships 04 is_sunk]]
