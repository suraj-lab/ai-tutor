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

1. Sketch the two player phases. Mark what starts and ends each phase.
   **Answer:** Player 1 starts with the 3 instruction lines and ends when they type `Q`. Player 2 starts with the Player 2 instruction line and ends when every ship has sunk (then `Game over!`).
2. Player 1 supplies a type, rotation and an invalid anchor, then another invalid anchor. Which questions should the program repeat, and which answers should it retain?
   **Answer:** Only the square is asked again. The type and rotation are kept. Type and rotation sit before the retry loop; the square is asked once plainly, then inside `while` (not valid) with the long prompt. A `while`, not a `for`, because the number of retries is unknown.
3. How many ships can Player 1 place? What determines when Player 2 stops firing? Find any fixed limits in the prototype and compare them with the requirements.
   **Answer:** No fixed number of ships; the loop ends on `Q`. The prototype places exactly 2 ships and fires exactly 6 shots. Player 2 should go on `while are_unsunk_left(fleet)`.

## Part 2: trace one shot before coding

Use a destroyer occupying `(3, 4)` and `(3, 5)`, with only `(3, 4)` already hit. Player 2 now fires at `(3, 5)`.

4. Complete this trace in your own order. Do not update the stored fleet until you have reasoned about which questions need its previous state.

| Question or event | Value / message | Fleet state needed: before or after shot? |
|---|---|---|
| Does this count as water? | `is_water(3,5,fleet)` = `False` | before |
| Which ship does it hit? | `what_hit` returns the destroyer | before |
| Will the shot sink it? | `what_sunk` returns the destroyer | before |
| Record the shot | `update_fleet` | (this is the change) |
| Do any ships remain unsunk? | `are_unsunk_left` = `False` | after |

5. Which messages should the player see for this sinking shot? What happens on a repeated shot instead? Use the exact text from the guide.
   **Answer:** `You hit a destroyer!` then `You sunk a destroyer!` (`ship_type(...)` already holds "a destroyer"). A repeated shot: `is_water` is `True`, so only `Water!`.
   Why "before": the `what_hit` / `what_sunk` / `is_water` test is `square not in ship[2]`. After recording, the square is in `ship[2]`, so the test fails.

> [!hint]- If the calls seem interchangeable
> Ask whether a repeated shot and a new shot look different after you have already stored the new hit. Then revisit which decisions need the old hits set.

## Part 3: assemble and verify

6. Outline your loops in plain words, including repeated invalid placements and termination. Then write `main` using your checked functions. Plan:
   **Player 1**
   1. print the 3 instruction lines
   2. `fleet = []`
   3. ask the type once (`new_entry`)
   4. `while new_entry != "Q":`
      - ask the rotation (once per ship, not retried)
      - ask the square (plain prompt)
      - `ship = ship_from_input(new_entry, rot, sq)`
      - `while not ok_to_place_ship_at(ship, fleet):` ask the square with `This is not a valid placement. ...`, then rebuild `ship`
      - `fleet.append(ship)`
      - ask the type again (the last line of the body)
   **Player 2**
   1. print the Player 2 instruction line
   2. `while are_unsunk_left(fleet):`
      - ask the square, split into `r`, `c`
      - `is_water` -> `Water!`
      - else `You hit ` + `ship_type(what_hit(...))`; `what_sunk` (BEFORE `update_fleet`) `!= None` -> `You sunk ...`; then `update_fleet`
   3. after the loop: `print("Game over!")`
7. Reproduce Guide page 2's full example, then the scenarios on Guide page 5. Compare the prompt order, retry behaviour, hit/sink messages and termination, not just the last line. First mismatch: ?
8. Design one run beyond the prototype's two ships and six shots. Include repeated shots, more than one rejected placement and both ship types. Write the expected interaction before running it. ?

> [!warning] Common slips
> A sinking shot produces both a hit message and a sink message. Copy prompt wording from the guide rather than inventing alternatives. Keep interactive code inside functions and leave the provided bottom-of-file main guard unchanged.

Syntactically invalid user input is outside the project's requirements. Concentrate on valid inputs that propose invalid ship placements, since those retries are required.

## Session record

- Scenario checked: all five local scenarios (`practice/battleships_main/run.py`), 5/5 pass on 19/11.
- Expected versus actual: matched after fixing the missing outer `while new_entry != "Q"`, the type prompt's indentation, `Print` to `print`, and the abbreviated retry prompt.
- Remaining failures: none locally. Not yet run in Codio itself; questions 7 and 8 still open.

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


Saved and pushed. Scenario 1's exact stdout is now in `Worksheet Battleships 10 main` under **"Check 1 — expected output"**, along with the placement decoding (why `9 0` and `5 4` were rejected) and the blank-line layout.

Nothing to fix tonight. When you write `main` tomorrow, that block is the first thing the harness will diff against, line for line.

One thing to note for tomorrow: the check compares the whole program's stdout, so the failure message tells you almost nothing when output is empty — it says "not the same" whether you're one character off or haven't started. The local harness will show the first differing line instead.

Not done: no harness written yet, and I haven't checked whether Check 2+ exist in Codio with different scenarios. Risk: if they do, they may test a battlecruiser sink, which the prototype never prints correctly (it hardcodes `"You hit a destroyer!"`) — your `ship_type` call handles it, but only if `main` uses it.

---
---


All five scenarios are saved in git, and there's now an offline runner. Committed and pushed.

**What you have for tomorrow:**

```bash
python3 practice/battleships_main/run.py
```

runs your `battleships.py` against all five and prints the **first differing line** instead of "not the same":

```
FAIL 05-various-ships  (0.01s)
line 1
  expected: 'Your turn Player 1. ...'
  got:      ''
```

(Right now everything fails at line 1, because `main()` is still the stub — expected.)

**Scoring per scenario:** several destroyers 3%, non-rotated battlecruiser 7%, rotated battlecruiser 10%, several battlecruisers 15%, various ships 20% — 55% of the project rides on `main()`.

