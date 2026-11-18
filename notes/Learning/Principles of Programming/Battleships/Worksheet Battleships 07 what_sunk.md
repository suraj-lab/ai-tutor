---
topic: "Battleships lesson 07: what_sunk"
source: "Guide pages 1 and 3; Guide page 4: what_sunk examples"
lecture: "Revision: functions (05), mutation (06), lists and sets (07)"
---
# Lesson 07: `what_sunk(row, column, fleet)`

[[Battleships lessons|Lesson map]] · Previous: [[Worksheet Battleships 06 what_hit]]

> [!question] The question
> Return a tuple representing the ship that **will be sunk** by fire at the given square; return `None` if no ship will sink as a result of that fire.

**Your answer:** a prediction about the shot, using the fleet before recording it.

> [!tip] Focus
> Compare a ship's state now with its state if this proposed shot lands.

## How we will approach this

Use the caller/result model from functions and the shared-object boxes from your memory work. The important distinction is the existing state versus an imagined state after the proposed shot.

If this is confusing, draw two states instead of restating the same rule. Keep the promised result, the sinking condition and any mutation as separate questions. We will join them only after each part makes sense.

## Part 1: before and after on paper

```python
fleet = [("a destroyer", {(3, 4), (3, 5)}, {(3, 4)})]
```

1. For a proposed shot at `(3, 5)`, fill in the table without changing the fleet.

| State | Hits | Sunk? |
|---|---|---|
| Before proposed shot | `{(3,4)}` | no — `(3,5)` still unhit |
| If proposed shot is recorded | `{(3,4), (3,5)}` | yes — hits equal occupied |

2. What should `what_sunk(3, 5, fleet)` return? Should the tuple describe the existing ship or a replacement with the new hit? Check Guide page 4's first example. The **existing** ship, hits slot without the new square: `what_sunk(2,1,f)` returns `("a destroyer", {(2,0),(2,1)}, {(2,0)})` — 2 squares in the occupied slot, 1 in the hits slot. A prediction is not recorded.
3. For a shot at `(3, 4)` instead, should this function predict a new sinking? Why? No — `(3,4)` is already in the hits set, so it is not a new hit and changes nothing.

## Part 2: separate a hit from a sink

4. Start with a destroyer that has no hits. Can a new hit occur without a sinking? Predict `what_hit` and `what_sunk` separately. Yes. `what_hit(3,5,fleet)` returns the ship (fresh hit, live ship); `what_sunk(3,5,fleet)` returns `None` — one hit is not all of a destroyer's squares.
5. Draw a battlecruiser with two long-side squares hit. Compare a shot at the remaining long-side square with a shot at a wing. Long side `(4,5) (5,5) (6,5)`, hits `{(4,5), (5,5)}`: shot `(6,5)` returns the ship (long side complete = sunk); shot at wing `(6,6)` returns `None` — a battlecruiser sinks on its long side, not its wings.

> [!hint]- If the time order is confusing
> Draw two copies of the hits set: “now” and “if fired”. Use your existing hit and sinking rules to reason about the difference. Do not alter the real fleet just to answer a prediction.

## Part 3: implement and check

6. Read the prototype. Is “one previous hit” a sufficient way to detect sinking for both ship types? Find a counterexample. Not asked this session — we went straight to the hypothetical. Counterexample worth keeping: a battlecruiser with **one** long-side square hit, shot at a second, is still not sunk.
7. Explain how you will evaluate the hypothetical state without accidentally recording a hit in the caller's fleet. Then implement your function. Plan: copy the real hits into a new set, add `(row, column)` to the copy, build `temp_ship = (ship[0], ship[1], temp_hits)` and ask `is_sunk(temp_ship)`. Return `ship` — the real, pre-shot tuple — not `temp_ship`. The caller's hits set is never written to. Loop shape: definite answer (`return ship`) inside the loop, default `return None` after it.
8. Test a sinking shot, a non-sinking hit, water, a repeated shot and a shot at an already sunk ship. Check that calling your prediction twice does not change the fleet. Results: 12/12 — both published checks, last long-side square, wing hit, water, empty fleet, already-hit square, a sunk battlecruiser's unhit wing and its long side, fleet unchanged after two calls, same answer twice, and the returned object is the fleet's own tuple (`r is f[1]`), which proves `ship` was returned and not `temp_ship`.

> [!warning] Common slips
> Return a ship tuple or `None`, not a Boolean or a name. “Is sunk now” and “will sink because of this shot” ask different questions. Shared mutable sets can make a hypothetical update leak into the real state.

