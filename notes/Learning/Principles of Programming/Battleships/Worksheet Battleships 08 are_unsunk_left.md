---
topic: "Battleships lesson 08: are_unsunk_left"
source: "Guide page 3: are_unsunk_left; Guide page 4: examples"
lecture: "Revision: loops (04), functions (05), lists (07)"
---
# Lesson 08: `are_unsunk_left(fleet)`

[[Battleships lessons|Lesson map]] · Previous: [[Worksheet Battleships 07 what_sunk]]

> [!question] The question
> Return `True` if the fleet contains any unsunk ships, and `False` otherwise.

**Your answer:** a fleet-wide Boolean check using your ship-level reasoning.

> [!tip] Focus
> Finding one surviving ship and proving that none survive require different amounts of searching.

## How we will approach this

Revisit your recorded return-placement difficulty through a concrete example, not another definition of `def`. Use the “sunk, unsunk” row to explain what is known after inspecting the first ship.

Draw on your loops, Boolean reasoning and completed single-ship query. Familiar `for`, `if` and `return` are enough; an unfamiliar one-line shortcut would not address the learning goal.

## Part 1: predict across a collection

Here “sunk” and “unsunk” describe the results of calling your `is_sunk` on each ship. Each row is a separate fleet.

1. Fill in the result and your reason.

| Ship states in fleet order | Result | Reason |
|---|---|---|
| Unsunk | ? | ? |
| Sunk, unsunk | ? | ? |
| Sunk, sunk, unsunk | ? | ? |
| Sunk, sunk | ? | ? |
| Empty fleet | ? | ? |

2. At what point can you be certain the answer is `True`? ?
3. At what point can you be certain the answer is `False`? ?

## Part 2: plan the search

4. What function already knows whether one ship is sunk? Why reuse it here? ?
5. Would rearranging the fleet change the correct result? What would such a change reveal about your code? ?

> [!hint]- If you return too soon
> Trace the row “sunk, unsunk” one ship at a time. After the first ship, write down what you know and what you have not checked yet.

## Part 3: implement and check

6. Inspect the prototype. What does it assume about the fleet's size? Give one input that breaks that assumption. ?
7. Write your own implementation using familiar loops and conditions. Your reason for where you place each return: ?
8. Turn the table into concrete fleets and test them. Include a sunk battlecruiser with untouched wing squares. Record expected and actual values. ?

> [!warning] Common slips
> Do not assume exactly two ships or confuse “any unsunk” with “all unsunk”. You do not need new Python constructs to solve this.

## Session record

- Return placement explanation: ?
- Test results: ?
- Uncertainty: ?

## Next

[[Worksheet Battleships 09 update_fleet]]
