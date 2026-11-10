---
topic: "Battleships lesson 01: ship_type"
source: "Guide page 3: ship_type; Guide page 4: test_ship_type_1"
lecture: "Functions 00:02:12; Dictionaries, tuples and strings 00:13:26"
---
# Lesson 01: `ship_type(ship)`

[[Battleships lessons|Lesson map]]

> [!question] The question
> `ship_type(ship)` returns a string that is the type of the given ship ship, i.e., `"a destroyer"` or `"a battlecruiser"`, where ship is a tuple of the form `(type, squares, hits)`.

**Your answer:** your saved implementation has passed three local checks. The explanation below records this completed walkthrough; the other function lessons remain hints-only.

> [!tip] Focus
> Distinguish the information a function receives from the information it must return.

## Current teaching point

Do not restart with naming the ship type: you already did that. Your implementation passed three local calls; your explanation of the whole call is still to be checked.

Build on the functions and memory work you have already done. Use the box-and-arrow format that helped before: the caller supplies a tuple, the function refers to it through its parameter, and a result goes back. Explain one arrow at a time, then predict a fresh case.

```text
caller: supplies a tuple ─────► function: local name ship
caller: receives a string ◄──── function: reads the type and returns it
```

The names on either side need not match. The questions below remain available for revision, not mandatory repetition. Do not move on just because the code runs.

## Part 1: read one example

```python
ship = ("a destroyer", {(3, 4), (3, 5)}, {(3, 4)})
```

| Part of this ship | What does it describe? |
|---|---|
| `"a destroyer"` | ? |
| `{(3, 4), (3, 5)}` | ? |
| `{(3, 4)}` | ? |

1. Which part tells you what kind of ship this is? Why? ?
2. What value should this call return, and what Python type should that value have? ?

## Part 2: separate type from state

3. If you change only the hits set, should the returned type change? Explain without code. ?
4. If the input describes a battlecruiser instead, what should the function return? ?

Revision if needed: [[08 Dictionaries, tuples and strings]] (ordered tuple elements); [[05 Functions]] (returning a value). Lecture anchors: tuples 00:13:26; `return` 00:02:12.

> [!hint]- If you get stuck
> The tuple already contains the requested information. Consider which tuple operation lets you read one element. You do not need to work out the type from the ship's shape.

## Part 3: investigate and implement

5. Read only `ship_type` in the prototype. Find an input for which its result disagrees with the contract. Input: ? Expected: ?
6. Describe your intended function in one sentence before writing it. ?
7. Write it in your `battleships.py`. Run one example for each ship type. Record expected and actual results below.

| Input type | Expected | Actual | Same? |
|---|---|---|---|
| Destroyer | ? | ? | ? |
| Battlecruiser | ? | ? | ? |

8. Explain the difference between displaying a value with `print` and returning it to the caller. Which does this contract require? ?

> [!warning] Common slips
> Keep the required signature. Testing an example inside the function is not the function's job. A function test needs a returned value, not just terminal output.

## Part 4: how the local checks worked

These were three small tutor-run checks, not Codio's full assessment. The checks loaded your saved `battleships.py` without starting `main()`, then called only `ship_type`.

Your saved function reads `ship[0]` and returns it. The caller supplies the whole ship tuple; you do not create an example ship inside the function.

For one check, the caller supplied this data:

```python
s = ("a destroyer", {(0, 0), (0, 1)}, set())
result = ship_type(s)
assert result == "a destroyer"
```

This is testing code, not code to paste inside `ship_type`.

| Step | What happens |
|---|---|
| Create `s` | Store one complete ship tuple for the check. |
| Call `ship_type(s)` | Python gives that tuple the local parameter name `ship`. |
| Evaluate `ship[0]` | Read the first tuple item: `"a destroyer"`. Tuple positions start at 0. |
| Return the value | Send that string back to the caller; the caller stores it as `result`. |
| Check the result | `assert` checks that the comparison is true. A false comparison would raise an error. |

> [!note] Not from the lecture
> This test harness uses `assert` to check a result. You do not need to add it to your implementation. The test also checked that the returned value was a string.

| Supplied ship | Expected string | Actual string | Result |
|---|---|---|---|
| Destroyer, no hits | `"a destroyer"` | `"a destroyer"` | PASS |
| Battlecruiser, one hit | `"a battlecruiser"` | `"a battlecruiser"` | PASS |
| Destroyer, both squares hit | `"a destroyer"` | `"a destroyer"` | PASS |

The function reads the stored type. It does not calculate the name from the shape or hits. Changing the hits leaves the first tuple item alone, so this check still gets the same type string.

### Why the original example block did not belong inside the function

The statements beginning with `s = ...` supplied test data. The expressions `ship_type(s) == ...` called the function to compare a result. Keeping those calls inside `ship_type` made it call itself again before reaching `return`. We replaced that block with your return statement; future test calls belong outside the function body.

