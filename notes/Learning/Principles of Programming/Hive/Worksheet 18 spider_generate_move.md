---
topic: "Hive project — Spider.generate_move"
lecture: "Brief's Additional hints (1-step paths → 2-step → 3-step); [[Worksheet 16 spider_can_follow_steps]] (reused for the check); [[45 Functional programming and comprehensions]] (nested comprehension, 00:11:23)"
source: "Project brief: Spider.generate_move"
format: "cut depth (project-2 Schedule): one case → skeleton → tests table"
---
# Worksheet 18 — Spider.generate_move
Back to [[project-2]] · previous: [[Worksheet 17 queen_generate_move]]
## 1. The contract in one line
```python
def generate_move(self, B: Board) -> Steps | None:
    '''returns steps corresponding to a legal move of this spider
    if no legal move available, returns None'''
```
**Plain words:** build **every** 3-step path starting next to the spider (6 × 6 × 6 = 216 of them, most of them illegal). Go through them one by one; the **first** one that `can_follow_steps` accepts comes back; if none does, return `None`.

The brief's hint builds the paths in rounds: all 1-step paths (6), then extend each one by each of the 6 directions to get the 2-step paths (36), then once more for the 3-step paths (216).
> [!note] Not from the lecture
> The brief's hint says "use `can_step`, `is_one_hive`". Calling `can_follow_steps(path, B)` wraps both in one check (same as Worksheet 17). The nested comprehension (two `for`s in one `[...]`) is from lecture 45 (00:11:23); the brief's hint only describes the idea.
## 2. One case (the only question before the code)
Board `B1`, white spider `ws1` at `(-1,-1)`:

```
 .  s  q     ← y = 1     bs1 (0,1),  bq1 (1,1)
 Q  S  .     ← y = 0     wq1 (-1,0), ws2 (0,0)
 S  .  .     ← y = -1    ws1 (-1,-1)
          x = -1  0  1
```
Round 1 (6 one-step paths): the six cells around `(-1,-1)`, e.g. `[(0,-1)]`, `[(-1,0)]`, …
Round 2 (36): each of those extended by the six directions, e.g. `[(0,-1), (1,-1)]`.
Round 3 (216): `[(0,-1), (1,-1), (1,0)]` is one of them — and it is a legal move (spider walks along the bottom edge of the hive, then up). The only other legal one is `[(-2,0), (-2,1), (-1,1)]` (round the left side).
## 3. Skeleton — fill the `?` in `hive.py`
```python
  def generate_move(self, B: Board) -> Steps | None:
    dirs = [(1,0), (0,1), (-1,1), (-1,0), (0,-1), (1,-1)]
    paths = [[(self.x + d[0], self.y + d[1])] for d in dirs]
    for n in range(?1):
      paths = [path + [(?2, ?3)] for path in paths for d in dirs]
    for path in paths:
      if self.can_follow_steps(?4, B):
        return ?4
    return None
```
- Line 3 is round 1: a list of six one-step paths.
- The `for n in range(?1)` loop runs the extension rounds. Round 1 is already done, so how many more are needed to reach 3 steps?
- In the comprehension, each existing `path` is extended by one more cell: the **last cell of `path`** plus the direction `d`.
- The last `for` tries each finished path in turn, like Worksheet 17.
## 4. Tests — the calls are picked, you fill "expected" and type them
Boards: `B1` as before; the others are built inside the test.
| # | call | expected |
|---|---|---|
| 1 | `ws1.generate_move(B1)` | one of the two legal paths from §2: `in [[...], [...]]` |
| 2 | `ws2.generate_move(B1)` | ? |
| 3 | `s.generate_move([s, Queen(5,5,False)])` with `s = Spider(0,0,True)` | ? (spider far from the queen) |
| 4 | `s.generate_move([s, Queen(1,0,False), Queen(-1,0,True)])` with `s = Spider(0,0,True)` (spider between two queens) | ? |
| 5 | `s.generate_move([s, Queen(1,0,False)])` with `s = Spider(0,0,True)` | `in [[(0,1),(1,1),(2,0)], [(1,-1),(2,-1),(2,0)]]` (round the queen either way) |
## Done
- 24/12: worksheet built (cut depth). Blanks `?1 = 2`, `?2 = path[-1][0] + d[0]`, `?3 = path[-1][1] + d[1]`, `?4 = path` — all right first time. `Spider.generate_move` typed in `hive.py` (tutor-run: `ws1` on `B1` → `[(0,-1),(1,-1),(1,0)]`, `ws2`/`bs1` → `None`; pytest 14 passed). Typo: `self.x +d[0]` (missing space), tidy in pass 3.
- 24/12: §4 row 3 → `None` (first guess was `True`: type is `Steps | None`, never a bool; picture of the far queen switched the format). Row 4 → `None` (reason right: lifting the spider splits the two queens). Row 2 took three tries: first said still one hive; the adjacency table (`(1,1)` is not a neighbour change) and a picture fixed it.
- 24/12: `test_spider_generate_move` typed (5 asserts). Slips on the way: wrong second path in row 1 (`(0,-1),(1,-1),(0,-2)`, not a legal path), `s` used before defined, table text pasted into an assert (SyntaxError), row 5 expected `None` instead of the two-path list. All fixed after review. `python -m pytest`: **15 passed** (tutor-run).


