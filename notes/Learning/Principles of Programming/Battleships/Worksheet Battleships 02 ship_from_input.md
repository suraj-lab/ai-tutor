---
topic: "Battleships lesson 02: ship_from_input"
source: "Guide pages 1 and 3; Guide page 4: ship_from_input examples"
lecture: "Revision: input/output (02), conditions (03), tuples and strings (08)"
---
# Lesson 02: `ship_from_input(type_inp, rotation_inp, anchor_inp)`

[[Battleships lessons|Lesson map]] · Previous: [[Worksheet Battleships 01 ship_type]]

> [!question] The question
> Return a ship tuple `(type, squares, hits)` from three input strings: `"D"` or `"B"`, `"0"` / `"90"` / `"180"` / `"270"`, and an anchor square such as `"4 3"`.

**Your answer:** a ship-construction function you write yourself.

> [!tip] Focus
> First draw the occupied squares. Then express your drawing as Python data.

## How we will approach this

Draw on the course work on input strings, splitting, numeric conversion, conditions, tuples and sets. Separate “input text”, “pieces”, “coordinate numbers” and “ship data” in a concrete example.

If parsing is already secure, start with the drawing rather than re-teaching it. Choose familiar operations you can explain; we do not need a new abstraction, helper or mathematical rotation formula just to make the code shorter.

## Part 1: understand the inputs

1. For inputs `"D"`, `"90"`, `"4 3"`, describe what each string means. Which pieces must become numbers? ?
2. How could you separate the row and column from the anchor string using tools from [[08 Dictionaries, tuples and strings]]? ?

## Part 2: draw before coding

The guide's unrotated shapes, shown around the anchor `A`. An `X` is another occupied square; `.` is empty. Rows increase downward, columns rightward.

```text
Destroyer, 0°        Battlecruiser, 0°
                         j-1 j j+1
A X                 i-1   X  X  .
                    i     .  A  .
                    i+1   .  X  X
```

3. Put the destroyer's anchor at `(4, 3)`. Draw all four clockwise rotations and write the occupied coordinates for each. ?
4. Repeat for the battlecruiser. Keep the anchor fixed and check that every drawing still contains five squares. ?

| Rotation | Destroyer coordinates | Battlecruiser coordinates |
|---|---|---|
| 0° | ? | ? |
| 90° | ? | ? |
| 180° | ? | ? |
| 270° | ? | ? |

5. The anchor `(9, 0)` is inside the board. Could a ship anchored there extend outside it? Should this function still represent that ship? Consult the square definition on Guide page 3. ?

> [!hint]- If a rotation is confusing
> Draw on squared paper. Mark the anchor, turn the paper a quarter-turn clockwise, then read the coordinates with rows downward again. Do one rotation at a time; no rotation formula is required.

## Part 3: implementation and checks

6. Inspect the prototype: does it use both the type input and the rotation input? Give a case its construction cannot handle correctly. ?
7. Plan the construction in plain words, including the contents and data type of each returned part. Then implement it. Plan: ?
8. Compare all eight type/rotation combinations with your drawings, then the two published examples on Guide page 4. Add a board-edge case. Record the first mismatch, if any. ?

> [!warning] Common slips
> The inputs are strings. Sets have no positional order: do not infer an anchor from the first square you happen to visit. This function constructs a ship; the next function judges placement.

## Session record

- Drawing I checked: destroyer anchor `4 3` rotation 0 → `{(4,3), (4,4)}`; battlecruiser rotation 0 → long side vertical plus above-left and below-right; `"180"` gives the same set as `"0"`, `"270"` the same as `"90"`.
- Expected versus actual: all five published checks on Guide page 4 pass locally, 5/5. One `squares = {...}` literal per battlecruiser branch; `squares.add(...)` twice per destroyer branch.
- Uncertainty: `=` written for `==`; `?` placeholders left in a file that has to run; empty `if` bodies are a `SyntaxError`; `append` vs `add`; `set()` for `hits` had to be supplied; three rounds lost to unsaved edits and to typing in `prototype_battleships.py`.
- Derived unaided: the four destroyer offsets, the battlecruiser offsets, the `"180"`/`"270"` coincidence, and that `split`/`int` is the string-to-number boundary. The return value's shape had to be supplied.

## Next

[[Worksheet Battleships 03 ok_to_place_ship_at]]