### What these results do and do not show

The three checks show that the saved function returned the expected strings for those inputs. Reading tuple position 0 matches the guide's representation `(type, squares, hits)`. These checks do not verify any other function or the full game.

## Session record

- Demonstrated: identified the hits set, the destroyer type for the example, tuple position 0 with a hint, and the `return` keyword.
- Implementation: saved in `/home/suraj/Documents/Project 1/battleships.py`; three local checks passed.
- Help needed: placing the return expression in the function body, removing the example calls, and finding the correct file.
- Understanding still to check: explain in your own words how the caller's tuple becomes `ship` and how the result returns to the caller. Passing the code checks alone does not establish that explanation.
- Next step: stay on this lesson until the call-and-return trace makes sense.
- Stopped 2026-11-09 at the learner's request; resume tomorrow. The next teaching step is one concrete caller → parameter → returned result diagram, followed by a fresh prediction. Do not restart ship-type identification or advance to rotation.
- New lecture notes and worksheets are prepared separately, not yet taught. Project teaching should draw on the whole course so far, using familiar methods rather than forcing links to the newest recordings.

## Next

[[Worksheet Battleships 02 ship_from_input]]


Created **10 function lessons plus a lesson map** in:
`Learning/Principles of Programming/Battleships/`

Each has predictions, diagrams or examples, optional hints, and checks — **no solutions**.

Open **Worksheet Battleships 01 ship_type** in Obsidian; it’s linked.

Starting with:
```python
ship = ("a destroyer", {(3, 4), (3, 5)}, {(3, 4)})
```
**What does the final set, `{(3, 4)}`, tell us about this ship?**

Existing notes and Python files remain untouched. Links and examples checked; game code not tested.

---
---


Yes — square `(3, 4)` has already been hit.

```python
ship = ("a destroyer", {(3, 4), (3, 5)}, {(3, 4)})
```

**What should `ship_type(ship)` return for this ship?**

We haven’t checked any implementation yet.

---
---


Yes — the type name, as a string.

```python
ship = ("a destroyer", {(3, 4), (3, 5)}, {(3, 4)})
```

**Which exact string should `ship_type(ship)` return here?**

No implementation checked yet.

---
---


Those are the two possible results. One call returns just one of them, based on the ship passed in:

```python
ship = ("a destroyer", {(3, 4), (3, 5)}, {(3, 4)})
```

**Which one should it return for this particular ship?**

Implementation not checked yet.

---
---


Yes — `"a destroyer"`.

```python
ship = ("a destroyer", {(3, 4), (3, 5)}, {(3, 4)})
```

The string is already inside the tuple. **What Python expression would you use to read that first item from `ship`?**

No implementation tested yet.

---
---


Tuple positions start counting at **0**. To read one item, put its position in square brackets: `ship[...]`.

```python
ship = ("a destroyer", {(3, 4), (3, 5)}, {(3, 4)})
```

**What number belongs inside the brackets to read the type name?**

No implementation tested yet.

---
---


Yes — `ship[0]` reads the type name.

Inside `ship_type(ship)`, you now need to send that value back to whoever called the function.

**Which Python keyword sends a value back from a function?**

No implementation tested yet.

---
---


Yes. You have both pieces:

- `ship[0]` reads the type name.
- `return` sends a value back.

**Try writing `ship_type(ship)` in your project file, then show me your attempt.**

Your implementation hasn’t been checked yet.

---
---


In **VS Code**, open:

`/home/suraj/Documents/Project 1/battleships.py`

At the top, find `def ship_type(ship):`. Keep that line and **replace the example statements beneath it** with your own indented function body. Stop before `def ship_from_input(...)`.

Leave `prototype_battleships.py` unchanged; Obsidian is for your reasoning.

I checked the file’s contents, but haven’t run it.

---
---


Start with this line:

```python
def ship_type(ship):
```

On the next line, indent **four spaces**. Then combine the two pieces you identified: `return` and `ship[0]`.

This header needs your function body before it can run; nothing tested yet.

---
---


You meant the first line **inside** the function. Start it with:

```python
    return ...
```

Replace `...` with the expression you worked out for reading the ship’s first item.

This is a placeholder, not a finished implementation; I haven’t tested your code.

---
---


Keep **none of that quoted block inside the function**. Those are examples for testing it, not its implementation.

`ship[0]` goes directly after `return`:

```python
    return ship[0]
```

Keep `def ship_type(ship):` above this line. Leave `def ship_from_input(...)` and everything below it unchanged.

The caller supplies `ship`, so you don’t need to create `s` inside the function.

I haven’t run your implementation yet.

---
---


Your `return` line is right, but **remove the example statements above it**. They call `ship_type` from inside itself, repeatedly, before it can reach `return`.