Worksheet 18 is linked: open `Hive/Worksheet 18 spider_generate_move.md` in Obsidian.

Today is Thu 24 Dec. `python -m pytest` passes all 14 tests. `Spider.generate_move`, `exists_white_move`, `get_black_move`, `endgame` and `main` are the functions left. `Spider.generate_move` is the hardest, so we start there.

**The contract:** `Spider.generate_move(B)` returns the steps of a legal move for this spider, or `None` if it has none.

**In plain words:** build every 3-step path that starts next to the spider (6 × 6 × 6 = 216). Test them one at a time with `can_follow_steps`, which you already wrote. Return the first one that passes. If none passes, return `None`. This is the brief's own hint: 6 one-step paths, then 36 two-step paths, then 216 three-step paths.

**One case:** `ws1` at `(-1,-1)` on `B1`. Of the 216 paths, two are legal:
- `[(0,-1), (1,-1), (1,0)]`
- `[(-2,0), (-2,1), (-1,1)]`

**Skeleton to type into `hive.py`, inside `class Spider`:**

```python
  def generate_move(self, B: Board) -> Steps | None:
    dirs = [(1,0), (0,1), (-1,1), (-1,0), (0,-1), (1,-1)]
    paths = [[(self.x + d[0], self.y + d[1])] for d in dirs]
    for n in range(?1):
      paths = [path + [(?2, ?3)] for path in paths for d in dirs]
    for path in paths:
      if self.can_follow_steps(?4, B):
        return ?4
    return None
```

The `paths = ...` line has already built the 6 one-step paths. The `for n in range(?1)` loop extends every path by one more step each time it runs.

**Question 1:** how many times must that loop run to turn 1-step paths into 3-step paths? That is `?1`.

Two other things:
- Several notes in `notes/Learning/` show as modified in `git status` and aren't from this session. I'll leave them out of the commit.
- `Spider.generate_move` is still a stub, so it returns `None`. When we reach `read_board` rule 8, it will need `exists_white_move` and `get_black_move` first.

---
---


Right, `?1 = 2`. Round 1 is already built, and two more rounds give 3 steps.

```python
    for n in range(2):
      paths = [path + [(?2, ?3)] for path in paths for d in dirs]
```

**Question 2:** each existing `path` gets one more cell added. The new cell is the last cell of `path`, moved by `d`. The last cell is `path[-1]`, which is a tuple like `(0,-1)`.

Take `path = [(0,-1)]` and `d = (1,0)`. The new cell should be `(1,-1)`.

What goes in `?2`, the new x? (`?3`, the new y, comes after.)

---
---


Right, `?2 = path[-1][0] + d[0]`. Check: `(0,-1)` and `d = (1,0)` give x = 0 + 1 = 1.

```python
      paths = [path + [(path[-1][0] + d[0], ?3)] for path in paths for d in dirs]
```

**Question 3:** what goes in `?3`, the new y? Same case: `path[-1] = (0,-1)`, `d = (1,0)`, and the new cell is `(1,-1)`.

---
---


Yes, `?3 = path[-1][1] + d[1]`. Check: -1 + 0 = -1, so the new cell is `(1,-1)`.

```python
      paths = [path + [(path[-1][0] + d[0], path[-1][1] + d[1])] for path in paths for d in dirs]
```

**Question 4:** the last loop tries each finished path in turn:

```python
    for path in paths:
      if self.can_follow_steps(?4, B):
        return ?4
```

`?4` appears twice. It is the same thing both times. What goes in `?4`?

---
---


Yes, `?4 = path`, in both places.

Here is the whole function with every blank filled in:

```python
  def generate_move(self, B: Board) -> Steps | None:
    dirs = [(1,0), (0,1), (-1,1), (-1,0), (0,-1), (1,-1)]
    paths = [[(self.x + d[0], self.y + d[1])] for d in dirs]
    for n in range(2):
      paths = [path + [(path[-1][0] + d[0], path[-1][1] + d[1])] for path in paths for d in dirs]
    for path in paths:
      if self.can_follow_steps(path, B):
        return path
    return None
```

