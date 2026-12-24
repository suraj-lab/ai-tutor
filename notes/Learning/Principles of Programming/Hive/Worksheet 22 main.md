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