**Why the pty:** Codio's expected output includes the typed answers echoed after each prompt. A pipe doesn't echo, so plain piped input would fail on every prompt line. The runner feeds one line per prompt on a real pty instead.

**Verified:** `01-several-destroyers` **passes** against `prototype_battleships.py`, so both my transcription and the harness are known-good. The other four fail there for the prototype's real defects — two ships hardcoded, always reads `"D"`, one retry only — which is a nice side effect: it's a working example of the four things you must not copy.

Speed: 0.01–0.02s per scenario, against the guide's 0.2s-per-input limit.

Not checked: I transcribed these by hand from your paste, so a typo is possible in the four unverified cases — the prototype only proves case 1. If one scenario fails tomorrow on a line you think is right, show me the line and I'll compare it against Codio's text again.

---
---


Realistic: **60–90 minutes**, and how it splits matters more than the total.

- **~15 min** — the question-4 trace table plus the two loops in plain words. This is the part that decides whether the rest is quick.
- **~20 min** — writing it. Three blocks: the Player 1 instruction `print`, the placement `while` loop with its retry, the firing `while` loop. Every one of the seven functions it calls is already checked, so this is assembly, not thinking.
- **~30–45 min** — chasing the five scenarios. This is where the time actually goes, and each failure is usually one specific thing: a prompt string that differs by a character, a missing blank line, a battlecruiser message, or termination printing `Game over!` one shot late.

Two things make it faster than it sounds:

- The exact prompt strings are now in `cases/*.txt` — you can read the required wording out of the store files instead of squinting at the guide in a browser.
- The harness gives you the failing line in 0.02s, so each fix is one edit away from a verdict, not a round trip to Codio.

The thing that could push it into a second session is the ordering rule, if it slips: `what_sunk` must run **before** `update_fleet`, or every sink prints `None` for a ship type and you get `You sunk !`.

Not checked: no estimate for how long Codio's own check round-trip takes — the guide implies it runs your whole program each time, so keep Codio for final confirmation and use the local runner while iterating.

---
---


Good night. Everything's pushed — `3d0aafc` for the scenarios and runner, `8a3a699` for the notes.

Tomorrow: open `Worksheet Battleships 10 main`, start at the question-4 trace table, then `python3 practice/battleships_main/run.py` after each edit.

Still uncommitted, as it was before we started: `Worksheet Battleships 04 is_sunk.md` and the untracked files in `lectures/` — not mine, so I left them.

Not checked: whether the four unverified scenario transcriptions are byte-exact for Codio; the prototype only vouches for case 1. Risk if I got one wrong: a scenario that never passes locally no matter what you write.

---
---


Git is up to date, and I've linked **Worksheet Battleships 10 main** (open it in Obsidian). It's the last piece. All seven helper functions are checked, and `main()` is still the empty stub, so every scenario fails at line 1.

Your battleships.py is in `~/Documents/Project 1/`. Check it with:
`python3 practice/battleships_main/run.py`

Start with question 4, the one-shot trace. A destroyer at `(3,4),(3,5)` already has `(3,4)` hit, and Player 2 fires at `(3,5)`.

For each of these five steps, say what it returns or prints, and whether it needs the fleet from **before** or **after** the shot is recorded:

1. Is `(3,5)` water?
2. Which ship does it hit?
3. Will the shot sink it?
4. Record the shot.
5. Are any ships still unsunk?

Fill in the table in the worksheet, or just answer in chat. When you're done, send it with `/sd`.

I haven't checked the four unverified scenario transcriptions beyond case 1. If one fails on a line you think is right, show me the line.

---
---


Yes, start from question 1. The notes from last time said to jump to question 4, but you're right that the trace is easier once you've drawn the two phases.

**Question 1:** sketch the two phases of the game.

- **Player 1's phase:** places ships.
- **Player 2's phase:** fires shots.

For each phase, tell me in plain words:

- what starts it, and
- what ends it.

Write one or two lines per phase, either in the worksheet or here. Don't write any code yet.

---
---


Here is Guide page 2, trimmed to what matters for question 1.

**Player 1 phase (placing ships)**
- The program prints the three instruction lines.
- It then loops, asking for a **type**, a **rotation** and an **anchor square**.
- If the placement is invalid, it prints `This is not a valid placement. ...` and asks for the square again. It repeats this as many times as needed.
- A valid placement is recorded, and the program asks for the next ship.
- Typing `Q` instead of a type ends the phase.

**Player 2 phase (firing)**
- The program prints the Player 2 instruction line.
- It then asks `Player 2, enter the square in the ocean you fire at:` over and over.
- After each shot it prints `Water!`, or `You hit a ...!`, plus `You sunk a ...!` if that shot sank the ship.
- When every ship has sunk, it prints `Game over!` and stops.

Your turn: for each phase, what starts it and what ends it?

---
---


Player 1 is right. The three instruction lines start the phase and `Q` ends it.

Since you're not sure about Player 2, here's a small example. The fleet is one destroyer on `(3,4)` and `(3,5)`, and Player 2 fires these shots in order:

| Shot | Message(s) printed | Ships still unsunk |
|---|---|---|
| `(0,0)` | `Water!` | 1 |
| `(3,4)` | `You hit a destroyer!` | 1 |
| `(3,5)` | `You hit a destroyer!` + `You sunk a destroyer!` | 0 |

After which shot does the program stop asking for squares? What is true about the fleet at that point?

---
---


Correct. Player 2's phase starts with the Player 2 instruction line. It ends when no ships are left unsunk, and then `Game over!` is printed. I'd write both phases into Q1 in the worksheet.

**Question 2.** Here is Player 1's first ship from the guide's example:

```
...type of the next ship...: D
...rotation of this ship: 90
...square that the anchor...: 9 0      <- invalid
This is not a valid placement. ...square...: 4 3
```

After `9 0` is rejected, which of these does the program ask again?

- the type
- the rotation
- the square

And which of the answers does it keep to use for the check on `4 3`?

---
---


Right, only the square is asked again.

Now the second half. When `4 3` is checked, the program needs the type and rotation from the first two answers. Does it ask for them again, or keep them from earlier?