## Session record

- Before/after explanation: both cells right and unaided for the `(3,5)` table. The hits-slot count was misread once as 2 (it counted the occupied slot); with the three-slot table on screen the conclusion — return the pre-shot ship — was correct.
- Test results: 12/12.
- Uncertainty: "keep looking vs. return now" answered right but with "not sure why" — the reason is the two-ship fleet where ship 1 is not hit at all, so `return None` there would skip the ship that is hit. The first draft had no loop over `fleet` (`NameError: name 'ship' is not defined`) and computed `is_sunk(temp_ship)` without using it; a fill-in-the-blank skeleton landed it after two "not sure" replies.

## Next

[[Worksheet Battleships 08 are_unsunk_left]]


Pulled, up to date. Worksheet linked — **open `Worksheet Battleships 07 what_sunk` in Obsidian**.

Here's the state we start from:

```
fleet = [("a destroyer", {(3, 4), (3, 5)}, {(3, 4)})]
proposed shot: row 3, column 5
```

One destroyer: occupied `{(3,4), (3,5)}`, hits so far `{(3,4)}`.

Question 1, two cells of the table:

- **Before** the shot is recorded — is this ship sunk?
- **If** the shot at `(3,5)` is recorded — is it sunk then?

Answer both in one line each (`yes`/`no` with the reason for each).

---
---


Both right.

```
        occupied {(3,4),(3,5)}   hits {(3,4)}
before  not sunk
after   sunk
```

Question 2. The guide has the same shape as a test:

```
f = [("a destroyer", {(2,0), (2,1)}, {(2,0)}), ("a destroyer", {(4,5), (5,5)}, set())]
what_sunk(2, 1, f) == ("a destroyer", {(2,0), (2,1)}, {(2,0)})
```

The shot at `(2,1)` sinks that destroyer — same as your `(3,5)`.

Look at the returned tuple: how many squares are in its **hits** set — `1` or `2`? And from that, does `what_sunk` return the ship as it is **now**, or a copy with the new hit already added?

---
---


Count them again — the returned tuple has three slots:

| slot | value | squares |
|---|---|---|
| 0 | `"a destroyer"` | — |
| 1 | `{(2,0), (2,1)}` occupied | **2** |
| 2 | `{(2,0)}` hits | **1** |

So the **2** is the occupied slot. The hits slot has **1** square. The shot at `(2,1)` is not in it, so the returned ship is the one as it stands *before* the shot lands.

Your conclusion is right: `what_sunk` returns the ship as it is now — it only *predicts*, it doesn't record. Which slot did you read as the 2?

Question 3, back to your fleet, but a shot at `(3,4)` — a square that is already hit:

```
fleet = [("a destroyer", {(3, 4), (3, 5)}, {(3, 4)})]
shot at (3, 4)
```

Should this shot sink the ship? One line, with the reason.

---
---


Slot 1, correct — that's the occupied set. So the hits slot really has 1 square, and the ship returned is the pre-shot one.

Restating question 3 plainly:

```
fleet = [("a destroyer", {(3, 4), (3, 5)}, {(3, 4)})]
shot at row 3, column 4      <- this square is ALREADY in the hits set
```

Does firing at `(3,4)` sink this destroyer — **yes or no** — and why?

---
---


Right — an already-hit square changes nothing, so nothing new can sink.

Question 4, a fresh destroyer with **no** hits:

```
fleet = [("a destroyer", {(3, 4), (3, 5)}, set())]
shot at (3, 5)
```

Two answers, one line each:

- `what_hit(3, 5, fleet)` → ?
- `what_sunk(3, 5, fleet)` → ?

---
---


Correct: a new hit, no sinking.

Question 5 — the same battlecruiser from the guide's `update_fleet` tests, with two long-side squares already hit:

```
fleet = [("a battlecruiser", {(4,5), (5,5), (6,5), (6,6), (4,4)}, {(4,5), (5,5)})]
```

Occupied: long side `(4,5) (5,5) (6,5)`, wings `(4,4)` and `(6,6)`. Hits: `(4,5)`, `(5,5)`.

Two shots, two answers:

- `what_sunk(6, 5, fleet)` → ?
- `what_sunk(6, 6, fleet)` → ?

---
---


Correct — the last long-side square sinks it; the wing doesn't.

Now the one real obstacle. `is_sunk(ship)` decides by reading **slot 2** (hits). To predict sinking you need slot 2 to contain the new square.

