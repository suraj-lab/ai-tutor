---
topic: "Hive project — read_board"
lecture: "[[28 Files]] (`open` for reading, default read-only, 00:08:10; `readline` 00:10:28–00:11:33; `strip` 00:12:43–00:13:12; `split` 00:15:04; loop `while line != ''` 00:27:06–00:27:11; `close` 00:15:36); [[29 Modules and exceptions]] (`try`/`except` 00:11:36; `raise` 00:17:51–00:18:04)"
source: "Project brief: read_board (reads a board file, raises IOError if the file is invalid); Valid and invalid board configurations (8 kinds); the example file"
format: "cut depth (project-2 Schedule): one case → skeleton → tests table. Two passes: this one = rules 1–5; rules 6–8 later"
---
# Worksheet 13 — read_board

Back to [[project-2]] · previous: [[Worksheet 12 save_board]]

## 1. The contract in one line

```python
def read_board(filename: str) -> Board:
    '''reads board configuration from file in current directory;
    raises IOError exception if file is not valid'''
```

**Plain words:** read the file one line at a time. Each line must be `@ n m`. Turn it into a piece. If any rule breaks, raise `IOError`.

**The rules we check in this pass** (brief, "Valid and invalid board configurations"):

| rule | invalid when |
|---|---|
| 1 | a line is not of the form `@ n m` (three parts) |
| 2 | `@` is not one of `S s Q q`, or `n` or `m` is not an integer |
| 3 | two lines have the same `(n, m)` |
| 4 | the white queen or the black queen is missing |
| 5 | there is more than one white queen, or more than one black queen |