Then one more step: if the retry is a loop, which of the three questions sit **inside** the loop and which sit **before** it?

---
---


Correct. The type and rotation are kept from earlier.

Now the loop question. Which of the three questions sit **inside** the retry loop, and which sit **before** it? Use this layout, with one line per question:

```
ask ...            <- before the loop or inside?
ask ...
ask ...
while the placement is not valid:
    ...
```

---
---


The three questions are the three prompts Player 1 answers for each ship:

1. **Type:** `Player 1, enter the type of the next ship or enter "Q"...`
2. **Rotation:** `Player 1, enter the rotation of this ship:`
3. **Square:** `Player 1, enter the square that the anchor of this ship occupies in the ocean:`

You've said that on a bad placement the type and rotation are kept and only the square is asked again. So which of these three sit before the `while` loop, and which sit inside it?

---
---


You're right to ask. A `for` loop runs a number of times you know in advance, like "do this 5 times". Here you don't know how many times Player 1 will get the square wrong. The guide says "as many times as necessary". The count depends on what Player 1 types, so you need a loop that keeps going until a condition is true. That is a `while` loop.

Plain words:

> keep asking for a square **while** the placement is not valid.

Type is before the loop, as you said. The loop checks the square, and the check needs the type and rotation to already be known.

Where do rotation and the square go, before the loop or inside it?

---
---


Check that against what you said earlier. A bad square doesn't make the program ask for the rotation again. So the rotation can't be inside the loop. It goes before the loop, next to the type.

The square is inside the loop, since that's what gets retried. There's a catch in the example run:

```
...enter the square that the anchor...: 9 0
This is not a valid placement. Player 1, enter the square that...: 4 3
```

The **first** time, the prompt has no `This is not a valid placement.` in front of it. A retry does. Can one `input(...)` line inside the loop print both versions? If not, what could you do about it?

---
---


Yes. Type and rotation come before the loop, and only the square question sits inside it.

The catch is still open. The first square prompt is plain, and every retry starts with `This is not a valid placement.` With only one `input(...)` line inside the loop, how could you get the plain version the first time and the longer version on retries? Say it in plain words. If you're not sure, say so and I'll show a picture.

---
---


Your idea works. You'd need a flag that remembers whether this is the first try, and an `if` that picks the prompt from it. There's also a way with no flag, so here's a picture. This is the example's square, `9 0` first and then `4 3`:

```
ask the plain prompt ............... Player 1 types 9 0
check: is 9 0 valid?  -> no
  while not valid:
    ask the long prompt ............ Player 1 types 4 3
    check: is 4 3 valid?  -> yes
  loop ends
```

| Attempt | Which prompt | Where in the code |
|---|---|---|
| 1st | plain | before the loop |
| 2nd, 3rd, ... | `This is not a valid placement. ...` | inside the loop |

Here the loop body only runs after a failed check, so the long prompt only ever appears on retries. The cost is that the check is written twice, once before the loop and once inside it.

Look at the table. If the 1st attempt is valid, does the loop body run at all, and does the long prompt print?

---
---


Correct. The check fails on the first attempt only when the square is bad, so a valid first try never prints the long prompt. That finishes question 2. Your flag idea and this layout both work, so pick the one you can explain.

**Question 3.** Player 1's ship loop first:

- How many ships can Player 1 place? Does the guide give a number?
- What makes that loop stop?

---
---


That's right. There's no fixed number, and `Q` ends the loop.

Next, the fixed limits in the prototype's `main`. I found two:

- **Ships:** it places exactly **two** ships. It's two copy-pasted blocks, both with `ship_from_input("D", ...)`.
- **Shots:** Player 2 fires with `for i in range(0,6):`, so exactly **six** shots.

You already answered the second one, since you said Player 2's phase ends after all ships have been sunk. So what condition should replace "exactly 6 shots", and which of your checked functions can tell you that?

---
---


Questions 1 to 3 are done, so on to **Part 2, the one-shot trace (question 4)**.

Here's the state. Say it's mid-game with one destroyer. It's been hit once at `(3,4)`, and Player 2 now fires at `(3,5)`:

```
fleet = [("a destroyer", {(3, 4), (3, 5)}, {(3, 4)})]
Player 2 fires at (3, 5)
```

Your functions are `is_water`, `what_hit`, `what_sunk`, `are_unsunk_left` and `update_fleet`. Each takes `(row, column, fleet)`, except `are_unsunk_left`, which takes only `fleet`.

We'll go one row at a time. **Row 1:** does this shot count as water? What does `is_water(3, 5, fleet)` return?

---
---


Correct. `(3,5)` is a ship square that hasn't been hit, so `is_water` gives `False`.

The table also has a "before or after the shot" column, so let's test it with a number. Pretend we had already recorded the shot, so the fleet looks like this:

```
fleet = [("a destroyer", {(3, 4), (3, 5)}, {(3, 4), (3, 5)})]
```

Use your `is_water` rule from lesson 5, where a square already hit counts as water. What would `is_water(3, 5, fleet)` return now? So should row 1 use the fleet **before** or **after** the shot is recorded?

---
---


You got the `True` right, but the conclusion goes the other way. Look at what `True` means here. After recording, `is_water(3, 5, fleet)` says **water**. Player 2 has just hit a ship, and the program would print `Water!`, which is wrong. So row 1 needs the fleet **before** the shot is recorded, while `(3,5)` is still an unhit ship square.

Your own rule gives the same answer for the guide's example. Firing at `(4,3)` the second time prints `Water!` because that square is already recorded as hit.

**Row 2:** which ship does the shot hit? What does `what_hit(3, 5, fleet)` return for our one-destroyer fleet, before recording? Say what it returns, and whether you'd call it before or after recording.

---
---


You have the return value right. `what_hit(3, 5, fleet)` returns the destroyer ship, which is the whole tuple. Your question about when to call it needs a number check, like the last one. Here is your `what_hit` condition:

```python
if (row, column) in ship[1] and (row, column) not in ship[2] and not is_sunk(ship):
```

Use the fleet **after** recording, where `ship[2]` is already `{(3, 4), (3, 5)}` and the ship is sunk. With `(row, column) = (3, 5)`, take the three parts one at a time:

- Is `(3, 5)` in `ship[1]`?
- Is `(3, 5)` **not** in `ship[2]`?
- Is `not is_sunk(ship)` true?

So would `what_hit` still return the ship after recording? Then say whether to call it before or after.

---
---


Sorry, I put too much into one message. The `if` line is three yes/no questions joined by `and`. All three must be yes for `what_hit` to return the ship:

| # | In the code | In plain words |
|---|---|---|
| 1 | `(row, column) in ship[1]` | is the shot square one of the ship's squares? |
| 2 | `(row, column) not in ship[2]` | has that square **not** been hit yet? |
| 3 | `not is_sunk(ship)` | is the ship still afloat? |

Take it after recording, where the ship is `("a destroyer", {(3,4),(3,5)}, {(3,4),(3,5)})` and the shot is `(3, 5)`. Just fill in row 2:

**Row 2:** has `(3, 5)` not been hit yet? Yes or no?

---
---


Not quite. Look at the set in the third slot after recording:

```
ship[2] = {(3, 4), (3, 5)}      <- the squares hit so far
```

The shot is `(3, 5)`. Is `(3, 5)` in that set? So has it been hit already, or not yet?

---
---


It's the other way round. `ship[2]` is the set of squares **already hit**, so being in it means "already hit", not "not yet". Here is the ship after recording:

```
square:    (3,4)   (3,5)
ship[1]:    yes     yes     <- the ship's squares
ship[2]:    yes     yes     <- hit squares
```

`(3, 5)` is in `ship[2]`, so it **has** been hit. Condition 2 is `not in ship[2]`, which is **False**. One false part makes the whole `and` false, so `what_hit` returns `None` after recording.

That gives the same rule as row 1: **before** recording. `what_hit` only finds a hit that hasn't been recorded yet.

If this has gotten tangled, we can pause here and I'll save where we stopped. Or carry on with **row 3**: does this shot sink the ship? Which of your functions answers that, and does it need the fleet before or after the shot?

---
---


Okay, we'll keep going. Rows 1 to 3 all follow one pattern, so this should speed up.

**Row 3:** does this shot sink the ship? The function for that is `what_sunk(3, 5, fleet)`. Look at its first `if` line, the same three-part condition as `what_hit`:

```python
if (row, column) in ship[1] and (row, column) not in ship[2] and not is_sunk(ship):
```

After recording, `(3, 5)` is in `ship[2]`, as we just saw. So does `what_sunk` find the ship after recording, or does it return `None`?

Say that, and whether it goes before or after recording.

---
---


Not quite, and `is_sunk` isn't the deciding part. After recording, the `and` chain stops at the **second** question:

| Part | After recording |
|---|---|
| `(3,5) in ship[1]` | yes |
| `(3,5) not in ship[2]` | **no**, it's already in the hit set |
| `not is_sunk(ship)` | never reached; the `and` has already failed |

So `what_sunk` returns `None` after recording. Look inside it too: it builds a temporary copy of the ship, adds the shot to the copy (`temp_hits.add`), and asks `is_sunk` about the copy. It does the recording step itself, so it needs the fleet from **before** your real recording. If you record first, the shot gets added twice.

So rows 1, 2 and 3 (`is_water`, `what_hit`, `what_sunk`) all go **before** recording. Row 4 is "record the shot", which is `update_fleet`. Row 5 is `are_unsunk_left`.

Put all five in the order you'd call them in `main`, using the function names.

---
---


Yes, that's the order, and your reason is right: the first failed condition in an `and` chain ends it. Rows 1 to 3 come before recording, then record, then check what's left.

**Question 5.** The messages for our sinking shot at `(3, 5)`, using the exact wording from the guide:

- What lines does Player 2 see?
- Which function gives you the word `destroyer`, and what do you pass it?

Also, what happens if Player 2 fires at `(3, 5)` again afterwards?

---
---


Yes. `ship_type(ship)` takes the ship and returns the word. Your code stores it as `"a destroyer"`, with the "a" already included. So the text needs no extra "a".

You weren't sure about the lines, so here's the guide's example. It's the same kind of sinking shot, the second destroyer's last square:

```
Player 2, enter the square in the ocean you fire at: 4 3
You hit a destroyer!
You sunk a destroyer!
```

Two lines come from one shot. Now fill in which function supplies what:

| Line printed | Needs the ship from which function? |
|---|---|
| `You hit a destroyer!` | ? |
| `You sunk a destroyer!` | ? |

And for water, what single line appears?

---
---


Yes, `You sunk a destroyer!` comes from `what_sunk`. It returns the ship if this shot sinks it, and `None` if not.

Now the first row. Which function gives you the ship for `You hit a destroyer!`? We used it in row 2, and it returns the ship that's been hit.

---
---


Right. `what_hit` supplies the `You hit ...` line.

Now the last part of question 5, which is the repeated shot. The ship is sunk and recorded, with `ship[2] = {(3, 4), (3, 5)}`, and Player 2 fires at `(3, 5)` again. What does `is_water(3, 5, fleet)` return, and so what line does Player 2 see?

---
---


Correct. A repeated shot is `Water!`, and your `is_water` already handles it.

**Question 6.** Outline the loops in plain words, then we write `main`. Start with **Player 1's phase**, as a list of steps:

1. Print the three instruction lines.
2. Start with an empty fleet.
3. ...and so on, until `Q`.

The pieces to fit in are:

- asking the type
- asking the rotation
- asking the square
- the retry loop we just designed
- recording the ship (hint: `ok_to_place_ship_at` and `ship_from_input` are in the toolbox)
- asking for the next type

Write the steps in plain English, not code. It's fine to leave a step as `?`.

---
---


That's a good outline. The order is right: instructions, empty fleet, type, rotation, square, retry loop, record, next type, repeat until `Q`. Two small notes:

- Your outer loop is the same shape as the square loop. Ask the type once before it, and ask again at the end of each pass.
- The loop ends on `"Q"`, a **string** the player types, so compare against `"Q"`.

One detail for the retry loop: `ok_to_place_ship_at(ship, fleet)` takes a **ship**, not a square string. But all Player 1 has typed is `"D"`, `"90"` and `"9 0"`. What do you have to do with those typed strings before you can check a placement, and which function does it?

---
---


Yes. `ship_from_input(type, rotation, square_string)` turns the three typed strings into a ship, and then `ok_to_place_ship_at(ship, fleet)` checks it. Since each retry types a new square, you rebuild the ship from the new square each time and check it again.

Now **Player 2's phase**, in plain words, using what we've worked out. The pieces are:

- the Player 2 instruction line
- the shot prompt
- row 1 to row 5 in their order
- the three messages
- what keeps the loop going

You can leave something as `?` if you're unsure.

---
---


The plan is right apart from one flip. `are_unsunk_left(fleet)` returns `True` while ships are still afloat. So the loop runs **while** it is `True` and stops when it becomes `False`. `Game over!` prints after the loop ends.

Two things to watch while writing:

- The shot is typed as a string like `"5 3"`. You need two ints for the row and column. You did this in `ship_from_input` with `.split()` and `int(...)`.
- The messages go in order: either `Water!`, or `You hit ...!` followed, only if `what_sunk` isn't `None`, by `You sunk ...!`. Remember that `what_sunk` and `what_hit` must run before `update_fleet`.

You write `main()` in `~/Documents/Project 1/battleships.py`, replacing the docstring-only stub. Don't touch the last line of the file. Then run:

```bash
python3 practice/battleships_main/run.py
```

Tell me when you've run it, or send me what it prints. I'll give you the first mismatch, not a fix. I won't write `main` for you.

---
---


This is the course's own example, so using it as a base is fair. Copy the whole `main` into your `battleships.py` yourself, including the long instruction `print`, so the exact wording comes across. Then we fix its defects one at a time. It's close to your plan but wrong in these places:

| # | Prototype | Problem |
|---|---|---|
| 1 | `ship_from_input("D", ...)` | type hardcoded to `"D"`; it ignores `new_entry` |
| 2 | two copy-pasted ship blocks | should be a loop that ends on `"Q"` |
| 3 | `if ok_to_place...: else:` | only one retry, and the retry is never checked |
| 4 | `for i in range(0,6)` | exactly 6 shots |
| 5 | `print("You hit a destroyer!")` | always says destroyer |
| 6 | `"Game over!"` inside the `for` | printed in the wrong place |

We'll start with Player 2, the smaller one. It has fixes 4, 5 and 6.

**Fix 4.** Here are the two lines to change:

```python
for i in range(0,6):
    if are_unsunk_left(fleet):
```

Using what we said about `are_unsunk_left`, what single line replaces both of them? You only need the loop line, not the whole block.

---
---


Yes. `while are_unsunk_left(fleet):` is the line. `== True` works but isn't needed, because the function already returns a `True` or `False` that `while` can use directly.

Fix 6 follows from that. With the `while`, the loop ends by itself when no ships are left, so `Game over!` goes **after** the loop, once, and the `else:` branch goes away.

**Fix 5.** This line always says destroyer:

```python
if what_hit(r, c, fleet)!=None:
    print("You hit a destroyer!")
```

You already know how the `sunk` line below it builds its text from `ship_type(...)`. How would you rewrite the `print` so it uses the real type of the ship that was hit?

---
---


Python has no `printf`. You have two ways to build a string, and the prototype already uses one. This line is the pattern:

```python
print("You sunk "+ship_type(what_sunk(r, c, fleet)) + "!")
```

It joins three pieces with `+`:

1. `"You sunk "`
2. the ship's type
3. `"!"`

Write the `hit` version the same way. The pieces are `"You hit "`, then `ship_type(...)` of the ship that `what_hit(r, c, fleet)` returns, then `"!"`. Type the full `print` line.

---
---


Correct, that's fix 5. Make fixes 4, 5 and 6 in your file now. Player 2's block should end up as:

- `while are_unsunk_left(fleet):`, with the shot prompt and the water and hit branches inside it
- your new `hit` line
- the `sunk` line and `update_fleet`, in the order we agreed
- `print("Game over!")` after the loop, not inside it

Now **fixes 1 and 2, Player 1's outer loop**. Right now the prototype asks:

```python
new_entry = input('Player 1, enter the type of the next ship or enter "Q" ...: ')
```

once before each ship block. You said the type is asked once before the loop, and again at the end of each pass. What `while` line goes on the outer loop so it stops when Player 1 types `Q`? It's a condition on `new_entry`.

---
---


Correct. The `while` condition already does that check before every shot, so the `if are_unsunk_left(fleet):` line and its `else:` both go. Move the body of the block one indent left so it sits directly under the `while`.

Back to the outer loop for Player 1. What `while` line stops when `new_entry` is `"Q"`?

---
---


Most of it is right. The `while`, the `hit` line, the `sunk` line and the order of `what_sunk` before `update_fleet` are all correct. Two things are left:

1. **Line 163: a leftover `else:`.** It sits next to `if is_water(...)`, which already has its own `else:`, so Python can't read the file. That's a `SyntaxError`, and it's why the runner's line 1 shows a traceback instead of the instruction text. It belonged to the old `if are_unsunk_left`, which is gone. Delete lines 163 and 164.
2. **`Game over!` is still missing.** Add `print("Game over!")` after the loop, indented to the same level as the `while`, so it runs once.

Two optional notes:

- Lines 155 and 158 repeat `int(sq_str[0])` and `int(sq_str[1])`, but you already have `r` and `c`. You can write `is_water(r, c, fleet)`.
- The `if what_hit(...) != None:` check is always true inside the `else`. It's harmless, so leave it.

Fix those two things, run `python3 practice/battleships_main/run.py` again, and tell me the new line 1. Player 1 isn't finished yet, so the cases will still fail early. But line 1 should now show the instruction text.

