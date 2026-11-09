---
topic: "Battleships project: lesson map"
source: "Project 1, Guide pages 1–5"
---
# Battleships: lessons

Work on one function at a time. You write the code; the tutor asks questions and gives hints when you need them. These worksheets contain no implementations or answer keys. Fill in `?` cells before running your checks.

## Sources and boundaries

- Project folder: `/home/suraj/Documents/Project 1/`
- Rules and shapes: `.guides/secure/Guide page 1`
- Interaction and exact output: `Guide page 2`
- Function contracts (required inputs and return values): `Guide page 3`
- Published examples: `Guide page 4`; full-game scenarios: `Guide page 5`
- Your implementation: `battleships.py`; optional comparison: `prototype_battleships.py`

> [!note] Not from the lecture
> The project guide supplies the game rules. The questions and lesson order here are tutor-created. Python revision links point to your existing course notes; they are not additional language requirements.

> [!warning] Corrections to the earlier overview
> The older overview has now been corrected while retaining its appended session history. These bullets record the corrections; the guide remains authoritative.
> - There are nine specified helper functions, plus `main()`.
> - Battlecruisers have a staggered five-square shape, not a T shape. See lesson 02.
> - Diagonal contact between different ships is allowed; overlap and horizontal/vertical contact are forbidden.
> - A repeated shot counts as water, even if the ship has not sunk.
> - `what_hit` and `what_sunk` return a **ship tuple** or Python's **`None`**, not a type string or `"None"`.
> - `what_sunk` predicts what the proposed shot will sink using the fleet before that shot.
> - A tuple can contain a mutable set. The specification does not require a fresh tuple or a deep copy for every update.

## Lesson sequence

All lessons are prepared, but understanding and implementation are not yet checked. We can change the pace after your first attempt.

| Lesson | Function | Worksheet |
|---|---|---|
| 01 | Read one ship's type | [[Worksheet Battleships 01 ship_type]] |
| 02 | Build a ship from input | [[Worksheet Battleships 02 ship_from_input]] |
| 03 | Check a placement | [[Worksheet Battleships 03 ok_to_place_ship_at]] |
| 04 | Decide whether a ship has sunk | [[Worksheet Battleships 04 is_sunk]] |
| 05 | Decide whether a shot is water | [[Worksheet Battleships 05 is_water]] |
| 06 | Identify the ship a shot hits | [[Worksheet Battleships 06 what_hit]] |
| 07 | Predict whether a shot sinks a ship | [[Worksheet Battleships 07 what_sunk]] |
| 08 | Check whether the game can continue | [[Worksheet Battleships 08 are_unsunk_left]] |
| 09 | Record a shot | [[Worksheet Battleships 09 update_fleet]] |
| 10 | Connect the functions into the game | [[Worksheet Battleships 10 main]] |

```mermaid
flowchart TD
    A[Ship tuple: type, squares, hits] --> B[Read type]
    A --> C[Build and place ships]
    A --> D[Recognise a sunk ship]
    D --> E[Recognise water and a new hit]
    E --> F[Predict a sinking shot]
    D --> G[Find any surviving ship]
    A --> H[Record a shot]
    B --> I[Complete game]
    C --> I
    E --> I
    F --> I
    G --> I
    H --> I
```

## Working agreement

1. Start from the progress record and your current difficulty. Do not repeatedly probe an idea you have already demonstrated.
2. Predict from one concrete example. Explain in plain words, one reasoning step and one question per chat turn.
3. If you are stuck, change format to a trace, boxes or a drawing. After repeated confusion, offer a pause and save the stopping point.
4. Write your own function when ready. The tutor can clarify the file, indentation and caller context without taking over the implementation.
5. Before a check, identify its supplied input and expected result. Afterward show the actual result and explain differences, not just PASS/FAIL.
6. Inspect the prototype against the guide, not as an answer key. Record working code separately from demonstrated understanding.
7. Draw on the complete course so far, choosing relevant familiar methods rather than forcing a new topic into each function. Keep future project implementations and answer keys out of these worksheets.

Keep the required signatures and data types. Keep the provided `if __name__ == "__main__": main()` guard at the bottom; do not put interactive prompts outside functions. Syntactically invalid input handling is outside the assignment's requirements.

## Current starting point

Your saved `ship_type` passed three local checks, but the call-and-return explanation is still to be checked. Resume the caller/parameter/return diagram in [[Worksheet Battleships 01 ship_type]], building on your earlier functions and memory work. Do not re-ask the ship-type identification questions as though you had not answered them.

The older [[27 Codio - Battleships]] overview has now been corrected while preserving its appended session history. No function is marked as independently understood, and the new lecture worksheets are prepared rather than taught.
