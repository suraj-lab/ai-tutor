---
topic: Principles of Programming (BUCI063H7), Codio project — Battleships
lecture: "Course-wide foundation: input/output, conditions, loops, functions, collections and memory; later tools as relevant"
source: "Project 1 Guide pages 1–5; timestamped lecture links below"
---
# Codio: Battleships

**The question:** how can I implement the required game myself, using the Python ideas from my lectures?

**My answer:** work through one function at a time, explain a concrete example, then write and check my own implementation. Future implementations and project answer keys are not supplied.

> [!tip] The current focus
> Your saved `ship_type` passed three local checks. Next, understand how a caller supplies a tuple and receives a result. Do not treat passing checks as proof of understanding or move straight to rotation.

## Start here

- [[Battleships lessons]]: the ten function lessons and their dependencies.
- [[Worksheet Battleships 01 ship_type]]: transfer that trace to your existing implementation.

Your file: `/home/suraj/Documents/Project 1/battleships.py`. The prototype is an optional comparison, not an answer key. Notes belong in Obsidian; implementation belongs in that Python file in VS Code.

## How we will work

1. Start from your recorded understanding and the current difficulty. Do not repeatedly ask you to identify something you have already identified.
2. Use one real example. Separate supplied data, parameter names, operations and the returned result.
3. Ask one meaningful prediction at a time. If you are stuck, show a diagram or trace rather than repeat the same wording.
4. Give enough practical guidance to make the file, indentation and testing context clear. Hints-only does not mean withholding that context.
5. You write the function. Before a check, explain what input it supplies and what result it expects; afterward show the actual result.
6. Record implementation results separately from understanding. Move on after you can apply the idea to a new case.

This project-specific hints-only request overrides the older general preference for complete solutions first. Lecture revision notes can contain worked lecture examples and folded answers; Battleships worksheets leave your own reasoning and future code unanswered.

## The source, not a guess about the original game

Use `.guides/secure/Guide page 1` for rules and shapes, page 2 for interaction, page 3 for exact contracts, page 4 for published function checks, and page 5 for scenarios. There are **nine specified helper functions plus `main()`**.

A ship is `(type, squares, hits)`: a type string and two sets of coordinate tuples. A coordinate is `(row, column)`. A fleet is a list of ships. Reads of the tuple and changes to its contained sets are different operations.

| Function | Required kind of result |
|---|---|
| `ship_type` | Type string |
| `ship_from_input` | Ship tuple |
| `ok_to_place_ship_at` | Boolean |
| `is_sunk` | Boolean |
| `is_water` | Boolean |
| `what_hit` | Ship tuple or Python `None` |
| `what_sunk` | Ship tuple or Python `None` |
| `are_unsunk_left` | Boolean |
| `update_fleet` | Fleet list after the shot |
| `main` | Required interactive behaviour and messages |

> [!warning] Corrections to the original setup
> - A battlecruiser has five staggered squares, not a T shape. Its anchor is in the middle of its three-square long side. Draw the guide's shape before rotating it.
> - Different ships may touch diagonally. They must not overlap or touch horizontally or vertically.
> - A repeated shot is water even while its ship remains unsunk. Squares of already sunk ships are water too.
> - `what_hit` and `what_sunk` identify ships, not just their names. Their no-result value is `None`, not the string `"None"`.
> - `what_sunk` predicts the effect of a proposed shot using the previous fleet state.
> - The guide requires the returned fleet state; it does not require creating new tuples when a contained set changes.

## Draw on the whole course so far

Use the methods introduced in the available course recordings, checking your familiarity rather than assuming every recording is mastered. We do not need a new-lecture checklist or a separate project feature to demonstrate each topic.

| Existing foundation | How it supports the project |
|---|---|
| Variables, assignment, input/output | Distinguish input text, stored state and displayed messages. |
| Conditions and Boolean expressions | Express game rules and choose the correct result. |
| Loops | Inspect collections and repeat interaction until its stated stopping condition. |
| Functions | Follow supplied arguments, local parameters, returned values and helper calls. |
| Lists, sets, tuples and strings | Respect the guide's representations and select suitable operations. |
| Objects, mutation, aliasing and memory | Explain which data changes, what stays shared and what the caller sees. |
| Later file, module, exception and type material | Use only where relevant to the current reasoning; do not force imports, persistence, exceptions or annotations into the assignment. |

Use familiar lecture methods before adding anything outside the module. Explain one concrete operation, then reassemble the pieces. Future function code stays yours.

## Current evidence and next step

- You identified hits, the expected destroyer string, tuple position 0 with a hint, and `return`.
- You needed help joining the pieces, separating tests from the function body, and finding the correct implementation file.
- Three tutor-run local calls passed; Codio's full suite and the other functions have not been checked.
- Next: draw one call into a function and the result back to the caller, then explain a fresh case. The remaining function lessons are prepared, not marked learned.

Keep the provided main guard at the end of the file. Keep interactive prompts inside functions. Syntactically invalid user input is outside the assignment's requirements; invalid ship placements still need the required retries.

## Earlier session messages (historical)

The messages below are preserved from the earlier linked session. Some describe the original, now-corrected setup. Use the current sections above and the function worksheets for instructions.

Done! Here's what I set up:

**Project understood:** Battleships Codio project — you'll implement 9 functions that make a two-player ship game. Two ship types (destroyer, battlecruiser), rotation around anchor points, fleet placement rules (bounds + no overlap + no adjacency), firing mechanics (water/hit/sink), and a full interactive game loop.

**Worksheet created:** `27 Codio - Battleships.md` — linked with Obsidian. It contains:
- The core data model explained (tuples of `(name, squares, hits)`)
- 10 parts covering each function, one at a time
- Hints for each function (not answers)
- Implementation order recommendation
- 6 self-check practice questions with revealable answers
- Weak spots to watch for

**Progress updated** and pushed.

Open the worksheet in Obsidian when you're ready — start with Part 1 (`ship_type`) and work down. Each section builds on the last, so the earlier functions are scaffolding for the harder ones (especially rotation in `ship_from_input` and fleet iteration in everything else).

---
---


Yes — **one lesson per function, including `main()`**, each with:
- What it needs to do, in plain English.
- A small diagram or example to reason through.
- Questions and blank spaces for your predictions.
- Gentle hints only when needed — **no solutions**.
- Checks you can try after writing your own code.

Before I create them: there are existing changes to the Battleships note and untracked `SLEs` notes. **Should I leave those untouched and add the lessons as new files?**

Nothing changed yet; your Python files will stay untouched.

---
---
