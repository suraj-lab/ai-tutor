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

Your answer: ______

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
| ?1 | how many parts a valid line has (rule 1) |
| ?2 | the four allowed letters (rule 2), as a list |

> [!warning] Limit
> If `raise` happens inside the loop, the file is never closed. Fine for a short program. Upgrade when the code can raise on a file we keep open (`with` or `try`/`finally`; not in the recordings yet).

## 4. Tests — the calls are picked, you fill "expected" and type them

Tests write a small file in the current folder, then call `read_board` on it. The test checks that a bad file raises `IOError`; that needs `pytest.raises`, which **is not in the recordings yet**, so we mark it when we reach it.

| # | file contents | call | expected |
|---|---|---|---|
| 1 | the brief's example (§2) | `read_board('ok.txt')` | a board with 5 pieces, no error |
| 2 | `X 0 0` | `read_board('bad.txt')` | `IOError` (rule 2) |
| 3 | `S a 0` | `read_board('bad.txt')` | `IOError` (rule 2) |
| 4 | `S 0 0` twice | `read_board('bad.txt')` | `IOError` (rule 3, next pass) |
| 5 | no black queen (`q`) | `read_board('bad.txt')` | `IOError` (rule 4, next pass) |

## Done

_(not yet — §3 is the first pass; rules 3–5 and the pieces come after the skeleton runs)_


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