```
real ship:      ("a battlecruiser", {(4,5),(5,5),(6,5),(6,6),(4,4)}, {(4,5),(5,5)})
shot (6,5)  -> to sink on paper, slot 2 needs to be {(4,5),(5,5),(6,5)}
but the caller's set must still read {(4,5),(5,5)} afterwards
```

Question 6: what do you pass to `is_sunk` so it sees the extra square — and what must stay untouched while you do it?

---
---


Good — a new set, copied from the real hits, with `(row, column)` added; the real set untouched.

Question 7, the loop shape. Say ship 1 of the fleet is hit by the shot but does **not** sink as a result:

- Do you `return None` straight away, or keep looking at the remaining ships?

One line, with the reason.

---
---


Keep looking is right, and here's the why — with a fleet of two:

```
f = [("a destroyer", {(2,0),(2,1)}, {(2,0)}), ("a destroyer", {(4,5),(5,5)}, set())]
shot (5,5)
```

- Ship 1 doesn't contain `(5,5)` at all, so it can't be the sinker. If you returned `None` there, ship 2 — the one actually hit — would never be looked at.
- So: **inside** the loop you only return for a definite answer (`return ship`, this one will sink). **After** the loop you return the default `None`, once every ship has been checked.

Same shape as `is_water` and `what_hit`: return a definite answer inside, default after.

One more fact worth having in your head: two ships can never share a square (that's `ok_to_place_ship_at` rule 2), so if one ship is hit and doesn't sink, `None` is coming either way. Continuing the loop just gets you there with one code path.

Now write `what_sunk` in `battleships.py` — replace the stub, keep the `def what_sunk(row, column, fleet):` line, 2-space indent, and don't touch `main()`. Save it and tell me.

---
---


"Same shape" = where the `return` lines sit. In `is_water` and `what_hit` you have exactly two kinds of return:

- **inside** the loop → the definite answer (`return False`, `return ship`)
- **after** the loop → the default (`return True`, `return None`)

Your `what_sunk` has neither. Ran it, here's the error:

```
File "/home/suraj/Documents/Project 1/battleships.py", line 94, in what_sunk
    for square in ship[2]:
                  ^^^^
NameError: name 'ship' is not defined
```

Two things are missing:

1. Nothing ever picks a `ship` out of `fleet` — the loop that gives you `ship` isn't there yet.
2. `is_sunk(temp_ship)` computes `True`/`False` and then **throws it away**. Nothing is returned at all, so the caller would get `None` even when a ship sinks.

So: wrap the body in the loop over `fleet`, and use the `is_sunk` result — `return ship` when it's sunk, and one `return None` after the loop. Where exactly does the `if` go?

---
---


Let's switch format — fill in two blanks instead. Here's your own code with the loop put back and the guards from `what_hit` in front:

```python
def what_sunk(row, column, fleet):
  for ship in fleet:
    if (row, column) in ship[1] and (row, column) not in ship[2] and not is_sunk(ship):
      temp_hits = set()
      for square in ship[2]:
        temp_hits.add(square)
      temp_hits.add((row, column))
      temp_ship = (ship[0], ship[1], temp_hits)
      if ____:          # A
        return ____     # B
  return None
```

The `and` line is the same "fresh hit on a live ship" test you already wrote in `what_hit` — a ship that isn't touched by this shot can't be the one that sinks.

Just two blanks, both from what we worked out earlier:

- **A:** what do you call to ask "would this ship be sunk, with the new square in its hits?"
- **B:** what does the function promise to return when the answer is yes?

---
---


Yes to both — and note **B is `ship`, not `temp_ship`**:

```python
      if is_sunk(temp_ship):
        return ship
```

`temp_ship` was the on-paper version with the extra hit. The promise is the ship as it stands *before* the shot, which is exactly what you settled in question 2 (hits slot had 1 square, not 2). `ship` is the real one from the fleet; `temp_ship` only ever feeds `is_sunk`.

Write it in, save, and tell me — then I'll run the published `what_sunk` checks plus the edge cases from Part 3 (water, repeated shot, already-sunk ship, calling it twice).

---
---

## The code
```python
def what_sunk(row, column, fleet):
  for ship in fleet:
    if (row, column) in ship[1] and (row, column) not in ship[2] and not is_sunk(ship):
      temp_hits = set()
      for square in ship[2]:
        temp_hits.add(square)
      temp_hits.add((row, column))
      temp_ship = (ship[0], ship[1], temp_hits)
      if is_sunk(temp_ship):
        return ship
  return None
```