---
---


Yes, that's the point of building and checking them one by one. Here's where each one belongs in `main`:

| Function | Used in `main`? |
|---|---|
| `ship_from_input` | Player 1: builds the ship from the typed strings |
| `ok_to_place_ship_at` | Player 1: the retry check |
| `is_water` | Player 2: water or not |
| `what_hit` | Player 2: the `hit` line |
| `what_sunk` | Player 2: the `sunk` line |
| `update_fleet` | Player 2: record the shot |
| `are_unsunk_left` | Player 2: the loop condition |
| `ship_type` | the text of both messages |
| `is_sunk` | not directly. The other functions call it for you |

So Player 2 already uses everything it can. The one cleanup is `is_water(r, c, fleet)` in place of the two `int(sq_str[...])` calls, because `r` and `c` already hold those values.

Now fix the leftover `else:` and add `Game over!`, then back to Player 1. What `while` line stops the outer loop when `new_entry` is `"Q"`?

---
---


This is your Player 2 block with the three fixes applied. It's here to compare against, so type it into your file yourself:

```python
  #Player 2
  print('\nYour turn Player 2. When entering a square, first type row and then column, e.g. "6 3". Both numbers must be between 0 and 9.\n')

  while are_unsunk_left(fleet):
    sq_inp = input("Player 2, enter the square in the ocean you fire at: ")
    sq_str = sq_inp.split()
    (r, c) = (int(sq_str[0]), int(sq_str[1]))
    if is_water(r, c, fleet):
      print("Water!")
    else:
      print("You hit " + ship_type(what_hit(r, c, fleet)) + "!")
      if what_sunk(r, c, fleet) != None:
        print("You sunk " + ship_type(what_sunk(r, c, fleet)) + "!")
      fleet = update_fleet(r, c, fleet)

  print("Game over!")
```

The differences from yours:

- `else:` on line 163 is gone, and `print("Game over!")` sits after the loop.
- `is_water(r, c, fleet)` uses `r` and `c`.
- The `if what_hit(...) != None:` guard is removed. In the `else` branch the square isn't water, so `what_hit` always finds a ship.

The `sunk` check stays, because most shots hit without sinking.

Now Player 1. What `while` line stops the outer loop when `new_entry` is `"Q"`?

---
---


Player 2 now matches the version I showed, apart from one typo: **line 162 has `Print("Game over!")` with a capital P.** Python is case-sensitive, so it must be `print`. That's why case 1 fails at line 29. It expected `Game over!` and got a traceback, which is the `NameError` for `Print`. Fix that one letter.

Everything before it works. Case 1 got through all of Player 2's shots, and the first 28 lines matched. Player 2's logic is done.

Case 2 now fails at line 9, which is Player 1's retry. It prints the next type prompt where the `This is not a valid placement.` retry belongs. That's fix 3, so it fits.

On to Player 1. What `while` line stops the outer loop when `new_entry` is `"Q"`?

---
---


First, fix the capital `P` in `Print`. Then the question again, in plain words:

> keep placing ships **while** the type the player typed is **not** `"Q"`.

Turn that into a Python condition on `new_entry`. Write the one line.

---
---


That's the right idea. Two fixes:

- The variable is `new_entry`. `input` is the function that reads the typing, so it can't hold the answer.
- `Q` needs quotes, because it's a string: `"Q"`.

So the line is:

```python
while new_entry != "Q":
```

Before this loop, the first `new_entry = input(...)` stays, so the first type is asked once. Inside the loop you handle one ship, then ask the type again at the very end of the body.

Now what goes **inside** the loop, in order? Using the prototype lines, what are the first two lines inside, before the retry part?

---
---


I've recorded the plan in **Worksheet Battleships 10 main**. It covers the answers to questions 1, 2, 3 and 5, the filled-in trace table, and the full plan in question 6.

**Player 1 loop, in order**
1. Print the 3 instruction lines.
2. `fleet = []`
3. Ask the type once, into `new_entry`.
4. `while new_entry != "Q":`
   - Ask the rotation.
   - Ask the square with the plain prompt.
   - `ship = ship_from_input(new_entry, rot, sq)`
   - `while not ok_to_place_ship_at(ship, fleet):` ask the square with the `This is not a valid placement. ...` prompt, then rebuild `ship`.
   - `fleet.append(ship)`
   - Ask the type again, as the last line of the body.

Back to the question I asked earlier. The first line inside the `while new_entry != "Q":` loop is asking for the rotation. What is the second line inside the loop, still before the retry part?

---
---


Here's a picture. It's one ship from the guide's example, with each prompt numbered in the order it appears:

```
(A) ...enter the type of the next ship...: D                <- asked before the loop
    while new_entry != "Q":                                 <- loop starts
(B)     ...enter the rotation of this ship: 90
(C)     ...enter the square that the anchor...: 9 0
(D)     This is not a valid placement. ...square...: 4 3    <- retry only
(E)     ...enter the type of the next ship...: D            <- end of the body
```

Lines B, C, D and E are what Player 1 sees inside the loop, in that order. Line B is the rotation, which you gave. Line C is the plain square prompt, line D is the retry, and line E asks the type again.

So the second line inside the loop is **C**, asking for the square. In the prototype, which line is that? It's the one that starts with `sq = input(`.

Now line D, the retry. This is the part you were unsure about earlier. In plain words, what condition makes the retry prompt run?

---
---


Correct. The retry runs when `ok_to_place_ship_at` is `False`. As a `while` condition, `not ok_to_place_ship_at(ship, fleet)` does the same job. You can also write `== False`, but `not` is neater.

One catch is what `ship` is at that point. You can only check a placement once you've built the ship. In the prototype the line right after the square is:

```python
ship = ship_from_input("D", rot, sq)
```

That has the hardcoded `"D"` from fix 1. What goes in its place, using the type the player typed? And then write the `while` line for the retry.

---
---