**Later pass** (need functions not written yet): rule 6, a queen surrounded (`is_surrounded`, done); rule 7, pieces not connected (`is_one_hive`, Thursday's item); rule 8, neither side has a legal move (`exists_white_move`, `get_black_move`, Sunday).

**Method:**
- Read lines with `readline` in a `while` loop, stopping at the empty string (lecture 28, 00:27:06–00:27:11).
- `strip()` removes the newline; `split()` gives the parts as a list (00:13:12, 00:15:04).
- A bad number makes `int()` raise `ValueError`. Catch it with `try`/`except` (lecture 29, 00:11:36) and raise `IOError` instead.
- `raise` makes our own error (lecture 29, 00:17:51).

> [!note] Not from the lecture
> The brief says `IOError`. The lecture uses `ValueError` as its example. Using `IOError` is the brief's choice.

## 2. One case (the only question before the code)

The brief's example file:

```
Q 1 2
s 0 2
S 0 1
q -1 1
S -1 0
```

Line 1 is `Q 1 2`. Read with `line.strip().split()`, it gives a list of three strings.

**Question:** what list does `'S 0 1'.strip().split()` give?

Your answer: `['S', '0', '1']` ✅ (three strings, cut at the spaces)

## 3. Skeleton — fill the `?` in `hive.py` (rules 1–2)

```python
def read_board(filename: str) -> Board:
  f = open(filename)
  B = []
  line = f.readline()
  while line != '':
    words = line.strip().split()
    if len(words) != ?1 or words[0] not in ?2:
      raise IOError('bad line')
    try:
      n = int(words[1])
      m = int(words[2])
    except ValueError:
      raise IOError('not an integer')
    # rules 3-5 and the pieces: next pass
    line = f.readline()
  f.close()
  return B
```

| blank | what goes there |
|---|---|
| ?1 | how many parts a valid line has (rule 1) → `3` |
| ?2 | the four allowed letters (rule 2), as a list → `['Q', 'q', 'S', 's']` |

✅ 19/12: typed in `hive.py`, saved. `python -m pytest`: 9 passed. Tutor check: `S 0`, `X 0 0` raise `IOError('bad line')`; `S a 0` raises `IOError('Not an integer')`; the brief's example file does not raise.

> [!warning] Limit
> If `raise` happens inside the loop, the file is never closed. Fine for a short program. Upgrade when the code can raise on a file we keep open (`with` or `try`/`finally`; not in the recordings yet).

## 3b. Next pass — the pieces and rules 3–5

Rules 1–2 are checked; now each valid line must become a piece and go on the board.

```python
    if ?1:
      raise IOError('two pieces on one cell')
    if words[0] == 'Q' or words[0] == 'q':
      kind = ?2
    else:
      kind = Spider
    side = ?3
    B.append(?4)
    line = f.readline()
  f.close()
  white_queens = [p for p in B if p.side == True and type(p) == Queen]
  black_queens = [p for p in B if p.side == False and type(p) == Queen]
  if ?5:
    raise IOError('missing or duplicate queen')
  return B
```

| blank | what goes there |
|---|---|
| ?1 | rule 3: how do we spot the same `(n, m)` twice? (a function already written) |
| ?2 | the class for the letters `Q` and `q` |
| ?3 | `True` (White) or `False` (Black) — which letters are White? |
| ?4 | make the piece (the constructor takes x, y, side) |
| ?5 | rules 4–5: exactly one white queen and one black queen |

## 4. Tests — the calls are picked, you fill "expected" and type them

Tests write a small file in the current folder, then call `read_board` on it. The test checks that a bad file raises `IOError`; that needs `pytest.raises` inside a `with` block, which **is not in the recordings yet**, so we mark it.

| # | file contents | call | expected |
|---|---|---|---|
| 1 | the brief's example (§2) | `read_board('ok.txt')` | a board with 5 pieces, no error |
| 2 | `X 0 0` | `read_board('bad.txt')` | `IOError` (rule 2) |
| 3 | `S a 0` | `read_board('bad.txt')` | `IOError` (rule 2) |
| 4 | `S 0 0` twice | `read_board('bad.txt')` | `IOError` (rule 3) |
| 5 | no black queen (`q`) | `read_board('bad.txt')` | `IOError` (rule 4) |

Skeleton to type at the end of `test_hive.py`:

```python
def test_read_board():
    f = open('ok.txt', 'w')
    f.write("Q 1 2\ns 0 2\nS 0 1\nq -1 1\nS -1 0\n")
    f.close()
    B = read_board('ok.txt')
    assert len(B) == 5
    assert piece_at(1, 2, B).side == True
    assert type(piece_at(0, 1, B)) == Spider
    f = open('bad.txt', 'w')
    f.write("X 0 0\n")
    f.close()
    with pytest.raises(IOError):
        read_board('bad.txt')
    f = open('bad.txt', 'w')
    f.write("S a 0\n")
    f.close()
    with pytest.raises(IOError):
        read_board('bad.txt')
    f = open('bad.txt', 'w')
    f.write("S 0 0\nS 0 0\nQ 1 2\nq -1 1\n")
    f.close()
    with pytest.raises(IOError):
        read_board('bad.txt')
    f = open('bad.txt', 'w')
    f.write("Q 1 2\nS 0 0\ns 0 1\n")
    f.close()
    with pytest.raises(IOError):
        read_board('bad.txt')
```

## 5. Next pass — rule 6: a queen is surrounded

Rule 6 (brief, "Valid and invalid board configurations"): a file is invalid if one of the queens is surrounded.

**Plain words (one line):** after the queen-count check, ask each queen `is_surrounded(B)`; if either says `True`, raise `IOError`.

**One case.** A file like this:

```
Q 0 0
S 1 0
S 0 1
S -1 1
S -1 0
S 0 -1
q 1 -1
```

White queen at `(0, 0)`, black queen at `(1, -1)`.

**Question:** is the white queen surrounded? Is the black queen?

Skeleton — the blank goes after the queen-count check in `read_board`:

```python
  white_queens = [p for p in B if p.side == True and type(p) == Queen]
  black_queens = [p for p in B if p.side == False and type(p) == Queen]
  if len(white_queens) != 1 or len(black_queens) != 1:
    raise IOError('missing or duplicate queen')
  if ?1:
    raise IOError('a queen is surrounded')
  return B
```

| blank | what goes there |
|---|---|
| ?1 | rule 6: true when either queen is surrounded — a method already written on `Queen` |

Tests to add at the end of `test_read_board`:

| # | file contents | call | expected |
|---|---|---|---|
| 6 | white queen surrounded (case above) | `read_board('bad.txt')` | `IOError` (rule 6) |
| 7 | black queen surrounded | `read_board('bad.txt')` | `IOError` (rule 6) |
| 8 | white queen with one gap | `read_board('bad.txt')` | a board, no error |
| 9 | `Q 0 0`, `q 5 5`, `s 0 1` (rule 7, §6) | `read_board('bad.txt')` | `IOError` |

Answers filled in §4 (20/12): `?1 = 5` (one piece per line), `?2 = True` (capital `Q` = White; first answer was `False`), `?3 = Spider` (`S` → `Spider`). `pytest` is already imported at the top of `test_hive.py`.

## 6. Next pass — rule 7: the pieces are one hive
After the surrounded-queen check and before `return B`:
```python
  if not is_one_hive(B):
    raise IOError("not one hive")
```
Test row added to `test_read_board` (row 9):
| # | file contents | call | expected |
|---|---|---|---|
| 9 | `Q 0 0`, `q 5 5`, `s 0 1` | `read_board('bad.txt')` | `IOError` (rule 7) |
The file is `Q 0 0` and `s 0 1` touching, `q 5 5` alone: both queens present, neither surrounded, so only rule 7 can raise.

## Done

- 19/12: `read_board` pass 1 — rules 1–5 typed and checked. Brief example → 5 pieces, `conf2str` matches; duplicate `(n, m)`, missing queen, two white queens, two black queens all raise `IOError` (tutor-run).
- 20/12: §4 blanks answered (`5`, `True`, `Spider`) — typed into `test_hive.py` and checked.
- 20/12: `test_read_board` typed (rows 1-5) and passing. Rule 6 typed in `read_board` (both queens, one `if ... or ...`); first try dropped `return B` (TypeError on `len(None)`, fixed). Rule 6 tests rows 6-8 typed (white surrounded, black surrounded, one gap -> 6 pieces). `python -m pytest`: **10 passed**; with rule 6 switched off row 6 fails (tutor-run). Slips: said `False` for the capital `Q` (White); wrote `is_surrounded` without the queen and `B` at first.
- 20/12: rule 7 typed (`if not is_one_hive(B): raise IOError('not one hive')`) + test row 9 (`Q 0 0` / `q 5 5` / `s 0 1`). `python -m pytest`: **11 passed**; with rule 7 removed the row fails (tutor-run).
- Still to do: rule 8 (needs `exists_white_move`, `get_black_move`).


`read_board` is started. The worksheet is linked: open **Learning/Principles of Programming/Hive/Worksheet 13 read_board** in Obsidian. It's the first of two passes.

**Dependency:** the brief says a file is invalid if the pieces aren't connected (rule 7) or if neither side has a legal move (rule 8). Those checks need `is_one_hive`, which is Thursday's item, and `exists_white_move`, which is Sunday's. So `read_board` can't be fully finished until those are written. This pass covers rules 1 to 5.

**Question:** what list does `'S 0 1'.strip().split()` give?

Skipped: rules 6 to 8, and the piece creation, which come in the next pass. Risk: if `split()` gives something other than three parts, every line fails rule 1, so check this one first.

---
---


Yes, we're behind, and it's about two items.

**Done since the plan was written:** `move_to`, `conf2str` and `save_board`, which were all Wednesday's items. `test_hive.py` is at 9 passing tests, and `save_board` matches its expected file.

**Behind:** Thursday's `read_board` is started but not finished. Its skeleton is written, but we haven't typed it. `is_one_hive` hasn't started.

**Still to do:** `read_board` (its second pass covers rules 3 to 8 and the piece creation), `is_one_hive`, `Queen.can_follow_steps`, `Spider.can_follow_steps`, `Queen.generate_move`, `Spider.generate_move`, `exists_white_move`, `get_black_move`, `endgame`, and `main`. That's ten items for Saturday to Monday, and the plan had eight for those days.

Stopping today is reasonable. Tomorrow starts with the `read_board` skeleton, then `is_one_hive`. Once we've timed those two, we can decide between the Mon 21 finish and a Wed 23 Dec finish.

**Question:** stop here for today, or finish `read_board`'s skeleton first?

If you stop, I'll record the status in `project-2.md` and the worksheets. I won't commit anything unless you tell me to, because the repo also has changes that aren't ours.

---
---


Stopping here is fine. Today's notes are committed and pushed as `a4893ac`.

**Done today:** `move_to`, `conf2str` and `save_board`, which are Wednesday's items. The suite is at 9 passing tests, and the `save_board` file matches the expected output.

**Started:** `read_board`, pass 1 of 2. The skeleton is in Worksheet 13, but we haven't typed it.

**Not started:** `is_one_hive`.

**Tomorrow, Saturday:** type the `read_board` skeleton from §3 of Worksheet 13 and fill in its blanks. Then run `python -m pytest` and tell me the result. Its first question is in §2, and the `split()` question is still open.

**Still to decide:** keep Mon 21 Dec, or move the finish to Wed 23 Dec. The 3 Jan due date stays either way. Decide once we've timed `read_board`.

I committed only this session's files. The modified files that were already there (Hive worksheets 06, 07 and 09, and others) are still uncommitted, and I didn't touch them. The `hive.py` and `test_hive.py` files are in `~/Projects/project-ii`, a separate repo, and I haven't committed them.

---
---


The notes are pushed. The Hive code is not in git at all, so nothing for it is on the remote or the laptop.

- **Notes (`ai-tutor`):** pushed as `a4893ac` and in sync with `origin/main`. Nothing from this session is left uncommitted. The older modified files are still uncommitted, and I left them alone.
- **Hive code (`project-ii`):** this has no commits and no remote. `hive.py` and `test_hive.py` are untracked, so today's `move_to`, `conf2str` and `save_board` exist only on this machine.
- **Laptop copy (`C:\Users\suraj\Documents\project-ii`):** I can't reach it from here, so I don't know its state. Since the code has no git history and no remote, it can't be synced automatically. It will only match if you copied `hive.py` and `test_hive.py` across by hand, and I can't confirm that.

Two decisions for you before the next session:
1. Make a first local commit of `project-ii`? It's a safe local step, but I won't do it without your go-ahead.
2. Set up a remote for it, so the laptop and desktop can both pull? That creates a new repository on GitHub, so it needs your decision.

Skipped: checking the Windows copy directly. Risk: if the laptop copy is older, the next session could test against the wrong `hive.py`, so check which version it has before you open it there.

---
---


I can't reach it from here yet, and I won't copy anything onto it without your go-ahead. Copying to another machine is a change outside this repo, and it could overwrite a `hive.py` that's newer than mine.

The notes only describe the laptop's PAIR inference route on `127.0.0.1:1234`. They don't give a file-access route such as SSH. So I'd need one of these from you:

1. **The connection details:** a hostname, or an SSH alias, and confirmation that the Windows side accepts it. I'll then check read-only what's in `C:\Users\suraj\Documents\project-ii` before changing anything.
2. **Or, from your side:** copy `hive.py` and `test_hive.py` across yourself, then tell me which version the laptop has.

Whichever you pick, I'd copy into a fresh folder or use a `.bak` copy of the existing file, not overwrite it. Then I'd run `python -m pytest` there and report the result.

Skipped: the copy itself and any test run on the laptop. Risk: an overwrite could drop a laptop-only edit, so I'll check the laptop's copy before anything replaces it.

---
---


I can't connect yet, and I've stopped rather than get around the blocker.

- The laptop is on the tailnet as `spaghetti` (`100.114.109.95`, active).
- Plain SSH to it was refused: `Permission denied (publickey, keyboard-interactive)`.
- `tailscale ssh` stopped at `No ED25519 host key is known for spaghetti.tail997287.ts.net`. It won't connect until that host key is trusted.

Accepting that key would mean trusting the laptop's identity for the first time, and I won't do that without you confirming. If it is your laptop, you can run this once in your own terminal and compare the fingerprint it shows with the one on the laptop:

```
tailscale ssh surajsingh1337@spaghetti
```

If you'd rather I accept the key myself, say so and I'll do it, then carry on with the read-only check.

Once I'm in, the plan is:
1. Read-only: list `C:\Users\suraj\Documents\project-ii` and compare the laptop's `hive.py` and `test_hive.py` with ours.
2. Back up anything I'd replace, to `.bak` files on the laptop.
3. Copy the two files over, then run `python -m pytest` there and report the result.

Skipped: the copy and the test run. Risk: if the laptop's `hive.py` has changes that aren't in ours, the backup step keeps them.

---
---


The laptop now has the same Hive code as the desktop, and its tests pass there too.

**What I did on `spaghetti`:**
- Ran `ssh suraj@spaghetti`, which connected.
- Checked the laptop's `hive.py` and `test_hive.py` before changing anything. They were the original scaffold with stubs, and had no code that isn't already in ours.
- Backed up the two laptop files as `hive.py.bak-2026-12-18` and `test_hive.py.bak-2026-12-18` in the same folder.
- Copied our `hive.py` and `test_hive.py` over. The other six project files were already identical, so I left them alone.
- Checked the SHA-256 hashes on both sides: they match.
- Ran `python -m pytest` on the laptop: **9 passed**.

**Still open:**
- **Version control:** `project-ii` still has no git history or remote. The two machines match only because of this copy, and the next edit on either side will need copying again. Setting up a git repo for it is your decision, and I haven't done it.
- **Notes:** the worksheets are in `ai-tutor`, which is pushed. The laptop has to `git pull` in its copy of `ai-tutor` to see them. I haven't checked that copy.
- **Backups:** delete the `.bak-2026-12-18` files once you're happy with the copy.

Skipped: the git repo for `project-ii`, and checking the laptop's `ai-tutor` copy. Risk: if the laptop edits `hive.py` before a repo exists, those edits can be overwritten by the next copy from here.

---
---


Pulled — already up to date. We're resuming **Hive: `read_board`** (Worksheet 13, pass 1 of 2).

Open in Obsidian: **Learning / Principles of Programming / Hive / Worksheet 13 read_board** (linked).

**Contract in one line:** read the file one line at a time; each line must be `@ n m` (three parts, `@` one of `S s Q q`, `n` and `m` integers); otherwise raise `IOError`.

**The one case before the code:**

```
line in the file:   S 0 1
```

**Question:** what list does `'S 0 1'.strip().split()` give?

---
---


Close, but it's not letters. `split()` with no argument cuts the line at the **spaces**, so each chunk between spaces becomes one string in a list — `S`, `0`, `1` are already whole chunks (lecture 28, 00:15:04).

**Question:** write the exact list it gives, with quotes around each piece, e.g. `['?', '?', '?']`.

---
---


Right — `['S', '0', '1']`. Worksheet §2 updated.

Now the skeleton from **§3** — replace the `read_board` stub in `hive.py` with this and fill the two `?` blanks:

```python
def read_board(filename: str) -> Board:
  f = open(filename)
  B = []
  line = f.readline()
  while line != '':
    words = line.strip().split()
    if len(words) != ?1 or words[0] not in ?2:
      raise IOError('bad line')
    try:
      n = int(words[1])
      m = int(words[2])
    except ValueError:
      raise IOError('not an integer')
    # rules 3-5 and the pieces: next pass
    line = f.readline()
  f.close()
  return B
```

**Question:** what goes in **?1** — the number of parts a valid line has? (rule 1)

---
---


Yes, `3` — `len(words) != 3`.

**Question:** what goes in **?2** — the four allowed letters, as a list?

---
---


The letters are right; the form needs two fixes: each letter is a **string**, so quotes (`'Q'`), and a list needs square brackets. Remember `words[0]` is `'S'` — a string, not the name `S`.

**Question:** write `?2` as a Python list, e.g. `['?', '?', '?', '?']`.

---
---


Both right. Type it into `hive.py` with the blanks filled:

```python
    if len(words) != 3 or words[0] not in ['Q', 'q', 'S', 's']:
      raise IOError('bad line')
```

Then run `python -m pytest` in `~/Projects/project-ii` and tell me the result.

---
---


Wait — `hive.py` still has the stub (last saved yesterday 18:59):

```python
def read_board(filename: str) -> Board:
  '''implement according to specification'''
```

So the green run was right, but `read_board` wasn't in it at all. Paste the skeleton into `hive.py` and save (Ctrl+S), then run `python -m pytest`.

Here is the line-by-line explanation of what you're pasting:

| line | what it does | source |
|---|---|---|
| `def read_board(filename: str) -> Board:` | takes the file name, returns a board (a list of `Piece`) | type hints, lecture 30 |
| `f = open(filename)` | opens the file for reading (default mode) | lecture 28, 00:08:10 |
| `B = []` | the board we are building, empty to start | — |
| `line = f.readline()` | reads the **first** line, newline included | 28, 00:10:28 |
| `while line != '':` | at end of file `readline` returns `''`; that ends the loop | 28, 00:27:06 |
| `words = line.strip().split()` | `strip()` drops the `\n`; `split()` cuts at spaces → `['S', '0', '1']` | 28, 00:12:43, 00:15:04 |
| `if len(words) != 3 or words[0] not in [...]:` | rule 1: exactly three parts. Rule 2: first part one of `Q q S s`. `or` is checked left to right, so a short line never reaches `words[0]` (no `IndexError`) | — |
| `raise IOError('bad line')` | make our own error and leave the function now | lecture 29, 00:17:51 |
| `try:` … `except ValueError:` | `int('a')` raises `ValueError`; we catch it and | lecture 29, 00:11:36 |
| `raise IOError('not an integer')` | raise the error the brief asks for instead | brief |
| `line = f.readline()` | reads the **next** line — must be last in the loop, or it loops on the same line forever | 28 |
| `f.close()` | closes the file | 28, 00:15:36 |
| `return B` | hands back the board — currently empty, because the piece lines come next pass | — |

**Question:** paste it into `hive.py`, save, and run `python -m pytest` — what does it print?

---
---


Typed and saved — `python -m pytest`: **9 passed** (tutor re-run). I also checked the rules 1–2 branches directly: `S 0` and `X 0 0` raise `IOError('bad line')`, `S a 0` raises `IOError('Not an integer')`, and the brief's example file doesn't raise. Pass 1 of 2 is done.

Next is **§3b** in the worksheet: the pieces and rules 3–5. The skeleton with blanks `?1`–`?5` is there — don't type it yet, one case first.

**Question:** the brief's example file has the line `q -1 1`. What class of piece does it make, and is its `side` `True` or `False`?

---
---


`Queen` is right. The side isn't: check your own `piece2repr` — uppercase is White, lowercase is Black. `q` is the **black** queen.

**Question:** so for `q -1 1`, is `side` `True` or `False`?

---
---


`False` — `q` is the black queen.

Now fill **§3b** in `hive.py`. Restating blank **?1**:

```python
    if ?1:
      raise IOError('two pieces on one cell')
```

This is rule 3 — the same `(n, m)` on two lines. **Question:** what goes in `?1`? Use a function you already wrote (`piece_at` takes `x, y, B` and returns the piece or `None`).

---
---


Let's switch format — a number check on `piece_at`:

| cell `(n, m)` in `B` | what `piece_at(n, m, B)` returns |
|---|---|
| nothing there | `None` |
| a piece is already there | that `Piece` object |

Rule 3 says: raise when a piece is **already** at `(n, m)`. So the `if` goes true in which row — the first or the second? **Question:** write the condition that goes in `?1`.

---
---


Not that one — that's a check from `coords2rel`. Here we only ask one thing: *is this cell already taken?* Side doesn't matter. And the coordinates in this function are called `n` and `m` (from the line), not `x, y`.

Table again, second row: a piece is already there → that's when we raise.

**Question:** write the `?1` condition in one expression, using `piece_at(n, m, B)` and `None`.

---
---


Here it is:

```python
    if piece_at(n, m, B) != None:
      raise IOError('two pieces on one cell')
```

Why: `piece_at(n, m, B)` returns the piece already at `(n, m)`, and `None` when the cell is empty. We want the *taken* case, so `!= None` ("is something there?"). `== None` would raise on an empty cell — the opposite of rule 3. (Say "pause" if you'd rather stop here; otherwise next blank.)

Next blank, **?2**:

```python
    if words[0] == 'Q' or words[0] == 'q':
      kind = ?2
    else:
      kind = Spider
```

**Question:** what class goes in `?2` for the letters `Q` and `q`?

---
---


`Queen`.

Blank **?3**:

```python
    side = ?3
```

Uppercase letters are White (`True`), lowercase are Black (`False`). `words[0]` is the letter.

**Question:** write `?3` as one expression that is `True` for `Q` and `S` and `False` for `q` and `s`. (Your `get_piece` already has this line.)

---
---


Your condition is logically right (`isupper()` is `True` for uppercase). But `isupper()` is **not in the recordings** — use the form from your own `get_piece` (line `side = s[0] == 'S' or s[0] == 'Q'`):

```python
    side = words[0] == 'Q' or words[0] == 'S'
```

Blank **?4**:

```python
    B.append(?4)
```

**Question:** what goes in `?4` — the expression that makes the piece from `n`, `m` and `side`? (`kind` is `Queen` or `Spider`.)

---
---


`kind(n, m, side)` — right.

Last blank, **?5** (after the loop and `f.close()`):

```python
  white_queens = [p for p in B if p.side == True and type(p) == Queen]
  black_queens = [p for p in B if p.side == False and type(p) == Queen]
  if ?5:
    raise IOError('missing or duplicate queen')
```

`white_queens` is a list of the white queens found (should be **exactly one**), same for black.

**Question:** write `?5` so we raise when either list doesn't have exactly one element.

---
---


All five blanks right. Here is the filled §3b block to type into `hive.py` (replacing the comment line, the old `f.close()` and `return B`):

```python
    if piece_at(n, m, B) != None:
      raise IOError('two pieces on one cell')
    if words[0] == 'Q' or words[0] == 'q':
      kind = Queen
    else:
      kind = Spider
    side = words[0] == 'Q' or words[0] == 'S'
    B.append(kind(n, m, side))
    line = f.readline()
  f.close()
  white_queens = [p for p in B if p.side == True and type(p) == Queen]
  black_queens = [p for p in B if p.side == False and type(p) == Queen]
  if len(white_queens) != 1 or len(black_queens) != 1:
    raise IOError('missing or duplicate queen')
  return B
```

Type it in, save, run `python -m pytest` — **what does it print?**

---
---


Saved and checked (tutor run):

- Brief example → 5 pieces: White `Queen` (1,2), black `Spider` (0,2), White `Spider` (0,1), black `Queen` (-1,1), White `Spider` (-1,0); `conf2str` gives the brief's string.
- Duplicate cell, missing black queen, two white queens, two black queens → all raise `IOError`.

One note: you put `line = f.readline()` **before** the checks and `B.append`, not after. It still works (`n`, `m`, `words` keep their values), but the usual spot is the last line of the loop.

Pass 1 of `read_board` is done. Now **§4: `test_read_board`** — the skeleton is in the worksheet, type it at the end of `test_hive.py`. The `with pytest.raises(IOError):` lines are **not in the recordings** (the `with` block is new).

**Question:** what goes in `?1` — `assert len(B) == ?1` for the brief's example file?

---
---


Checked — `read_board` is correct for rules 1–5. Tutor-run checks: brief example → 5 pieces; `save_board` then `read_board` round-trip gives the same five pieces; extra spaces on a line are fine; empty file, blank line, 4 parts, `1.0`, and a missing file all fail the way they should (a missing file raises `FileNotFoundError`, which counts as `IOError` in Python 3 — not from the lecture). Nothing to fix. Rules 6–8 are still for the later pass.

Line by line, as it now stands in `hive.py`:

| line | what it does |
|---|---|
| `def read_board(filename: str) -> Board:` | takes the file name, returns a board (list of `Piece`) |
| `f = open(filename)` | opens the file for reading (lecture 28, 00:08:10) |
| `B = []` | the board being built |
| `line = f.readline()` | reads the **first** line, newline included (28, 00:10:28) |
| `while line != '':` | `readline` gives `''` at end of file, which stops the loop (28, 00:27:06) |
| `words = line.strip().split()` | `strip()` drops `\n` and outer spaces; `split()` cuts at spaces → `['S', '0', '1']` (28, 00:12:43, 00:15:04) |
| `if len(words) != 3 or words[0] not in ['Q', 'q', 'S', 's']:` | rule 1 (three parts) then rule 2's letter half; `or` stops at the first true test, so a short line never reaches `words[0]` |
| `raise IOError('bad line')` | rejects the file, leaves the function here (lecture 29, 00:17:51) |
| `try:` + `n = int(words[1])` + `m = int(words[2])` | turns the two number pieces into integers |
| `except ValueError:` + `raise IOError('Not an integer')` | rule 2's number half: `int('a')` raises `ValueError`, caught and replaced (29, 00:11:36) |
| `line = f.readline()` | reads the **next** line here instead of at the bottom — still fine, `n`, `m` and `words` keep the current line's values |
| `if piece_at(n, m, B) != None:` + `raise IOError(...)` | rule 3: a piece is already at `(n, m)` |
| `if words[0] == 'Q' or words[0] == 'q': kind = Queen` `else: kind = Spider` | the letter picks the class (queen or spider) |
| `side = words[0] == 'Q' or words[0] == 'S'` | uppercase = White (`True`), lowercase = Black (`False`) |
| `B.append(kind(n, m, side))` | makes the piece with its constructor and adds it to the board |
| `f.close()` | closes the file (28, 00:15:36) |
| `white_queens = [p for p in B ...]`, `black_queens = [p for p in B ...]` | list comprehensions gathering the queens of each side (lecture 45) |
| `if len(white_queens) != 1 or len(black_queens) != 1:` + `raise IOError(...)` | rules 4–5: exactly one queen per side |
| `return B` | hands back the finished board |

Next is `test_read_board` (§4 skeleton in the worksheet). **Question:** in `assert len(B) == ?1` for the brief's example, what is `?1`?

---
---


No — pass 1 only. Two things are left:

- **Tests:** `test_read_board` (§4 skeleton) is not typed yet.
- **Rules 6–8** of the validity check: a queen surrounded is ready to add now (`is_surrounded` is written); pieces connected needs `is_one_hive` (not written); neither side has a legal move needs `exists_white_move` / `get_black_move` (not written).

So `read_board` is usable now for any file that fails rules 1–5, and will get the last three checks later.

Next step is the tests. **Question:** in `assert len(B) == ?1` for the brief's example file, what is `?1`?

---
---


That review was of the older version. The current `hive.py` (saved 12:44) already has both fixed:

- line 191: `raise IOError("missing or duplicate queen")` — it raises, not returns.
- exactly one `line = f.readline()`, at the bottom of the loop (line 186) — no skipped lines.

Re-ran the checks: brief example → 5 pieces, `conf2str` matches the brief; duplicate cell, missing black queen, two white queens, two black queens, `X 0 0`, `S a 0`, `S 0` → all raise `IOError`; `python -m pytest`: 9 passed.

The rules 6–8 note is right and matches the worksheet: they wait on `is_one_hive` and the move functions.

Next is `test_read_board` (§4 skeleton in the worksheet). **Question:** in `assert len(B) == ?1` for the brief's example file, what is `?1`?

---
---


Yes — your laptop is up to date with the desktop.

**Sync check**
- `git fetch`: nothing new. Your local `main` = `origin/main` = `6fb01c2` — the desktop's last push, *"2026-12-19 progress: Hive read_board rules 1-5; paused at tests"*.
- Your code at `C:\Users\suraj\Documents\project-ii` matches that: `hive.py` has `read_board` with rules 1–5, `test_hive.py` has 9 tests and no `test_read_board` yet. `python -m pytest` → **9 passed**.

**Two things I noticed but left alone**
- `Hive/Worksheet 03 piece_at.md` has 18 uncommitted lines tacked on the end (a session summary from 11/12). Not committed, not touched.
- 14 other notes show as modified but are only CRLF line-ending noise — no content change.

Linked note: open `notes/Learning/Principles of Programming/Hive/Worksheet 13 read_board.md` in Obsidian.

We stopped at §4, `test_read_board`, before typing it. The chain in that test:

```python
B = read_board('ok.txt')
assert len(B) == ?1
assert piece_at(1, 2, B).side == ?2
assert type(piece_at(0, 1, B)) == ?3
```

`ok.txt` holds:

```
Q 1 2
s 0 2
S 0 1
q -1 1
S -1 0
```

**Question:** what goes in `?1` — how many pieces are in `B` after reading that file?

---
---


`?1 = 5` — right, one piece per line, no blanks in the file.

Next blank in the same test:

```python
B = read_board('ok.txt')
assert len(B) == 5
assert piece_at(1, 2, B).side == ?2
assert type(piece_at(0, 1, B)) == ?3
```

The first line of `ok.txt` is `Q 1 2`, and in your `Piece` class `side` is `True` for White, `False` for Black.

**Question:** what does `piece_at(1, 2, B).side` equal — `True` or `False`?

---
---


Not quite. Look at the first character of the line: `Q` — a capital. And in that test file the lowercase lines are the black pieces (`s 0 2`, `q -1 1`), which is also what your own line does:

```python
side = words[0] == 'Q' or words[0] == 'S'
```

**Question:** so what does `piece_at(1, 2, B).side` equal — `True` or `False`?

---
---


`?2 = True` — the capital `Q` makes it White.

Last blank in the same test:

```python
B = read_board('ok.txt')
assert len(B) == 5
assert piece_at(1, 2, B).side == True
assert type(piece_at(0, 1, B)) == ?3
```

The line for `(0, 1)` is `S 0 1`. Your `read_board` turns `'Q'`/`'q'` into `Queen` and `'S'`/`'s'` into `Spider`.

**Question:** what class goes in `?3` — so that `type(piece_at(0, 1, B))` equals it?

---
---


Worksheet §4 is filled in. Now type `test_read_board` at the end of `Documents/project-ii/test_hive.py` exactly as it stands in the worksheet:

```python
def test_read_board():
    f = open('ok.txt', 'w')
    f.write("Q 1 2\ns 0 2\nS 0 1\nq -1 1\nS -1 0\n")
    f.close()
    B = read_board('ok.txt')
    assert len(B) == 5
    assert piece_at(1, 2, B).side == True
    assert type(piece_at(0, 1, B)) == Spider
    f = open('bad.txt', 'w')
    f.write("X 0 0\n")
    f.close()
    with pytest.raises(IOError):
        read_board('bad.txt')
    f = open('bad.txt', 'w')
    f.write("S a 0\n")
    f.close()
    with pytest.raises(IOError):
        read_board('bad.txt')
    f = open('bad.txt', 'w')
    f.write("S 0 0\nS 0 0\nQ 1 2\nq -1 1\n")
    f.close()
    with pytest.raises(IOError):
        read_board('bad.txt')
    f = open('bad.txt', 'w')
    f.write("Q 1 2\nS 0 0\ns 0 1\n")
    f.close()
    with pytest.raises(IOError):
        read_board('bad.txt')
```

`pytest` is already imported at the top of that file. Then run `python -m pytest` in `Documents/project-ii` and tell me what it says.

---
---


Verified — `python -m pytest` here gives **10 passed** (`test_read_board` at line 146 of `test_hive.py`). And yes, `ok.txt` and `bad.txt` are the files the test writes and reads in `Documents/project-ii`; they're leftovers, safe to ignore.

Worksheet 13 now has a §5 for the next pass. **Rule 6:** a file is invalid if one of the queens is surrounded. `is_surrounded` already exists on `Queen`.

One concrete case first — the file:

```
Q 0 0
S 1 0
S 0 1
S -1 1
S -1 0
S 0 -1
q 1 -1
```

That's a white queen at `(0, 0)` and a black queen at `(1, -1)`.

**Question:** is the white queen surrounded? And is the black queen?

---
---


Here's `test_read_board` — it's the same 4-step shape repeated five times: **write a file → close it → call `read_board` on it → check what happened.**

**Part 1 — the good file (lines 1–8)**

| line | code | what it does |
|---|---|---|
| 1 | `def test_read_board():` | pytest runs any function whose name starts with `test_`. |
| 2 | `f = open('ok.txt', 'w')` | `'w'` = write mode (lecture 28, 00:08:10). Creates the file, or wipes it if it already exists. |
| 3 | `f.write("Q 1 2\ns 0 2\nS 0 1\nq -1 1\nS -1 0\n")` | `\n` puts each piece on its own line, because `read_board` reads one line at a time with `readline`. Note the trailing `\n` on the last line too. |
| 4 | `f.close()` | Closes the file (lecture 28, 00:15:36) so the written text is on disk before we read it back. |
| 5 | `B = read_board('ok.txt')` | Now read it as a board. If `read_board` wrongly raised here, the test would error out. |
| 6 | `assert len(B) == 5` | Five lines → five pieces. |
| 7 | `assert piece_at(1, 2, B).side == True` | The `Q 1 2` line made a White piece. |
| 8 | `assert type(piece_at(0, 1, B)) == Spider` | The `S 0 1` line made a `Spider`, not a `Queen`. |

**Part 2 — the four bad files (lines 9–28)**

Each block does the same three things: open `bad.txt` in write mode, write one invalid file, close it. Then this pair:

```python
with pytest.raises(IOError):
    read_board('bad.txt')
```

| block | file written | what it tests |
|---|---|---|
| 9–13 | `X 0 0` | rule 2 — `X` is not one of `S s Q q` |
| 14–18 | `S a 0` | rule 2 — `a` is not an integer; `int('a')` raises `ValueError`, your `except` turns it into `IOError` (lecture 29, 00:11:36) |
| 19–23 | `S 0 0` twice | rule 3 — two pieces on one cell |
| 24–28 | `Q 1 2`, `S 0 0`, `s 0 1` | rule 4 — no black queen. Also no white queen here! |

- **`with pytest.raises(IOError):`** — **not in the recordings I have.** It means "the next line must raise `IOError`; if it returns normally instead, the test fails." The indented line under it is the call being checked. The body of the `with` is `read_board('bad.txt')` only — nothing else, so nothing else can be blamed for the error.

**One thing to notice:** line 24–28's file has *no* white queen and *no* black queen. Your code checks `len(white_queens) != 1 or len(black_queens) != 1`, and the `or` shortcut stops at the white one — so this row tests rule 4 via the white queen, not the black one. The black-queen case isn't covered by a separate row. Worth knowing, not urgent.

Back to the pending question, restated. The file is:

```
Q 0 0
S 1 0
S 0 1
S -1 1
S -1 0
S 0 -1
q 1 -1
```

**Question:** is the white queen surrounded? And is the black queen?

---
---


**Capitals are White, lowercase are Black:**

| letter | piece |
|---|---|
| `Q` | white **Queen** |
| `q` | black **Queen** |
| `S` | white Spider |
| `s` | black Spider |

So in the file, line 1 `Q 0 0` is the **white** queen at `(0, 0)`, and the last line `q 1 -1` is the **black** queen at `(1, -1)`.

Restating the file:

```
Q 0 0
S 1 0
S 0 1
S -1 1
S -1 0
S 0 -1
q 1 -1
```

**Question:** is the white queen surrounded? And is the black queen?

---
---


Yes — the white queen at `(0, 0)` has all six neighbours taken:

```
        (0,1)=S   (-1,1)=S
(1,0)=S      Q(0,0)      (-1,0)=S
        (1,-1)=q  (0,-1)=S
```

Wait — `(1,-1)` is the black queen, not a spider, but it still occupies the cell, and `is_surrounded` only asks whether the neighbour cell is `None` or not. So all six are occupied.

Second half of the question, restated: the black queen sits at `(1, -1)`. Its six neighbours are `(2,-1)`, `(1,0)`, `(0,0)`, `(0,-1)`, `(1,-2)`, `(2,-2)`.

**Question:** is the black queen surrounded?

---
---


Yes, it is. The last line of the file, `q 1 -1`, is a lowercase `q`, so it's the black queen at `(1, -1)`. My diagram and my "Wait" were muddled. I drew the top and bottom rows in the wrong order, and that made it look as if I'd contradicted myself.

Here is the corrected picture. East is `(+1, 0)` and north-east is `(0, +1)`:

```
    (-1,1) S    (0,1) S
(-1,0) S    Q(0,0)    (1,0) S
    (0,-1) S    (1,-1) q
```

All six cells around the white queen are occupied, so it is surrounded. That part of my answer stands.

The black queen at `(1, -1)` has these six neighbours:

| neighbour | what's there |
|---|---|
| `(2, -1)` | ? |
| `(1, 0)` | `S` |
| `(0, 0)` | `Q` |
| `(0, -1)` | `S` |
| `(1, -2)` | ? |
| `(2, -2)` | ? |

**Question:** looking at the file, are `(2, -1)`, `(1, -2)` and `(2, -2)` occupied? So is the black queen surrounded?

---
---


Right. Three of the black queen's neighbours are empty, so it is not surrounded. The white queen is, so rule 6 makes this whole file invalid. The brief says a file is invalid if *one* of the queens is surrounded, so one is enough.

Here is the skeleton, placed after the queen-count check in `read_board`:

```python
  white_queens = [p for p in B if p.side == True and type(p) == Queen]
  black_queens = [p for p in B if p.side == False and type(p) == Queen]
  if len(white_queens) != 1 or len(black_queens) != 1:
    raise IOError('missing or duplicate queen')
  if ?1:
    raise IOError('a queen is surrounded')
  return B
```

`white_queens` and `black_queens` are lists, each with exactly one queen by this point. Your `Queen.is_surrounded(B)` method takes the board and returns `True` or `False`.

**Question:** what goes in `?1`, so the `if` is true when either queen is surrounded?

---
---


Right idea, but it needs more around it. `is_surrounded` is a method on a queen, so we have to say *which* queen and pass it the board. Look at how you called it in your tests:

```python
bq1.is_surrounded(B1)
```

The queens are in the lists `white_queens` and `black_queens`. Each list holds exactly one queen, so the queen is the item at position `0`.

```python
  if ?1:
    raise IOError('a queen is surrounded')
```

**Question:** write the call that asks the white queen, using `white_queens` and `B`. We'll add the black one after.

---
---


Your rule 6 line works. I ran the surrounded file from the case and it raised `IOError: queen is surrounded`. You also wrote both queens in one go, which is what the rule needs.

`pytest` now shows **1 failed, 9 passed**:

```
FAILED test_hive.py::test_read_board - TypeError: object of type 'NoneType' ...
```

`test_read_board` passed before this edit, so the edit caused it. Here is how your function ends now:

```python
  if len(white_queens) != 1 or len(black_queens)!=1:
    raise IOError("missing or duplicate queen")
  if white_queens[0].is_surrounded(B) or black_queens[0].is_surrounded(B):
    raise IOError("queen is surrounded")
  
```

The test does `len(B)` on what `read_board` gives back. The error says that value is `None`.

**Question:** what line is missing at the end of `read_board`?

---
---


Yes, `return B`. Without it the function hands back `None`, and `len(None)` is the `TypeError`. It's back and `pytest` shows **10 passed**.

Next are the tests for rule 6. These are the three rows already in Worksheet 13 §5:

| # | file contents | call | expected |
|---|---|---|---|
| 6 | white queen surrounded (the case we just did) | `read_board('bad.txt')` | `IOError` |
| 7 | black queen surrounded | `read_board('bad.txt')` | `IOError` |
| 8 | white queen with one gap | `read_board('bad.txt')` | a board, no error |

Row 6 is the file we just worked through:

```
Q 0 0
S 1 0
S 0 1
S -1 1
S -1 0
S 0 -1
q 1 -1
```

Add it at the end of `test_read_board`, copying the pattern of your existing bad-file blocks (open `bad.txt` for writing, write, close, then `with pytest.raises(IOError):`).

**Question:** what string goes inside `f.write(...)` for row 6? Use `\n` between lines.

---
---


Those are the right lines in the right order. But `f.write(...)` takes one string in quotes, not separate lines. Look at how you wrote the earlier ones:

```python
f.write("Q 1 2\ns 0 2\nS 0 1\nq -1 1\nS -1 0\n")
```

Each `\n` marks where one line ends, and the string finishes with a `\n` too.

**Question:** write row 6's whole `f.write(...)` line, in one piece, with those seven lines inside it.

---
---


Row 6 is in and `pytest` shows **10 passed**. That test now only passes because of rule 6. The file is otherwise valid: one white queen, one black queen, no duplicate cell.

Row 7 is the mirror case, with the **black** queen surrounded and the white queen not surrounded:

| piece | where |
|---|---|
| black queen `q` | `(0, 0)` |
| its six neighbours | `(1,0)`, `(0,1)`, `(-1,1)`, `(-1,0)`, `(0,-1)`, `(1,-1)` |

The file needs exactly one white queen, so make one of those six neighbours the white queen `Q`. The other five are spiders.

**Question:** write row 7's `f.write(...)` line. Put `Q` at `(1, 0)` and use `S` for the other five neighbours.

---
---


Row 7 is right, and I checked it. The black queen at `(0, 0)` has all six neighbours occupied, and the white queen at `(1, 0)` has gaps. So the `IOError` comes from rule 6, and only from the black queen. `pytest` shows **10 passed**.

Row 8 is the "no error" case, and it checks that rule 6 doesn't reject files it shouldn't. Take the white-queen-surrounded file from row 6 and change it so one neighbour is empty:

```
Q 0 0
S 1 0
S 0 1
S -1 1
S -1 0
S 0 -1
q 1 -1
```

Remove one line, so the white queen has exactly one gap. The file must still contain both queens.

**Question:** which line can you remove, and which can't you? Say why.

---
---


Yes, any one of the five `S` lines. Not `Q` or `q`, because the file needs one of each (rule 4). Removing an `S` gives the white queen one gap, so rule 6 no longer fires. The file stays valid and all remaining pieces still touch the queen.

Row 8 expects **no error**, so there is no `pytest.raises` this time. It follows the shape of the good-file part at the top of your test:

```python
f = open('bad.txt', 'w')
f.write(...)
f.close()
B = read_board('bad.txt')
assert len(B) == ?
```

**Question:** write the whole block for row 8. Remove the `S 1 0` line, and fill in what `len(B)` should equal.

---
---


Row 6's line is already in your file. Row 8 is that same string with one piece cut out.

Row 6's string, split at each `\n`:

| piece of the string | line of the file |
|---|---|
| `Q 0 0\n` | white queen |
| `S 1 0\n` | spider, the one we remove |
| `S 0 1\n` | spider |
| `S -1 1\n` | spider |
| `S -1 0\n` | spider |
| `S 0 -1\n` | spider |
| `q 1 -1\n` | black queen |

For row 8, delete the `S 1 0\n` piece and keep the other six pieces in the same order.

**Question:** what is the `f.write(...)` line for row 8?

---
---


Correct. That's exactly row 6's string without `S 1 0\n`. The file now has 6 lines, so 6 pieces.

Here is row 8's block. The write line is yours, and the rest follows the good-file pattern at the top of the test:

```python
f = open('bad.txt', 'w')
f.write("Q 0 0\nS 0 1\nS -1 1\nS -1 0\nS 0 -1\nq 1 -1\n")
f.close()
B = read_board('bad.txt')
assert len(B) == ?
```

**Question:** what goes in `?` — how many pieces does `read_board` return for that file?

---
---


Yes, 6. Six lines make six pieces, and nothing is rejected.

Type this block at the end of `test_read_board`, after row 7's `with` block. It needs no `with`, so keep it at the same indent as `f = open(...)`:

```python
    f = open('bad.txt', 'w')
    f.write("Q 0 0\nS 0 1\nS -1 1\nS -1 0\nS 0 -1\nq 1 -1\n")
    f.close()
    B = read_board('bad.txt')
    assert len(B) == 6
```

Then run `python -m pytest`. **Question:** what does it print?

---
---


`read_board` now does rules 1–6, and `test_read_board` has 8 rows. The 20/12 notes for Worksheet 13 and `project-2.md` are updated. I haven't committed anything yet. I'll do that when we finish for the day.

**Next: `is_one_hive`.** It checks that every piece is connected to the others. Rule 7 of `read_board` depends on it, and so does `main`. It has no worksheet yet, so I'll build it in the cut-depth format: one plain line, one case, then the skeleton.

One decision for you first. We're still behind the plan by about two days. Do you want to:
1. **Keep going with `is_one_hive` now**, or
2. **Stop here** and I commit tonight's notes?

---
---


Here is the whole test again. It still repeats one shape: **write a file, close it, call `read_board`, check the result.** The test now has 8 rows.

**Correction to what I told you earlier.** I said the rule 4 file (`Q 1 2`, `S 0 0`, `s 0 1`) has no white queen. That was wrong. It has the white queen `Q 1 2` and no black queen, because `s` is a black *spider*. So that row does test the black-queen check.

**Good file (row 1)**

| code | what it does |
|---|---|
| `def test_read_board():` | pytest runs any function named `test_...`. |
| `f = open('ok.txt', 'w')` | `'w'` is write mode (lecture 28, 00:08:10). It creates the file, or empties it if it exists. |
| `f.write("Q 1 2\ns 0 2\nS 0 1\nq -1 1\nS -1 0\n")` | Each `\n` ends a line, because `read_board` reads one line at a time. This is the brief's example. |
| `f.close()` | Closes the file (00:15:36) so the text is saved before it is read back. |
| `B = read_board('ok.txt')` | Reads it as a board. If this raised an error, the test would fail. |
| `assert len(B) == 5` | One piece per line, so five. |
| `assert piece_at(1, 2, B).side == True` | `Q 1 2` is a capital, so White. |
| `assert type(piece_at(0, 1, B)) == Spider` | `S 0 1` made a `Spider`. |

**Bad files (rows 2–7)**

Each row writes a different invalid file to `bad.txt` (open, write, close). The check on each is this pair:

```python
with pytest.raises(IOError):
    read_board('bad.txt')
```

`pytest.raises` is not in the recordings I have. It means the indented line must raise `IOError`. If it returns normally, the test fails.

| row | file | rule |
|---|---|---|
| 2 | `X 0 0` | 2: `X` is not `S s Q q` |
| 3 | `S a 0` | 2: `int('a')` fails, and your `except` turns it into `IOError` |
| 4 | `S 0 0` twice | 3: two pieces on one cell |
| 5 | `Q 1 2`, `S 0 0`, `s 0 1` | 4: no black queen |
| 6 | `Q 0 0` with six pieces around it | 6: white queen surrounded |
| 7 | `q 0 0` with `Q 1 0` and five spiders around it | 6: black queen surrounded |

**The good file again (row 8)**

```python
f = open('bad.txt', 'w')
f.write("Q 0 0\nS 0 1\nS -1 1\nS -1 0\nS 0 -1\nq 1 -1\n")
f.close()
B = read_board('bad.txt')
assert len(B) == 6
```

It's the row 6 file with `S 1 0` removed. The white queen now has a gap, so there's no error and no `with`. The `assert` checks that all 6 pieces were read. It guards against rule 6 rejecting a valid file. The file is still called `bad.txt`, but the name doesn't matter. `bad.txt` is just the scratch file for every row after the first.

**Question:** in your own words, why does row 8 have no `with pytest.raises(...)`?

---
---


Yes. Row 8 is a valid file, so `read_board` should return normally. If we wrapped it in `pytest.raises` and no error came, the test would fail.

Rows 2–7 are the opposite. They are bad files, so *not* raising is the failure.

**Question:** do you want to go on with `is_one_hive` now, or stop here so I can commit tonight's notes?

---
---


It tests the other side of rule 6. The spec says a file is invalid if a queen is **surrounded**, which means all six neighbours are occupied. So a queen with five neighbours and one gap must be **valid**. Row 8 is that boundary case: a queen one cell short of surrounded, and `read_board` must accept it.

Rows 6 and 7 can't catch a rule that is too strict. A `read_board` that raised `IOError` for *any* queen with neighbours would pass both of them. Row 8 fails that version.

Row 1 also expects a valid board, but its queens are barely touched, so it never goes near the rule 6 boundary.

Row 8 only covers rules 1–6, because rules 7 and 8 aren't coded yet. Rule 7 is connectedness, and that file is connected. Rule 8 is "neither side has a legal move", and I haven't checked that for this file. We'll recheck row 8 when rule 8 goes in.

**Question:** do you want to go on with `is_one_hive` now, or stop here so I can commit tonight's notes?

---
---


`test_bad_config.txt` appears nowhere in your local project or my notes. So the failing test is not the one we just wrote. The message is the code doing what it should, but the test around it is something I haven't seen.

- `OSError` is the same thing as `IOError` in Python 3. Your `read_board` raised it on purpose, from the line `raise IOError('two pieces on one cell')`.
- The test then failed because it didn't expect that error. A test of a bad file normally wraps the call in `with pytest.raises(IOError):`. Without that wrapper, the error escapes and the test fails.

Before I can say whether the problem is the test or the code, I need to see the test. Could you paste the top of the failure report? It's the part just **above** `filename = 'test_bad_config.txt'`, the part that starts with `def test_read_board` and shows the lines up to the `read_board(...)` call. I also need to know where `test_bad_config.txt` is, and what's in it.

**Question:** in Codio, which file is `test_read_board` in? Is it your `test_hive.py`, or a test file Codio supplied?

---
---


Good. That fits what the error said: `read_board` raised `IOError` on a file with two pieces on one cell, which is its job. Only the test data was wrong.

Your Codio `hive.py` runs the same `read_board` as your laptop copy. So the Codio and laptop copies are in sync for this function.

**Question:** do you want to go on with `is_one_hive` now, or stop here so I can commit tonight's notes?

---
---


Yes, you're right. `read_board` is not finished. It checks rules 1–6 only. The two missing checks are:

| rule | invalid when | needs | status |
|---|---|---|---|
| 7 | the pieces aren't all connected | `is_one_hive` | not written |
| 8 | neither side has a legal move | `exists_white_move`, `get_black_move` | not written |

I took rules 7 and 8 from Worksheet 13, which got them from the brief. I haven't re-read the brief's wording tonight.

That is why Worksheet 13 stays 🟡 (partly done) and `project-2.md` says "rules 7–8 wait on `is_one_hive` / `exists_white_move`". The 10 passing tests only show that rules 1–6 are right. They would also pass for a file with two separate groups of pieces. So `read_board` still accepts some invalid files.

The order to finish it:
1. `is_one_hive`, then add rule 7 to `read_board` and its tests.
2. The move functions, then rule 8 and its tests. This also means rechecking row 8 of `test_read_board`.

**Question:** do you want to start `is_one_hive` now, or stop here so I can commit tonight's notes?

---
---