Type it into `Spider.generate_move` in `hive.py`, replacing the docstring stub. Tell me when it's in and I'll run a quick check against `ws1` on `B1`.

---
---


The function is correct. I ran it and got these results:
- `ws1.generate_move(B1)` returns `[(0,-1), (1,-1), (1,0)]`. That is one of the two legal paths from §2.
- `ws2` and `bs1` on `B1` return `None`.
- A lone spider next to a queen returns `[(0,1), (1,1), (2,0)]`. That is one of the two legal paths round the queen.
- `python -m pytest` still passes all 14 tests. I haven't added `test_spider_generate_move` yet.

**Line by line**

| Line | What it does |
|---|---|
| `dirs = [...]` | The six steps a piece can take: one entry for each neighbouring cell. |
| `paths = [[(self.x + d[0], self.y + d[1])] for d in dirs]` | For each direction `d`, make a path of one step: the neighbour cell in that direction. The result is a list of 6 paths, such as `[[(0,-1)], [(-1,0)], ...]` for `ws1`. The path does not include the spider's own cell, because `Steps` never does. |
| `for n in range(2):` | Run the extension twice, because the 1-step paths need two more steps. The variable `n` is never used. It only counts. |
| `paths = [path + [(...)] for path in paths for d in dirs]` | Take every existing `path` and every direction `d`. Add one new cell to the end of `path`. The new cell is the last cell, `path[-1]`, moved by `d`. The old list `paths` is replaced. It starts with 6 paths, grows to 36 after the first round and 216 after the second. |
| `for path in paths:` | Go through all 216 paths in order. |
| `if self.can_follow_steps(path, B):` | Ask your Worksheet 16 method whether this path is legal. It checks for 3 different cells, each step legal, and one hive after lifting the spider. |
| `return path` | Stop at the first legal path. The `return` ends the whole function. |
| `return None` | The loop ended without a legal path, so the spider has no move. |

**Two things to know**
- Many of the 216 paths are nonsense, for example a path that goes east and then straight back west. `can_follow_steps` rejects those, so `generate_move` doesn't have to.
- `[path + [...] for path in paths for d in dirs]` reads like two loops, outer `path` and inner `d`. It is the nested comprehension from lecture 45 (00:11:23). Each of the 6 paths meets each of the 6 directions, which is where 6 × 6 comes from.

Line 197 has `self.x +d[0]` with the space missing before `d`. It works, but it is worth tidying in pass 3.

Next are the §4 tests. You fill in the expected values and type the asserts. Here are rows 2, 3 and 4:

| #   | call                                                                                                           | expected |
| --- | -------------------------------------------------------------------------------------------------------------- | -------- |
| 2   | `ws2.generate_move(B1)`                                                                                        | ?        |
| 3   | `s.generate_move([s, Queen(5,5,False)])`, `s = Spider(0,0,True)` (spider far from the queen)                   | None     |
| 4   | `s.generate_move([s, Queen(1,0,False), Queen(-1,0,True)])`, `s = Spider(0,0,True)` (spider between two queens) | None     |

**Question 5:** what is the expected value for row 3, the spider far from the queen? Say why in a few words.

---
---


You said "not sure", so here is the board, and a number check.

First, `generate_move` never returns `True` or `False`. Its type is `Steps | None`, so the answer is either a list of 3 cells or `None`.

**Row 3.** The spider `s` is at `(0,0)` and the queen is at `(5,5)`:

```
 y=5                      q
 y=4
 y=3
 y=2
 y=1
 y=0   S
      x=0 1 2 3 4 5
```

Rule 0 says every step must land on an empty cell that touches some other piece. The only other piece is the queen at `(5,5)`.

| Step 1 candidate | touches the queen? |
|---|---|
| `(1,0)` | no, the queen is 5 cells away |
| `(0,1)` | no |
| `(-1,1)` | no |
| `(-1,0)` | no |
| `(0,-1)` | no |
| `(1,-1)` | no |

All six first steps touch nothing. So `can_follow_steps` rejects all 216 paths, and the loop ends without a `return path`.

What does the function return when the loop ends with no legal path? Give the value for row 3.

---
---


Yes, `None`. No first step touches the queen, so every path fails and the loop falls through to `return None`.

**Row 4.** The spider `s` is at `(0,0)`, with a black queen at `(1,0)` and a white queen at `(-1,0)`:

```
 y=0   Q  S  q
      x=-1 0  1
```

Rule 2 says that after you lift the spider, the pieces left must still be one connected hive.

