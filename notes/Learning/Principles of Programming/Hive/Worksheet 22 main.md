---
topic: "Hive project — main (parse_move, save_and_quit, main)"
lecture: "split/strip [[08 Dictionaries, tuples and strings]] (00:31:10); slicing [[07 Lists and sets]] (00:11:57); while loop [[04 Loops]] (00:03:02); try/except [[29 Modules and exceptions]] (00:11:27 to 00:20:15); input [[02 Variables, assignment, input and output]] (00:13:35)"
source: "Project brief: Requirements (play rounds), Indication of moves, main"
format: "cut depth (project-2 Schedule): one case → skeleton → tests table"
---
# Worksheet 22 — main
Back to [[project-2]] · previous: [[Worksheet 21 endgame]]
Module hint (24/12): *main coordinates the functions you already wrote. Stages: load and display, White's input (move / PASS / QUIT), Black's move or pass, game-over check, repeat. Helper functions are allowed.*
## 0. The plan: two helpers, then main in stages
| step | what | tests? |
|---|---|---|
| A | `parse_move(s, B)`: turn White's typed text into `(piece, steps)`, or `None` | **5 tests** |
| B | `save_and_quit(B)`: ask a file name, save, confirm | no (like `save_board`, it only talks to the user and a file) |
| C | `main` stage 1: load and display the board | exempt (brief) |
| D | `main` stage 2: White's input | exempt |
| E | `main` stage 3 and 4: Black's turn, game-over checks | exempt |
| F | `main` stage 5: the round loop | exempt |
The brief exempts `main` from tests. The helpers are my choice, not the module's: `parse_move` gets tests because it is the only new logic that can be tested without typing at a keyboard.
## 1. Step A — `parse_move`
**Plain words:** White types `S1 /S2 S2\ /q1`. The function splits it into words, finds the piece named by the first word, turns each other word into a cell, and checks the move is legal. If *anything* is wrong (too few words, a name that doesn't exist, a black piece, nonsense, an illegal path) it answers `None`. It never crashes.
**One case (the brief's example, `board_examp.txt`):**
| word | meaning | result |
|---|---|---|
| `S1` | the first white spider (bottom row) | the piece at `(-1,-1)` |
| `/S2` | south-west of `S2` (at `(0,0)`) | cell `(0,-1)` |
| `S2\` | south-east of `S2` | cell `(1,-1)` |
| `/q1` | south-west of `q1` (at `(1,1)`) | cell `(1,0)` |
Four words in: one piece plus three steps. The answer is `(S1, [(0,-1), (1,-1), (1,0)])`.
**Skeleton — type it into `hive.py` above `main`, fill the `?`:**
```python
def parse_move(s: str, B: Board) -> tuple[Piece, Steps] | None:
  words = s.split()
  if len(words) < ?1:
    return None
  try:
    p = get_piece(words[0], B)
    steps = [rel2coords(w, B) for w in ?2]
  except (ValueError, IndexError):
    return None
  if p == None or p.side == ?3 or None in steps:
    return None
  if p.can_follow_steps(steps, B):
    return (p, steps)
  return None
```
- `?1`: at least a piece **and** one step. How many words is the smallest valid move?
- `?2`: all the words **except the first** (the first names the piece).
- `?3`: the side of a piece White may **not** move.
- `try/except`: `get_piece` and `rel2coords` crash on text like `''` or `S` or `Sx` (`int('')` raises `ValueError`, `s[0]` on an empty string raises `IndexError`). This closes the open item from Worksheet 13.
> [!note] Not from the lecture
> `None in steps` (membership test on a list) is used in the lectures only in passing; I have not checked a timestamp. Putting two exception names in one `except (A, B)` is also not shown in the recording.
## 2. Tests for `parse_move` — calls picked, you fill "expected"
Board `B1` from the brief's example file: `board_examp.txt`, which is `S -1 -1`, `q 1 1`, `S 0 0`, `s 0 1`, `Q -1 0` (built as `read_board('board_examp.txt')` or by hand).
| # | call | expected |
|---|---|---|
| 1 | `parse_move("S1 /S2 S2\\ /q1", B)` (the brief's legal move) | ? |
| 2 | `parse_move("S1 /S2 S2\\", B)` (the brief's *illegal* move: only two steps) | ? |
| 3 | `parse_move("", B)` (empty input) | ? |
| 4 | `parse_move("s1 /S1", B)` (black piece) | ? |
| 5 | `parse_move("S9 /S1", B)` (no such piece) | ? |
(In row 1, a legal answer is a pair, so you can't write it as one name. Use `parse_move(...) != None`, or compare with `(piece, steps)` if you know the cells.)
## 3. Plan change (24/12): no `save_and_quit` helper
Learner asked whether the helpers are needed. They are not (the module only *allows* them; `main` is exempt from tests). Saving goes inside `main`, with the `try/except` kept inline. `parse_move` stays (tested).
## 4. Block 1 — load and display (done)
```python
def main() -> None:
  prompt = "File name for initial configuration: "
  while True:
    name = input(prompt)
    if name == "QUIT":
      return
    try:
      B = read_board(name)
      break
    except (IOError, ValueError):
      prompt = "This is not a valid file. File name for initial configuration: "
  print("The initial configuration is:")
  print(conf2str(B), end='')
```
`?1 = "QUIT"` was looked up in the brief, not worked out (learner guessed `''` twice).
## 5. Block 2 — White's turn (next; skeleton given, first blank `?1` open)
```python
  while True:
    white_passed = False
    prompt = "Next move of White: "
    while True:
      line = input(prompt)
      if line == "QUIT":
        while True:
          name = input("File name to store the configuration: ")
          try:
            save_board(name, B)
            print("The game configuration saved.")
            return
          except (?1, ValueError):
            print("Could not save to that file.")
      elif line == "PASS":
        if ?2:
          prompt = "You cannot pass. Next move of White: "
        else:
          white_passed = True
          break
      else:
        move = parse_move(line, B)
        if move == None:
          prompt = "This is not a legal move. Next move of White: "
        else:
          p, steps = move
          B = p.move_to(steps[?3][0], steps[?3][1], B)
          print("The configuration after White's move is:")
          print(conf2str(B), end='')
          break
```
- `?1`: the error opening an unwritable file raises (same name as Block 1). Answer: `IOError`.
- `?2`: condition meaning "White can still move" (`exists_white_move(B)`).
- `?3`: index of the last step, the destination (`-1`).
- Black does not move yet, so this loop just asks White again — temporary, for testing.
## 6. Block 3 — Black's turn, game-over checks, pass rules (after Block 2)
Not built yet. Reference version run on the brief's example matched it line for line (output, `q1 s1/`, save file).
## Done
- 24/12 evening: worksheet built. `parse_move` typed with blanks `?1 = 2`, `?2 = words[1:]`, `?3 = False` (first answer `True`, corrected by checking the `if` rejects when true).
- Slips: `words = s.strip()` instead of `s.split()` (words was then a string); `p.side != False` instead of `== False`; first assert compared the steps only, not the pair `(piece, steps)`.
- A pasted review found two real gaps: a step described relative to the moving piece was accepted (`S1 S1- S2\ /q1`, forbidden by the brief), and `get_piece` treated any letter that was not S/s as a queen (`x1` became `q1`). Fixed: guard at the top of `get_piece` (`len(s) < 2 or s[0] not in [...] or not s[1:].isdigit()`) and `p in refs` in `parse_move`. The review's other point (missing `=`) was out of date.
- Tests: `test_parse_move` 7 asserts, `test_get_piece` 6; mutation-checked (removing either fix makes tests fail). `python -m pytest`: **19 passed**.
- Block 1 of `main` typed. One slip: `IOEError` for `IOError` (crashed only on a bad file name, because Python looks the name up when the error happens). Fixed. Still to add: `-> None` on `def main()`.
- Paused 24/12 late evening; resume Friday morning at Block 2, question `?1`.


Pausing here is the right call. Everything is saved and pushed (`50dcd31`).

**Where we are:**
- All 19 tests pass.
- Every required function is done except `main`.
- `parse_move` is done and tested. The review caught two real bugs in it, and both are fixed and covered by tests.
- Block 1 of `main` (load and display) works on good files, bad files, blank lines and `QUIT`.

**Friday morning, in this order:**
1. Block 2, White's turn. The skeleton is in Worksheet 22 §5, and the first question is `?1`. It's the same exception name you used in Block 1.
2. Block 3, Black's turn, the game-over checks and the pass rules.
3. Run the brief's example and the bad inputs, then copy to Codio. Add `-> None` to `def main()` and fix the missing space at line 197.

I estimate about 1.5 hours, which is a guess. The deadline is Sunday 3 January, so you have nine days, and what's left is the most mechanical part: Blocks 2 and 3 are already written as skeletons.

On being behind schedule: the plan was a rough target, not a requirement. The work that was due before the deadline is nearly all done, and it's tested. Eighteen functions and their tests came out of this, which is most of what the module marks.

Get some rest. See you Friday.

---
---


Thanks for the correction. I've changed the deadline to **Wed 7 Jan** in `project-2.md` and in `00 Progress.md`, and noted that Sun 3 Jan is your exam. It's pushed (`1b9d099`).

Finishing `main` tomorrow is still the right plan. It leaves 26 Dec to 2 Jan for revision. If something slips, there's now room on 4 to 6 Jan, and none of that eats into your revision.

Open-book also changes what revision can look like. You can bring printed notes, so a short, well-organised sheet will be worth more than trying to memorise everything. Once Hive is submitted, I can help you build that sheet from your Data Analytics notes in the vault. I'd focus on the topics you find hardest first. That's for after tomorrow, though.

Tomorrow's first step is Block 2, question `?1`, as before. See you then.

---
---


The desktop copy is now up to date. I compared the files by hash, and `hive.py` and `test_hive.py` match the laptop byte for byte. I ran `python -m pytest` on the desktop in `~/Projects/project-ii` and it gives **19 passed**.

- **What was wrong:** the desktop `hive.py` dated from 21 Dec and `test_hive.py` from 22 Dec. Neither had `exists_white_move`, `get_black_move`, `endgame`, `parse_move` or the `get_piece` fix.
- **What I did:** I copied the two files over from the laptop. I first saved the old desktop versions as `hive.py.bak-2026-12-24` and `test_hive.py.bak-2026-12-24`, the same naming as the older `.bak` files there. Nothing else on the desktop was touched.
- **Still stale:** the desktop copy has `main` Block 1 only, because that's all we've typed. It's also not in git there. `git status` on the desktop shows the project files as untracked.

I'll copy again after Friday's session, once `main` is done.

---
---


Welcome back. Here is where we stand:

- **Done and tested:** every required function except `main`. `python -m pytest` gives 19 passed.
- **`main`:** Block 1, which loads and displays the board, is typed and works.
- **Still to do on `main`:** `-> None` on `def main()`. It's still missing on line 331.
- **Next:** Block 2, White's turn. Black's turn and the game-over checks come after it. The desktop copy is in sync as of last night.

Block 2 goes straight after `print(conf2str(B), end='')`, still inside `main`. Here is the skeleton:

```python
  while True:
    white_passed = False
    prompt = "Next move of White: "
    while True:
      line = input(prompt)
      if line == "QUIT":
        while True:
          name = input("File name to store the configuration: ")
          try:
            save_board(name, B)
            print("The game configuration saved.")
            return
          except (?1, ValueError):
            print("Could not save to that file.")
      elif line == "PASS":
        if ?2:
          prompt = "You cannot pass. Next move of White: "
        else:
          white_passed = True
          break
      else:
        move = parse_move(line, B)
        if move == None:
          prompt = "This is not a legal move. Next move of White: "
        else:
          p, steps = move
          B = p.move_to(steps[?3][0], steps[?3][1], B)
          print("The configuration after White's move is:")
          print(conf2str(B), end='')
          break
```

How it works:
- **`QUIT`:** ask for a file name and save. A name that can't be saved to is caught, and we ask again.
- **`PASS`:** allowed only if White has no move.
- **Anything else:** try it as a move. If `parse_move` returns `None`, say it's illegal and ask again.
- **Black:** doesn't move yet. That's temporary, so we can test White's turn on its own first.

**Question 1:** what goes in `?1`? It's the exception that opening a file you can't write to raises. You used the same name in Block 1 for a bad file.

---
---


Yes, `?1 = IOError`. The skeleton's `save_board(name, B)` matches your signature, with the file name first.

Now `?2`, in the `PASS` branch:

```python
      elif line == "PASS":
        if ?2:
          prompt = "You cannot pass. Next move of White: "
        else:
          white_passed = True
          break
```

The `if` branch is the one that **refuses** the pass, and it prints "You cannot pass". The brief only allows `PASS` when White has no legal move. So the `if` branch must run when White **does** have a move.

You already wrote a function that answers "does White have a legal move?". It's the one `endgame` uses.

**Question 2:** what goes in `?2`? It's a call with the board `B`.

---
---


Not quite. Check it against two cases. The `if` branch is the one that refuses the pass.

| situation | should `PASS` be refused? | `exists_white_move(B)` | `not exists_white_move(B)` |
|---|---|---|---|
| White has a legal move | **yes**, refuse | `True` | `False` |
| White has no legal move | **no**, accept | `False` | `True` |

With your version, the `if` branch runs only in the second row, which is the one where `PASS` is allowed. So it would refuse a legal pass and accept an illegal one. You've got the two branches the wrong way round.

**Question 2:** which column of the table is `True` in the row where the pass should be refused? Write the `?2` expression for that column.

---
---


Yes, `?2 = exists_white_move(B)`. It's `True` when White has a move, so the pass is refused. If White has no move, it's `False`, and the `else` branch accepts the pass.

Now `?3`, in the line that makes the move:

```python
          p, steps = move
          B = p.move_to(steps[?3][0], steps[?3][1], B)
```

`steps` is the list of cells the piece walks through. For the brief's example it's:

```
steps = [(0,-1), (1,-1), (1,0)]
```

`move_to(x, y, B)` puts the piece on one cell. It doesn't walk the path, so we give it only the cell where the piece **ends up**.

**Question 3:** which index in `steps` is the last cell? The `[0]` after it picks the x coordinate of that cell, and the second `[?3][1]` picks y.

---
---


Yes, `?3 = -1`. In Python, `-1` means the last item of a list. For the example, `steps[-1]` is `(1,0)`, so `steps[-1][0]` is `1` and `steps[-1][1]` is `0`.

All three blanks are filled:

| blank | answer |
|---|---|
| `?1` | `IOError` |
| `?2` | `exists_white_move(B)` |
| `?3` | `-1` |

Now type Block 2 into `main`, right after `print(conf2str(B), end='')`, with those three filled in. Please also change line 331 to `def main() -> None:`.

Two things to expect:
- `white_passed` is set but not used yet. That's fine, because Block 3 uses it.
- Black doesn't move yet, so after a legal White move the program asks White again. That's temporary.

Save it and tell me when it's done. I'll run it on the brief's example, `PASS`, `QUIT`, an illegal move, and a file name that can't be saved to.

---
---


Block 2 works. I ran it on the brief's own example, and the board after `S1 /S2 S2\ /q1` matches the brief, row for row:

```
 . s q
Q S S
```

Other results:
- **Illegal moves** (two steps only, `S1 S1- ...`, `garbage`, an empty line) all say "This is not a legal move".
- **`PASS` while White has a move** says "You cannot pass".
- **`QUIT` with an unsavable path** (`/nonexistent/dir/x.txt`) says "Could not save to that file" and asks again. It doesn't crash.
- **Saved file:** the file written by `QUIT` has the moved spider at `S 1 0`, and the other four pieces are unchanged.

There are two small fixes:

**1. The save prompt text is wrong.** Yours is `"File name to save configuration: "`. The brief says `File name to store the configuration:` (brief line 216, and the example at 260). The brief marks on messages, so change it to:

```python
          name = input("File name to store the configuration: ")
```

**2. Line 331.** It's still `def main():`. It needs `-> None`. This is the second time I've asked, so check it is saved.

Next is Block 3, Black's turn. We'll do it in two parts. First, the part where Black moves.

**Question 1:** you already have a function that picks Black's move. What does `get_black_move(B)` return when Black has a move, and what when it has none? Look at the last lines of your function if you aren't sure.

---
---


It goes on the line you already have. Don't add a new line, just change the text inside the quotes.

Your file has this at line 352:

```python
          name = input("File name to save configuration: ")
```

Change it to:

```python
          name = input("File name to store the configuration: ")
```

Only `save` becomes `store the`. Save it, and tell me when it's done.

---
---


Both fixes are in. Line 331 is `def main() -> None:`, and the save prompt reads `File name to store the configuration:`. The saving still works, and the tests give 19 passed.

Now Block 3, Black's turn. First, a question from where we left off. Look at the end of `get_black_move`:

```python
      if steps != None:
        return (p, steps)
  return None
```

**Question 1:** what does `get_black_move(B)` return when Black has a move, and what does it return when Black has none?

---
---


Right: `(p, steps)` when there's a move, `None` when there isn't. Block 3 is built on that.

**Block 3: after White's turn.** First, one line goes **above** the outer `while True:` (the one that holds `white_passed = False`):

```python
  black_passed = False
```

It remembers whether Black's **previous** move was a pass, which the draw rule needs. Then add this at the end of the outer loop, level with `white_passed = False`, after White's inner loop:

```python
    over, msg = endgame(B)
    if ?1:
      print(msg)
      return
    if white_passed and ?2:
      print("Game over. Draw.")
      return
    result = get_black_move(B)
    if result == None:
      print("Next move of Black is PASS")
      if white_passed:
        print("Game over. Draw.")
        return
      black_passed = True
    else:
      p, steps = result
      text = piece2repr(p, B) + ' ' + ' '.join([coords2rel(x, y, B, p) for (x, y) in steps])
      B = p.move_to(steps[-1][0], steps[-1][1], B)
      print("Next move of Black is " + text + ". The configuration after Black's move is:")
      print(conf2str(B), end='')
      black_passed = ?3
      over, msg = endgame(B)
      if over:
        print(msg)
        return
```

How it runs, in order:

| step | what it does |
|---|---|
| `endgame(B)` | has someone won, or is it a draw? It returns a pair `(True/False, message)` |
| `if ?1` | if so, print the message ("Game over. White wins." etc.) and stop |
| `white_passed and ?2` | White passed **and** Black's previous move was a pass: draw |
| `get_black_move(B)` | Black's move, or `None` |
| `None` branch | print the pass; if White also passed this round, draw, otherwise remember the pass |
| else branch | print Black's move as text, make it, print the board, then check for game over again |

The move text is built from the **old** board `B`, before `move_to`. After the move, the old names would no longer match.

**Question 1:** what goes in `?1`? `endgame` returned the pair `(over, msg)`, and `over` is `True` or `False`. What is the condition?

---
---


I won't type it for you. You type every line of `hive.py`, and that includes this block. The problem is where it goes, so here's a picture of `main` as it is now, with the new lines marked.

```python
def main() -> None:
  prompt = "File name for initial configuration: "
  ...                                   (Block 1, unchanged)
  print("The initial configuration is:")
  print(conf2str(B), end='')
  black_passed = False                  # NEW (1 line): add it HERE

  while True:                           # outer loop: one round of the game
    white_passed = False
    prompt = "Next move of White: "
    while True:                         # inner loop: White's turn
      ...                               (Block 2, unchanged)
          print(conf2str(B), end='')
          break                         # last line of White's turn

    over, msg = endgame(B)              # NEW (all the rest): starts HERE
    if ?1:
      ...
```

Where the new lines go:
1. **`black_passed = False`** goes between `print(conf2str(B), end='')` and the outer `while True:`. It's the only new line at that indentation, two spaces.
2. **The long block** goes after the last `break` of White's turn. That `break` is nested inside the inner `while True:`, so it sits deeper.

The block's first line, `over, msg = endgame(B)`, lines up with `white_passed = False`, which is 4 spaces in, and so does every other top-level line of the block. That puts it inside the outer loop but outside White's inner loop.

A quick check on your file: `white_passed = False` and `over, msg = endgame(B)` should start at the same column. If `over` is deeper, it's inside White's loop and never runs. If it's shallower, it's outside the outer loop.

Type the one line and the first three lines of the block, as far as `if ?1:`, `print(msg)` and `return`, with `?1` filled in:

**Question 1:** what goes in `?1`? `over` is `True` or `False`, so the condition is just that name.

---
---


Yes, `?1 = over`. `if over:` runs when `endgame` says the game has ended. It prints the message and `return`s, which ends the program.

Now `?2`, in the draw rule:

```python
    if white_passed and ?2:
      print("Game over. Draw.")
      return
```

The brief says: if White's move is a pass, **and Black's previous move was also a pass**, the game is a draw. You already have the variable that remembers Black's previous pass, the one you put above the outer loop.

**Question 2:** what goes in `?2`?

---
---


Yes, `?2 = black_passed`. The test is `white_passed and black_passed`, which is true only when both sides passed in a row.

Now `?3`, in Black's move branch:

```python
    else:
      p, steps = result
      ...
      print(conf2str(B), end='')
      black_passed = ?3
```

This branch runs when Black **made a move**. The variable `black_passed` has to be right at the start of the next round, because the draw rule reads it then.

**Question 3:** after Black has made a real move, what should `black_passed` be?

---
---


Yes, `?3 = False`. Black moved, so it didn't pass. If you left the old value there, an earlier pass would still count in a later round and could trigger a false draw.

All three blanks are filled:

| blank | answer |
|---|---|
| `?1` | `over` |
| `?2` | `black_passed` |
| `?3` | `False` |

Now type the whole Block 3 into `main`:
- the one line `black_passed = False` above the outer `while True:`
- the long block after White's turn, with the blanks filled in

Check the indentation before you save: `over, msg = endgame(B)` should start at the same column as `white_passed = False`.

Save it and tell me when it's done. I'll run the brief's full example, where Black should answer `q1 s1/`. I'll also test the pass rules, the game-over messages and a QUIT after a few rounds.

---
---


`main` works. I ran it on the brief's example and it matched, and `python -m pytest` still gives 19 passed.

**Checks I ran:**
- **The brief's example.** The file name, the illegal `S1 /S2 S2\`, the legal `S1 /S2 S2\ /q1`, then `QUIT` and a save. Black answers `q1 s1/`, and the boards match the brief row for row. The saved file has the same pieces as the brief's `new_board.txt` layout. The output is also identical to my reference version.
- **A winning move.** I built a board where White's queen steps in and surrounds the black queen. It printed the new board and then `Game over. White wins.`
- **300 random garbage runs.** I used a mix of `QUIT`, `PASS`, `''`, `/`, `S99 -S1`, bad file names and so on. None crashed.
- **Not tested:** the pass rules. No natural board makes either side pass. The code is the same as the reference, and it follows the brief's wording.

**One mistake of mine to report.** The garbage test made the program save files under random names, and one of them was `board_examp.txt`. That overwrote your sample board. I restored it. The hash matches the original, so the file is byte for byte as it was. I also deleted the 10 stray files the test had created. Each one was named after the garbage text, such as `QUIT`, `Q1 x` and `S0 PASS`. Nothing of yours was removed. I used exact names, with no wildcards.

**What's left, about 30 minutes:**
1. Fix the missing space at `hive.py` line ~197, `self.x +d[0]`.
2. Check the file `hive.py` once for old debug prints or leftover comments.
3. Copy `hive.py` and `test_hive.py` to Codio and confirm the tests are green there.
4. Sync the desktop copy, update the worksheet and `project-2.md`, then commit and push.

Start with item 1. Open `hive.py` near line 197.

**Question 1:** what does the line look like, and what should it be? Paste the line as it is.

---
---

## Progress 25/12 (Friday)
- **Block 2** (White's turn) typed: blanks `?1 = IOError`, `?2 = exists_white_move(B)` (first answer `not exists_white_move(B)`, the wrong way round; fixed with a two-row truth table), `?3 = -1`. Slip: save prompt said "File name to save configuration"; the brief says "File name to store the configuration:". `-> None` added to `def main()`.
- **Block 3** (game-over checks, Black's turn, pass rules) typed: `?1 = over`, `?2 = black_passed`, `?3 = False`. `black_passed = False` goes above the outer loop.
- **Checks (tutor-run):** the brief's full example matches line for line (Black answers `q1 s1/`, saved file correct, identical to the reference version); a constructed win prints "Game over. White wins."; 300 garbage-input runs, no crash. The pass rules and the both-passed draw were not run (no natural board makes a side pass).
- Tutor slip: the fuzz run overwrote `board_examp.txt` (a `QUIT` + file name). Restored byte for byte (hash matches the original) and the stray fuzz files were removed.
- `python -m pytest`: **19 passed**. Leftover check: no debug prints, no TODOs, line 199 spacing already fixed.
- Still to do: copy `hive.py` + `test_hive.py` to Codio and confirm green; sync desktop (it was unreachable on 25/12); final read-through.
