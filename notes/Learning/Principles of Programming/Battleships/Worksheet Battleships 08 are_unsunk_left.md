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
| Unsunk | True | one ship, and `is_sunk` says it is not sunk |
| Sunk, unsunk | True | the second ship is unsunk, so the fleet contains an unsunk ship |
| Sunk, sunk, unsunk | True | same reason, third ship |
| Sunk, sunk | False | every ship is sunk, so none is unsunk |
| Empty fleet | False | there is no unsunk ship in it (nothing was found) |

2. At what point can you be certain the answer is `True`? At the **first** unsunk ship — the remaining ships cannot change it, so the function returns there.
3. At what point can you be certain the answer is `False`? Only after the loop has finished without finding an unsunk ship. An empty fleet reaches the same point.

## Part 2: plan the search

4. What function already knows whether one ship is sunk? Why reuse it here? `is_sunk`. Reuse keeps the sinking rule — destroyer all squares, battlecruiser long side — in one place, so the two types cannot drift apart between functions.
5. Would rearranging the fleet change the correct result? What would such a change reveal about your code? No. If reordering changes the answer, the code is keying on one particular ship instead of the fleet — which is exactly the first-draft bug: `if is_sunk(ship): return False` gave `False` for `[sunk, unsunk]`.

> [!hint]- If you return too soon
> Trace the row “sunk, unsunk” one ship at a time. After the first ship, write down what you know and what you have not checked yet.

## Part 3: implement and check

6. Inspect the prototype. What does it assume about the fleet's size? Give one input that breaks that assumption. Exactly **two** ships: `not (is_sunk(fleet[0]) and is_sunk(fleet[1]))`. One ship raises `IndexError`; three ships silently ignore the third, so `[sunk, sunk, unsunk]` would return `False`; the empty fleet raises `IndexError`.
7. Write your own implementation using familiar loops and conditions. Your reason for where you place each return: `True` inside the loop at the first unsunk ship; `False` after the loop, meaning no ship qualified.
8. Turn the table into concrete fleets and test them. Include a sunk battlecruiser with untouched wing squares. Record expected and actual values. 9/9 — all five table rows, both Guide page 4 checks, a sunk battlecruiser with untouched wings, and an unsunk battlecruiser.

> [!warning] Common slips
> Do not assume exactly two ships or confuse “any unsunk” with “all unsunk”. You do not need new Python constructs to solve this.

## Session record

- Return placement explanation: both returns placed correctly once the condition was right. First draft inverted the condition (`if is_sunk(ship): return False`) — 6/9, `False` for `[sunk, unsunk]` because one sunk ship ended the function. Second draft flipped only the returns (`if is_sunk(ship): return True`) — 5/9. The fix was `not is_sunk(ship)`, returns unchanged.
- Test results: 9/9.
- Uncertainty: asked whether a `for` loop was even the right tool before writing; answered "a boolean statement" when asked what the `if` line becomes, so the `not` form was given rather than guessed.
- Test results: ?
- Uncertainty: ?

## Next

[[Worksheet Battleships 09 update_fleet]]


Worksheet 08 linked — **open `Worksheet Battleships 08 are_unsunk_left` in Obsidian**. It's the 1% function, and it's the shallowest one: no new Python, just a fleet-wide version of the ship-level question.

`are_unsunk_left(fleet)` → `True` if the fleet contains **any** unsunk ship, `False` otherwise. "Unsunk" here just means `is_sunk(ship)` came back `False`.

Question 1 — five small fleets, result column only:

| Ship states in fleet order | Result |
|---|---|
| Unsunk | ? |
| Sunk, unsunk | ? |
| Sunk, sunk, unsunk | ? |
| Sunk, sunk | ? |
| Empty fleet | ? |

Five `True`/`False` values. (The empty-fleet row is the one worth stopping on.)

---
---


You gave six values for five rows. Lined up, they read:

| Ship states | Your answer | Expected |
|---|---|---|
| Unsunk | True ✓ | True |
| Sunk, unsunk | True ✓ | True |
| Sunk, sunk, unsunk | True ✓ | True |
| Sunk, sunk | True ? | False |
| Empty fleet | False ✓ | False |

So row 4 is the one in dispute. A fleet of two ships, **both sunk** — does it contain any unsunk ship?

---
---


`True, True, True, False, False` — correct. (Empty fleet is `False` for the same reason as row 4: there's no unsunk ship in it.)

Questions 2 and 3, the pair that decides where the returns go:

2. At what point can you be **certain** the answer is `True`?
3. At what point can you be **certain** the answer is `False`?

One line each.

---
---


Q3 is right: "no ships left" = you've looked at all of them.

Q2 needs tightening. "There are unsunk ships" isn't yet a moment you've reached — the certainty arrives at the **first** unsunk ship you find:

```
fleet = [sunk, unsunk, sunk, sunk]
```

After the second ship you know the answer is `True`. Ships 3 and 4 can't change it. So you stop there rather than finishing the loop.

That gives the two placements: `return True` **inside** the loop, and `return False` **after** it — the reverse of nothing, but the same inside/after shape you used in `what_sunk`.

Write `are_unsunk_left` in `battleships.py` (replace the stub, keep the `def` line, 2-space indent), save, and tell me.

---
---


Yes — `for` over the fleet, and you need nothing else. No counter, no list, no `any()`. The loop body asks one question about one ship, and the two returns sit where you just placed them:

- `for ship in fleet:` gives you each ship in turn
- `is_sunk(ship)` answers whether that one is sunk (you already wrote it)
- `return True` the first time you meet an unsunk ship
- `return False` once the loop has run out

Write it and save — then I'll run it against the five rows from your table plus the sunk-battlecruiser-with-untouched-wings case.

---
---


6 of 9 — and all three failures are the same mistake. Best one to trace is row 2:

```
fleet = [sunk destroyer, unsunk destroyer]
```

| step | `is_sunk(ship)` | your code | the answer needs |
|---|---|---|---|
| ship 1 (sunk) | `True` | `return False` — **function ends** | nothing yet; ship 2 hasn't been looked at |
| ship 2 (unsunk) | — | never reached | `True` |

Your code treats *one* sunk ship as proof the fleet is gone. That's the "all sunk" question, not the "any unsunk" one.

So both the condition and the last return are inverted:

- The moment you find a ship with `is_sunk(ship)` **False**, the answer is `True` — that's the inside-the-loop return.
- Reaching the end of the loop means no such ship existed — that's `False` after the loop.

The empty fleet failure is the same flip: nothing in the loop, so the after-the-loop return decides, and it has to say `False`.

Flip those two lines, save, and tell me — I'll re-run the same 9.

---
---


Closer — 5 of 9 now, but the returns moved without the condition. Your `if` still asks the wrong question:

```
row 1: one unsunk ship
  is_sunk(ship) -> False  ->  if is_sunk(ship) is False  ->  loop body skipped  ->  return False
  wanted: True
```

The `if` fires when a ship is **sunk**. It needs to fire when a ship is **unsunk** — those two opposing answers (row 1 wants `True`, row 4 wants `False`) can never both come out of a condition that keys on sunk ships.

Leave the two returns exactly where they are now and change only the `if` line. What does it become?

---
---


Yes — and the one you want is `not`:

```python
  if not is_sunk(ship):
    return True
  return False
```

`not is_sunk(ship)` is `True` exactly when the ship is floating, so the first floating ship returns `True` and runs no further.

(`if is_sunk(ship) == False:` computes the same thing; `not` is what the rest of your file's style would use.)

Change that one line, save, and I'll re-run the 9.

---
---

## The code
```python
def are_unsunk_left(fleet):
  for ship in fleet:
    if not is_sunk(ship):
      return True
  return False
```