What is the expected value for row 4? Say why in a few words.

---
---


Yes, that is the reason, and it gives the value: row 4 is `None`. Without the spider in the middle, the two queens at `(-1,0)` and `(1,0)` don't touch, so Rule 2 fails for every path.

**Row 2.** `ws2.generate_move(B1)`, with `ws2` at `(0,0)` on `B1`:

```
 .  s  q     ← y = 1     bs1 (0,1),  bq1 (1,1)
 Q  S  .     ← y = 0     wq1 (-1,0), ws2 (0,0)
 S  .  .     ← y = -1    ws1 (-1,-1)
          x = -1  0  1
```

Lift `ws2` off the board. Do the other four pieces still form one hive? What is the expected value?

---
---


Not quite. Check each pair against the six neighbour changes `(1,0), (0,1), (-1,1), (-1,0), (0,-1), (1,-1)`. Two pieces touch only if the difference between their cells is one of those.

| pair | difference | touch? |
|---|---|---|
| `ws1 (-1,-1)` and `wq1 (-1,0)` | `(0,1)` | yes |
| `bs1 (0,1)` and `bq1 (1,1)` | `(1,0)` | yes |
| `wq1 (-1,0)` and `bs1 (0,1)` | `(1,1)` | ? |

Fill in the `?` for the last row. Does that pair touch? Then what does that mean for the hive without `ws2`, and what is the expected value for row 2?

---
---


Not quite. `(1,1)` is not in the list of six neighbour changes. `(1,0)` and `(0,1)` are, but `(1,1)` is not, so those two pieces do not touch.

Here is `B1` with `ws2` lifted off:

```
 .  s  q     ← y = 1     bs1 (0,1),  bq1 (1,1)
 Q  .  .     ← y = 0     wq1 (-1,0)           ← ws2 removed
 S  .  .     ← y = -1    ws1 (-1,-1)
          x = -1  0  1
```

The pieces fall into two groups:
- `Q` and `S` on the left, which touch each other
- `s` and `q` at the top, which touch each other

Nothing links the two groups, and `(0,0)`, the gap between them, is now empty.

So with `ws2` lifted, is it one hive? And what is the expected value for row 2?

If this is getting confusing, say so and we can pause here. I'll save exactly where we stopped.

---
---


Right. Without `ws2` the pieces form two groups, so Rule 2 fails for every path and row 2 is `None`.

**Where the expected values stand:**

| # | call | expected |
|---|---|---|
| 1 | `ws1.generate_move(B1)` | `in [[(0,-1),(1,-1),(1,0)], [(-2,0),(-2,1),(-1,1)]]` |
| 2 | `ws2.generate_move(B1)` | `None` |
| 3 | lone spider, far queen | `None` |
| 4 | spider between two queens | `None` |
| 5 | spider and one queen | `in [[(0,1),(1,1),(2,0)], [(1,-1),(2,-1),(2,0)]]` |

Rows 1 and 5 are the two-answer style from the brief and Worksheet 17.

**Your turn:** type `test_spider_generate_move` into `test_hive.py` with these five asserts. Use `is None` for the `None` rows, as in `test_queen_generate_move`. Build `B1` inside the test, and give each row its own board.

Tell me when it's typed and I'll run `python -m pytest`.

---
---


Yes, but only inside the new test function. Each test function in a pytest file is separate. Variables made inside `test_queen_can_follow_steps` don't exist inside the next test. That is why your earlier tests each rebuild `ws1`, `wq1`, `B1` and the rest.

You need:

- **Rows 1 and 2:** the five `B1` pieces and `B1` itself. Copy them from `test_spider_can_follow_steps`.
- **Rows 3, 4 and 5:** a new spider `s = Spider(0,0,True)` and a board for each row. For example, for row 3: `B3 = [s, Queen(5,5,False)]`. You can reuse the name `s` for all three rows, because each row's board holds the same spider at `(0,0)`.

The test starts like this:

```python
def test_spider_generate_move():
    # B1 pieces and board as before
    ...
    # row 1
    assert ws1.generate_move(B1) in [[...], [...]]
```

Type it and tell me when it's in.

---
---


Rows 1 and 2 are mostly right. Rows 3 and 4 aren't done yet, and the file currently has a syntax error, so `pytest` can't run. Four things to fix:

| line | problem | fix |
|---|---|---|
| 289 | The second path in the list is wrong. `(1,-1)` to `(0,-2)` has a difference of `(-1,-1)`, which isn't a neighbour change. | Use the other legal path from §2: `[(-2,0), (-2,1), (-1,1)]`. |
| 291 | `s` doesn't exist in this test yet. | Add `s = Spider(0,0,True)` on the line before it. |
| 292 | You pasted the table text `, s = Spider(0,0,True)` into the assert. That is the syntax error. | The assert should be `assert s.generate_move([s, Queen(1,0,False), Queen(-1,0,True)]) is None`. |
| end | Row 5 is missing. | Add it after you fix the lines above. |

