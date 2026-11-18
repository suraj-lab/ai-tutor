---
topic: "Battleships lesson 10: main"
source: "Guide page 2: Requirements; Guide page 5: Scenarios"
lecture: "Revision: input/output (02), conditions (03), loops (04), functions (05)"
---
# Lesson 10: `main()`

[[Battleships lessons|Lesson map]] · Previous: [[Worksheet Battleships 09 update_fleet]]

> [!question] The question
> Let Player 1 place a fleet, then let Player 2 fire until all ships have sunk. Follow the prompts and messages on Guide page 2, including placement retries and the final `Game over!`.

**Your answer:** a game you assemble from your own completed functions.

> [!tip] Focus
> Trace who needs which information at each moment. Reuse the functions whose behaviour you have checked.

## How we will approach this

Draw on input/output, conditions, loops, functions, collections and state changes. Use formatting tools only where they help express the exact required messages. Start with one shot and a before/after trace, then connect the larger loops.

The available lectures are a set of tools, not a checklist of features to add. No save/load, random placement, blanket exception handling or annotation redesign is required. Use the simplest familiar method that satisfies the guide and that you can explain.

## Part 1: draw the interaction

1. Sketch the two player phases. Mark what starts and ends each phase. ?
2. Player 1 supplies a type, rotation and an invalid anchor, then another invalid anchor. Which questions should the program repeat, and which answers should it retain? ?
3. How many ships can Player 1 place? What determines when Player 2 stops firing? Find any fixed limits in the prototype and compare them with the requirements. ?

## Part 2: trace one shot before coding

Use a destroyer occupying `(3, 4)` and `(3, 5)`, with only `(3, 4)` already hit. Player 2 now fires at `(3, 5)`.

4. Complete this trace in your own order. Do not update the stored fleet until you have reasoned about which questions need its previous state.

| Question or event | Value / message | Fleet state needed: before or after shot? |
|---|---|---|
| Does this count as water? | ? | ? |
| Which ship does it hit? | ? | ? |
| Will the shot sink it? | ? | ? |
| Record the shot | ? | ? |
| Do any ships remain unsunk? | ? | ? |

5. Which messages should the player see for this sinking shot? What happens on a repeated shot instead? Use the exact text from the guide. ?

> [!hint]- If the calls seem interchangeable
> Ask whether a repeated shot and a new shot look different after you have already stored the new hit. Then revisit which decisions need the old hits set.

## Part 3: assemble and verify

6. Outline your loops in plain words, including repeated invalid placements and termination. Then write `main` using your checked functions. Plan: ?
7. Reproduce Guide page 2's full example, then the scenarios on Guide page 5. Compare the prompt order, retry behaviour, hit/sink messages and termination, not just the last line. First mismatch: ?
8. Design one run beyond the prototype's two ships and six shots. Include repeated shots, more than one rejected placement and both ship types. Write the expected interaction before running it. ?

> [!warning] Common slips
> A sinking shot produces both a hit message and a sink message. Copy prompt wording from the guide rather than inventing alternatives. Keep interactive code inside functions and leave the provided bottom-of-file main guard unchanged.

Syntactically invalid user input is outside the project's requirements. Concentrate on valid inputs that propose invalid ship placements, since those retries are required.

## Session record

- Scenario checked: ?
- Expected versus actual: ?
- Remaining failures: ?

## Next

Return to [[Battleships lessons]]. Review only the functions implicated by a failing scenario. Keep unverified behaviour marked as unverified; passing the example alone does not prove the full game.


**Open `Worksheet Battleships 10 main` in Obsidian.** Last one. Guide page 2 has the exact wording, and the example run confirms one thing you'll want: after sinking the first destroyer at `(4,3)`, firing at `(4,3)` again prints `Water!` — your `is_water` rule 3 already does that.

Before writing anything, the trace. One destroyer, `(3,4)` already hit:

```
fleet = [("a destroyer", {(3, 4), (3, 5)}, {(3, 4)})]
Player 2 fires at (3, 5)
```

Question 4 — five steps. For each, say what it returns/prints **and** whether it needs the fleet before or after the shot is recorded:

| Question or event | Value / message | Fleet state: before or after? |
|---|---|---|
| Does this count as water? | ? | ? |
| Which ship does it hit? | ? | ? |
| Will the shot sink it? | ? | ? |
| Record the shot | ? | ? |
| Any ships unsunk? | ? | ? |

---
---

## Where we stopped (18/11)
Session ended on question 4 of the Part 2 trace. Next: fill the five-row before/after table, then assemble `main` from the checked functions. `what_sunk` (12/12), `are_unsunk_left` (9/9) and `update_fleet` (8/8) are done.
