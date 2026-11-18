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


Pushed. Good place to stop.

**Tonight's passes:** `what_sunk` 12/12, `are_unsunk_left` 9/9, `update_fleet` 8/8 — three functions in one session. Only `main()` is left.

**Where we stopped:** `Worksheet Battleships 10 main`, question 4 — the five-row trace table (water? / which ship? / will it sink? / record / any unsunk, and which steps need the fleet *before* the shot). Starting there is what fixes the one ordering rule in `main`: `what_sunk` must be called before `update_fleet`, or the shot you just recorded makes every sink prediction read `None`.

**Written up:** worksheets 07, 08 and 09 have their tables filled, the code, and a session record — including the two inversions on `are_unsunk_left` (6/9, then 5/9, then 9/9), since that's the return-placement pattern that keeps biting. `00 Progress.md` has a new "Next session" line, and worksheet 10 has a "Where we stopped" note.

**Two things I left alone:** `Worksheet Battleships 04 is_sunk.md` was already modified before this session started (not by me), so it isn't in the commit. The untracked files in `lectures/` and the new lecture notes 31–35 aren't mine either.

Not checked: Guide page 5's scenario list — I read page 2's full example only, so `main` has no test harness yet (one gets built next session). Risk: the exact `main` prompt strings live only in the guide, so they're copied from there rather than guessed.

---
---


Good — send them whenever, here in chat or dropped into `Worksheet Battleships 10 main`. Nothing to do tonight.

For tomorrow, that's exactly the right input shape: `main()` is the one function whose spec is *stdout text*, so the harness will be a stdin→stdout diff per scenario rather than assertions on return values. Plan:

- each scenario is a list of input lines plus the expected output block
- run `python3 battleships.py` with those lines fed to stdin, capture stdout
- diff, ignoring trailing blank lines and trailing spaces only — wording, punctuation and `!` stays strict

Two things worth flagging:

- The guide's example run ends with `Game over!` printed **after** the final sink message, so termination has to be checked at the top of the firing loop, the way the prototype does it — that's a case the scenarios will catch if I get it wrong.
- If your scenarios are Guide page 5's, tell me whether they include a place where Player 1 enters `Q` straight away (an empty fleet). That one is ambiguous in the requirements and I'd rather not invent behaviour.

Not done: no harness exists for `main` yet, and nothing is prepared in the repo tonight. Risk: if the scenarios live only in chat, they're not in git for the next machine — worth pasting them into worksheet 10 so they survive.

---
---

## Check 1 — expected output (Codio, `LAST RUN 18/11/2026 23:30:02`)

Check 1 currently fails because `main()` is still the prototype stub, so the program prints nothing.

Placement in this run: `D 90 "9 0"` is rejected → `(9,0),(10,0)` leaves the ocean; then `4 3` → `{(4,3),(5,3)}`. `D 0 "5 4"` is rejected → `{(5,4),(5,5)}` touches the first ship at `(5,3)`; then `7 7` → `{(7,7),(7,8)}`. Firing `4 3` twice: the second one is `Water!`, because a sunk ship's squares are water.

```text
Your turn Player 1. When entering a type of a ship, type "D" for destroyer and "B" for battlecruiser (followed by Enter key).
When entering rotation of a ship, type "0", "90", "180" or "270".
When entering a square, first type row and then column, e.g. "6 3". Both numbers must be between 0 and 9.

Player 1, enter the type of the next ship or enter "Q" if you are done specifying the fleet: D
Player 1, enter the rotation of this ship: 90
Player 1, enter the square that the anchor of this ship occupies in the ocean: 9 0
This is not a valid placement. Player 1, enter the square that the anchor of this ship occupies in the ocean: 4 3
Player 1, enter the type of the next ship or enter "Q" if you are done specifying the fleet: D
Player 1, enter the rotation of this ship: 0
Player 1, enter the square that the anchor of this ship occupies in the ocean: 5 4
This is not a valid placement. Player 1, enter the square that the anchor of this ship occupies in the ocean: 7 7
Player 1, enter the type of the next ship or enter "Q" if you are done specifying the fleet: Q

Your turn Player 2. When entering a square, first type row and then column, e.g. "6 3". Both numbers must be between 0 and 9.

Player 2, enter the square in the ocean you fire at: 5 3
You hit a destroyer!
Player 2, enter the square in the ocean you fire at: 4 3
You hit a destroyer!
You sunk a destroyer!
Player 2, enter the square in the ocean you fire at: 4 3
Water!
Player 2, enter the square in the ocean you fire at: 7 7
You hit a destroyer!
Player 2, enter the square in the ocean you fire at: 7 8
You hit a destroyer!
You sunk a destroyer!
Game over!
```

Blank-line layout worth noting: the Player 1 instructions end with a blank line, there is a blank line between `Q` and `Your turn Player 2.`, and one after the Player 2 instructions — the prototype gets those from a trailing and leading `\n` inside its two instruction `print` calls.
