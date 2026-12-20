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
    assert len(B) == ?1
    assert piece_at(1, 2, B).side == ?2
    assert type(piece_at(0, 1, B)) == ?3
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

## Done

- 19/12: `read_board` pass 1 — rules 1–5 typed and checked. Brief example → 5 pieces, `conf2str` matches; duplicate `(n, m)`, missing queen, two white queens, two black queens all raise `IOError` (tutor-run).
- Still to do: `test_read_board` (§4; paused 19/12 before typing it — `?1` (`len(B)` for the brief example) is the open question) and rules 6–8 (rule 6 can use `is_surrounded` now; rules 7–8 need `is_one_hive`, `exists_white_move`, `get_black_move`).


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