Not `ship_type`. That function takes a **ship**, and the ship doesn't exist yet, since this line is the one that builds it. The type is simply what the player typed, which is already stored in `new_entry`. So `"D"` becomes `new_entry`.

Now the clue for the `while`. Replace this whole block in the prototype, from the `if` down to the last `fleet.append(ship)`:

```python
if ok_to_place_ship_at(ship, fleet):
    fleet.append(ship)
else:
    sq = input("This is not a valid placement. ...")
    ship = ship_from_input("D", rot, sq)
    fleet.append(ship)
```

It becomes two parts:

1. A `while` loop whose body is the two lines that were inside the `else:`, asking the square again and rebuilding the ship, with the type fixed as above.
2. One `fleet.append(ship)` after the loop, because by then the ship is valid.

Write the `while` line and its two body lines.

---
---


The `while` shape is right: `while not ok_to_place_ship_at(ship, fleet):` with the two body lines. The runner's first mismatch is line 8, and there are four things to fix in total.

1. **The retry prompt is cut off.** You wrote `"This is not a valid placement. ..."`, with literal dots. It needs the full text:
   `This is not a valid placement. Player 1, enter the square that the anchor of this ship occupies in the ocean: `. That's the one line 8 is complaining about.
2. **The rebuilt ship's first argument is wrong.** `ship_from_input(ship_from_input, rot, sq)` passes the function to itself. The type is `new_entry`.
3. **The `"D"` on the line above the `while` is still there.** It's the first `ship = ship_from_input("D", rot, sq)`. Change it to `new_entry` too.
4. **The `fleet.append(ship)` is missing.** After the `while` loop ends, the ship is valid, so add one `fleet.append(ship)` after it. Without it, the fleet stays empty and Player 2's `while are_unsunk_left(fleet)` never runs.

The outer `while new_entry != "Q":` loop is not wrapped around any of this yet. That's the next step, and we'll wrap it after these four are fixed.

Make fixes 1 to 4 and run the runner again. Case 1 should get further than line 8. Tell me what its first mismatch is.

---
---


Sorry, that was a lot at once. Here are the lines you wrote, then the same lines corrected, with each change marked by a number. This is only the one ship block, not the whole file.

**What you wrote** (lines 122 to 127 of your file):

```python
ship = ship_from_input("D", rot, sq)
while not ok_to_place_ship_at(ship, fleet):
  sq = input("This is not a valid placement. ...")
  ship = ship_from_input(ship_from_input, rot, sq)
new_entry = input('Player 1, enter the type of the next ship ...')
```

**Corrected:**

```python
ship = ship_from_input(new_entry, rot, sq)                        # 3: "D" becomes new_entry
while not ok_to_place_ship_at(ship, fleet):
  sq = input("This is not a valid placement. Player 1, enter the square that the anchor of this ship occupies in the ocean: ")   # 1: full text
  ship = ship_from_input(new_entry, rot, sq)                      # 2: new_entry, not the function
fleet.append(ship)                                                # 4: new line, record the ship
new_entry = input('Player 1, enter the type of the next ship ...')
```

Everything else is the same. Four changes: `"D"` to `new_entry`, `...` to the full prompt, the function name to `new_entry`, and one new `fleet.append(ship)` line.

Apply those to your file and run the runner. Then tell me what the first mismatch is.

---
---


The failure is my fault. In the corrected block I abbreviated the last line as `'Player 1, enter the type of the next ship ...'`, and you copied it exactly. So your file now has the abbreviated prompt **and** the full one right under it, which asks for the type twice.

**Fix:** delete the abbreviated line. It's line 128, the one that ends in `...')`. The full prompt on the next line stays.

The good news is that your ship block is right. Lines 1 to 8 of the output now match, up to the retry and the new `fleet.append`. The runner's failures now start at that duplicate prompt.

After the fix, the old second-ship block (the `if` and `else` one with `"D"`) is the next thing to remove. Instead of copy-pasting a ship block, the outer loop will repeat it.

Delete line 128 and run the runner. Then tell me: does case 1 get past line 9?

---
---


Case 1 passes. It's the first of the five, so that's 1/5.

Cases 2 to 5 fail for the reason we expected. The leftover second ship block still has the hardcoded `"D"` and the one-shot retry, and your code stops asking for ships after two. That's what the outer loop fixes.

Here's the current Player 1 shape. The first ship is the good one, and the second block is the copy-paste:

```python
fleet = []
new_entry = input(type prompt)                    # ask the type once
rot = input(...)
sq = input(...)
ship = ship_from_input(new_entry, rot, sq)
while not ok_to_place_ship_at(ship, fleet): ...
fleet.append(ship)
new_entry = input(type prompt)                    # type again
rot = input(...)                                  # <- second block starts here
...
new_entry = input(type prompt)                    # <- and ends here
```

Do these two steps:

1. Delete the second block, from `rot = input(...)` after the second type prompt down to the last `new_entry = input(...)` before `#Player 2`. Keep the first `new_entry = input(...)` that asks the type once, and the first ship block.
2. Wrap the one good block in `while new_entry != "Q":`. The block runs from `rot = input(...)` through `fleet.append(ship)` and the `new_entry = input(...)` that follows it. Indent that whole block two more spaces.

After that, where does `new_entry = input(type prompt)` sit, before the `while` or inside it? Tell me both, then run the runner.

---
---


Yes, the hardcoded blocks go away. The loop repeats the one good block. You said the type prompt sits inside the `while`, and that's half right. There are two of them:

- **One before the loop**, asked once. It gives `new_entry` a value, so the `while new_entry != "Q":` test has something to check the first time.
- **One at the end of the loop body**, the last line inside the loop. It asks for the next ship's type, or `Q`.

Without the first one, `new_entry` doesn't exist when the loop starts, and Python raises a `NameError`.

Make the changes (delete the second block and wrap the first). Then run:

```bash
python3 practice/battleships_main/run.py
```

Tell me the score and the first mismatch.

---
---


You're close. You deleted the second block, so that part is done. Two things are still off, and both are about **indentation**, meaning which loop each line belongs to.