The entire first function should now be:

```python
def ship_type(ship):
    return ship[0]
```

Leave `def ship_from_input(...)` and everything below it untouched.

Then press **Ctrl+S**. The file on disk still shows the earlier version.

I inspected the file; I haven’t run it.

---
---


The saved file at `/home/suraj/Documents/Project 1/battleships.py` still contains the original examples, without your `return` line.

**Press Ctrl+S in VS Code.** If you already saved, right-click the file’s tab, select **Copy Path**, and send me that path so we can check we’re looking at the same file.

No tests run yet; I’m still seeing the old version.

---
---


Open this exact file in VS Code:

`/home/suraj/Documents/Project 1/battleships.py`

Put your two-line function there, replacing only the first function’s contents. Leave the other functions unchanged, then **Ctrl+S**.

Tell me when saved and I’ll check it.

I haven’t changed any files or run tests.

---
---


Your saved `ship_type` passes all three checks: destroyer, battlecruiser, and changed hits.

Your function reads `ship[0]`. **Why doesn’t changing the hits set affect its result?**

Only `ship_type` was tested; the rest of the game remains unchecked.

---
---


I ran **three small local checks**, not Codio’s full tests.

Each check supplies a ship tuple to your function:

1. Python gives that tuple the local name `ship`.
2. `ship[0]` reads its first item: the type string.
3. `return` sends that string back to the check.
4. The check compares it with the expected result.

| Input | Expected | Your function returned |
|---|---|---|
| Destroyer tuple | `"a destroyer"` | `"a destroyer"` |
| Battlecruiser tuple | `"a battlecruiser"` | `"a battlecruiser"` |
| Destroyer with different hits | `"a destroyer"` | `"a destroyer"` |

All three matched. Your function **reads the type already stored in the tuple**; it doesn’t calculate it from the squares or hits.

Before updating the worksheet: a new untracked `1/` folder has appeared. **Should I leave that untouched too and update only the linked lesson note?**

No notes changed yet; the remaining functions haven’t been tested.

---
---


In Obsidian, open:

**Learning → Principles of Programming → Battleships → Worksheet Battleships 01 ship_type**

Full file path:
`/home/suraj/Projects/ai-tutor/notes/Learning/Principles of Programming/Battleships/Worksheet Battleships 01 ship_type.md`

That’s the lesson linked to this chat. I haven’t added the checks explanation yet.

---
---


The new item is a **folder named `1`**, containing another `battleships.py`:

`/home/suraj/Projects/ai-tutor/1/battleships.py`

It may be where you typed earlier by mistake. It isn’t the linked lesson.

I’ve left it untouched.

---
---


Deleted `/home/suraj/Projects/ai-tutor/1/battleships.py` and its empty folder. Your original project file is untouched.

Also updated **Worksheet Battleships 01 ship_type** with the call-by-call explanation and three check results.

Only `ship_type` was tested; the full game remains unchecked.

---
---


**Not consistently.** I reread your philosophy and progress notes. Several parts of my teaching missed them:

- **I repeated questions instead of diagnosing the difficulty.** You identified the ship type; the difficulty then became connecting the input tuple, function body and returned value. Asking you to name the string repeatedly didn’t address that.
- **I didn’t build enough on your previous learning.** You’ve covered functions and memory, and box diagrams helped you. Your records flag **return placement and combining ideas** as difficulties. I should have used that starting point.
- **I confused hints with withholding useful guidance.** Explaining where to type and which statements are examples doesn’t take the programming work away from you.
- **I reported passing tests before making the tests understandable.** Passing code checks establishes behaviour for those inputs—not your understanding.

Your request for **hints rather than solutions** takes precedence here over the older “give the complete code first” preference in your philosophy.

The better next step is to stay with `ship_type`: trace **one supplied tuple into the function and one returned value back out**, using a small diagram. Then you explain or predict a different example before we move on.

I checked your philosophy and recorded progress, not every previous lecture. I shouldn’t mark this function as understood yet.

---
---


Updated the Battleships overview and all ten worksheets to draw on **the whole course**, without forcing links to the newest lectures.

Also completed the three new lecture notes and worksheets. Verified 24 code examples and 13 additional checks.

**Everything in the repository is pushed**, including your existing SLE notes.

Your separate Battleships Python file was unchanged and isn’t part of this repository. Full-game and `mypy` checks weren’t run.

---
---


Yes—committed and pushed both:

- `b52bad0`: existing SLE notes and diagrams.
- `14731ed`: Battleships updates, lecture notes and worksheets.

Nothing remains unpushed from those commits.

---
---


Stopping point saved, committed and pushed.

Tomorrow we’ll resume `ship_type`: tracing the supplied tuple into the function and the returned value back out, using a diagram.

We haven’t moved to the next function or marked this one as understood yet.

---
---