Row 5 is `s.generate_move([s, Queen(1,0,False)])`, and the expected value is two paths, so it uses the `in [[...], [...]]` style, like row 1.

Fix lines 289 to 292 and add row 5, then tell me and I'll run `python -m pytest`.

---
---


You've made progress. Lines 289 to 292 are now correct. Two lines are still wrong:

**Line 293** still has the pasted text. Delete everything from `, s = Spider(0,0,True)` up to `is None`:

```python
    assert s.generate_move([s, Queen(1,0,False), Queen(-1,0,True)]) is None
```

**Line 294** is row 5. The expected value isn't `None`. Check the earlier run: a lone spider next to one queen returned `[(0, 1), (1, 1), (2, 0)]`, so it does have legal moves. Use the two-path style from row 1:

```python
    assert s.generate_move([s, Queen(1,0,False)]) in [[(0,1),(1,1),(2,0)], [(1,-1),(2,-1),(2,0)]]
```

Fix those two lines and tell me when they're in.

---
---


`Spider.generate_move` and its test are done. That leaves `exists_white_move`, `get_black_move`, `endgame` and `main`.

**Next is `exists_white_move` and `get_black_move`.** They're short and use the `generate_move` methods you've now written for both piece types.

**`exists_white_move(B)`** returns `True` if White has at least one legal move. In plain words, go through the white pieces and ask each one for a move.

**Question 1:** if the board is `B1`, which white pieces would you ask, and what would you do with each answer? Answer in your own words. No code yet.

---
---


I added a one-line comment above each assert in `test_spider_generate_move`, in the same style as the other tests. `python -m pytest` still gives 15 passed.

Back to `exists_white_move(B)`. It returns `True` if White has at least one legal move. In plain words, go through the white pieces and ask each one for a move.

**Question 1:** on `B1`, which pieces would you ask, and what would you do with each answer? Answer in your own words. No code yet.

---
---


About 4 to 5 hours of work is left. Here is the list, with my estimates:

| Left | What | Estimate |
|---|---|---|
| `exists_white_move` + 5 tests | A loop over the white pieces, using `generate_move` | 30–40 min |
| `get_black_move` + 5 tests | The same loop for Black, returning the piece and its steps | 40–50 min |
| `read_board` rule 8 | One extra check, once the two functions above exist | 15 min |
| `endgame` + 5 tests | Win, draw or continue, using `is_surrounded` and the two functions above | 40–50 min |
| `main` | The input loop, parsing moves, PASS, QUIT, saving, and never crashing. This is the biggest piece, and it carries most of the 40% for requirements. | 1.5–2 h |
| Running every scenario | Play through each case in the brief, including bad inputs | 30–45 min |
| Codio copy | Copy `hive.py` and `test_hive.py` across, including `Spider.generate_move`, and check it's green | 15 min |
| Pass 3 tidy | Minimal, such as the `self.x +d[0]` space | 15 min |

**What counts as done:** 13 of the 18 required items are written and tested. `Spider.generate_move` was the hardest one and it's done.

**Time:** the due date is Sun 3 Jan, and today is Thu 24 Dec. The plan was to finish by Wed 23 or Thu 24, so we're about a day behind. That still leaves most of 25 Dec to 2 Jan free. If we do the two short functions tonight and `main` tomorrow, you finish about 26 Dec.

**Open item:** `get_piece` crashes on malformed names like `''` or `'Sx'`. We decide the guard when we write `main`.

Back to the question. For `exists_white_move` on `B1`, which pieces would you ask, and what would you do with each answer?

---
---


Enjoy your meal. I've saved where we stopped, and the notes are committed and pushed.

**State:**
- `Spider.generate_move` and `test_spider_generate_move` are done. `python -m pytest` gives 15 passed.
- Next is `exists_white_move`, with Question 1 still open: which white pieces would you ask, and what would you do with each answer?
- The other notes in `notes/Learning/` that were already modified before this session are still uncommitted. I left them alone.

**Still to do today:**
1. `exists_white_move` and `get_black_move`, with 5 tests each.
2. `read_board` rule 8.
3. `endgame`, with 5 tests.
4. `main`.
5. Run every scenario in the brief.
6. Copy the files to Codio.

When you're back, just answer Question 1 and we carry on. At the end I'll add the session rating to `00 Progress.md`.

---
---