1. **The outer `while new_entry != "Q":` isn't there yet.** Nothing repeats the ship block, so Player 1 only gets one ship.
2. **The `new_entry = input(type prompt)` is indented inside the retry loop.** It sits under `ship = ship_from_input(...)`, so the type is asked after every *wrong* square, not once per ship. That's why case 2 shows the type prompt where the retry prompt belongs.

Here's the shape with the nesting made visible. The dots are lines you already have:

```python
fleet = []
new_entry = input(type prompt)                  # level 1: once, before everything
while new_entry != "Q":                         # level 1: the OUTER loop
    rot = input(...)                            # level 2: inside the outer loop
    sq = input(...)                             # level 2
    ship = ship_from_input(new_entry, rot, sq)  # level 2
    while not ok_to_place_ship_at(ship, fleet): # level 2: the RETRY loop
        sq = input(retry prompt)                # level 3: inside the retry loop
        ship = ship_from_input(new_entry, rot, sq)   # level 3
    fleet.append(ship)                          # level 2: back out of the retry loop
    new_entry = input(type prompt)              # level 2: LAST line of the outer body
```

Compare it with your file, line by line:

- Add the outer `while` line.
- Indent `rot`, `sq`, `ship`, the retry `while` and `fleet.append` one more level, so they sit under it.
- Move `new_entry = input(...)` out of the retry loop. It becomes the last line of the outer body, at the same indent as `fleet.append(ship)`.

Make those changes and run the runner. Tell me the score.

---
---


`main()` passes all five local scenarios, and the notes are pushed (`8f0ae0f`). You wrote it from the plan, with the prototype as the base.

**Still to do**
1. **Codio's own check.** The local runner uses my hand-copied versions of the scenarios. Paste `battleships.py` into Codio and run its check. If a scenario fails there, show me the line.
2. **Tidy the comments.** The `# 3: ...`, `# 2: ...` and `# 4: ...` notes I put in the code are scaffolding. Delete them before you submit.
3. **Questions 7 and 8 in the worksheet.** Question 8 asks for a run beyond the prototype: repeated shots, several rejected placements, both ship types. Write the expected output first, then run it.

**Slips to remember**
- `Print` with a capital P.
- Copying a `...` abbreviation literally into the code.
- Indentation: the type prompt went inside the retry loop instead of at the end of the ship loop.
- `ship[2]` is the set of squares already hit.
- `what_sunk` works on its own copy of the ship, so call it before `update_fleet`.

**Not committed**
- `Worksheet Battleships 04 is_sunk.md`, `config/course.md` and the Data Science and `lectures/` files were already modified or untracked before this session, so I left them alone.

---
---


Here's my honest read, based mostly on today's session and the progress notes.

**What went well**
- You got all seven helper functions checked and passing before touching `main()`, and that's why `main()` took one session. When it was time to assemble, nothing underneath was shaky.
- You asked good questions at the right moments. "Should we not start from question 1?" and "why a while loop?" were both right, and so was asking me to check Player 2 before moving on. You didn't just accept my plan.
- Your plan for both phases was correct in order and in logic, in your own words. Using the prototype as a base was a sound call.
- You ended up with the right fix for the retry loop (`while not ok_to_place_ship_at(...)`) after one hint.

**Where you're still shaky**
- **"Before or after the shot is recorded."** You answered "after" three times in a row (`is_water`, `what_hit`, `what_sunk`) before it clicked. What fixed it was tracing the actual `and` condition with the real values, not reasoning about it in general. Do that first whenever you're unsure.
- **Reading a data structure.** You took `ship[2]` to mean "not yet hit", but it's the set of hits. Say what each slot of the ship tuple holds out loud before reasoning with it.
- **Nesting and indentation.** The type prompt ended up in the wrong loop, and the outer loop was missing. Loop-inside-loop needs more practice.
- **Guessing instead of tracing.** "I think" came up often. When the question is "what does this do?", the answer is usually in running the code on a small number, not in a hunch.

**One caveat.** I gave you a lot of scaffolding: the nesting skeleton, the corrected blocks, and the finished Player 2 block. You wrote the code and fixed it, but I'd call this guided work, not independent work. The real test is a similar `main()` from a blank page.

**What I haven't checked:** whether it passes in Codio, and how you'd do on a different multi-loop function without the support.

---
---


No, I don't remember them. Each session starts fresh for me, and I have no recollection of the earlier ones. Today I only had the repo, meaning the notes, commit history and your files, plus the progress notes I read.

From those, this is what I can tell you about the project:

- **9 Nov:** the Battleships project was set up and `ship_type` was your first function.
- **15 Nov:** `ship_from_input` passed 5/5 and `ok_to_place_ship_at` passed 10/10. The notes record slips there like `=` versus `==` and a `return True` indented inside the `for`.
- **16 to 18 Nov:** `is_sunk`, `is_water`, `what_hit`, `what_sunk`, `are_unsunk_left` and `update_fleet` were done.
- **18 Nov:** the offline runner and the five scenarios were built.
- **19 Nov (today):** `main()`.

I can't tell you what was said in those sessions, how you reasoned, or what you got stuck on, apart from what the progress notes happened to record. When I called you "shaky" on nested loops and state, I was judging from today and the written slips. I didn't have the full history. If one of those slips is wrong, the notes could be wrong too.

---
---


Done. It's pushed as `a520962`.

**What's now recorded**
- **The rule.** `config/learning-philosophy.md` now has step 5b in the start-of-session steps. For a big project, the end-of-session record also includes a rating in a `## Session ratings` table in that module's `00 Progress.md`. Each row has what was built, what you did independently, what needed hints or scaffolding and how much, the slips, and evidence. Since I don't remember earlier sessions, the rule says to rate only what happened and to say what I couldn't see. It also says to be honest, not encouraging.
- **Today's row.** It's in the Programming `00 Progress.md`. The earlier sessions (9 to 18 Nov) are marked as unrated.

I haven't checked how the table reads in Obsidian. It's wide, so a long row may be awkward to read.

---
---
