---
topic: "Hive project — Piece.can_step"
lecture: "[[03 Conditions]] (if, and, not); [[10 Codio - cross_check]] (loop + return); [[01 Simple data types]] (`%` remainder, 00:11:17–00:11:28); uses piece_at; rules from [[Worksheet 00 the game]] Parts 3a–3b"
source: "Project brief: Rule0, Rule1 (Freedom to Move), Piece.can_step"
format: "cut depth (project-2 Schedule): one case → skeleton → tests table"
---
# Worksheet 09 — Piece.can_step

Back to [[project-2]] · previous: [[Worksheet 08 is_surrounded]]

## 1. The contract in one line

```python
def can_step(self, from_x, from_y, to_x, to_y, B) -> bool:
    '''checks if this piece could make a step to the cell (to_x, to_y)
    if it was in the cell (from_x, from_y) on B instead of where it is now,
    respecting Rule0 and Rule1'''
```

**Plain words:** one step from `from` to `to` is allowed when all four hold:

| check | from | in plain words |
|---|---|---|
| a | Rule0 | `to` is empty |
| b | Rule0 | some piece **other than this one** touches `to` (this piece is lifted, so it doesn't count) |
| c | step | `to` is one of the six neighbours of `from` |
| d | Rule1 | the two "gate posts" (the cells touching both `from` and `to`) are not **both** occupied by other pieces |

Gate posts ([[Worksheet 00 the game]] Part 3b): list the six directions **going round** — E, NE, NW, W, SW, SE. The posts of a step are the two directions **either side** of it in that list. Brief: *"cannot step to the west if … north west and south west are occupied"* — W sits between NW and SW.

## 2. One case (the only question before the code)

```
  . s q      ← y = 1
 Q S .       ← y = 0
S . .        ← y = -1
```

Can `bq1` step from `(1, 1)` to `(2, 1)` (east)? Which of checks a–d fails? **?**

## 3. Skeleton — fill the `?` in `hive.py`

```python
  def can_step(self, from_x : int, from_y : int, to_x : int, to_y : int, B: Board) -> bool:
    dirs = [(1,0), (0,1), (-1,1), (-1,0), (0,-1), (1,-1)]
    # a: to is empty
    t = piece_at(to_x, to_y, B)
    if t != None and t != ?:
      return False
    # b: another piece touches to
    touching = False
    for d in dirs:
      p = piece_at(to_x + d[0], to_y + d[1], B)
      if p != None and p != ?:
        touching = ?
    if not touching:
      return False
    # c + d: find the step's direction, then its two posts
    for i in range(6):
      if dirs[i] == (to_x - from_x, to_y - from_y):
        a = piece_at(from_x + dirs[i-1][0], from_y + dirs[i-1][1], B)
        b = piece_at(from_x + dirs[(i+1) % 6][0], from_y + dirs[(i+1) % 6][1], B)
        if a != None and a != self and b != None and b != self:
          return ?
        return ?
    return ?        # c failed: to is not a neighbour of from
```

Why `dirs[i-1]` and `dirs[(i+1) % 6]`: the posts are the list neighbours either side. For `i = 0` (E), `i-1` is `-1` → the last item (SE); for `i = 5` (SE), `(5+1) % 6` is `0` → back to E. Negative index: [[07 Lists and sets]]; `%`: [[01 Simple data types]].

> [!note] Not from the lecture
> `t != self` in check a lets a piece "step" onto its own real cell, which only matters for the Spider later. The brief doesn't say; it is my reading of "instead of where it is now".

## 4. Tests — the calls are picked, you fill "expected" and type them

Board B3 is the brief's Rule1 example; the mover `m = Spider(-1,0,True)` and five more white spiders at (-1,1), (0,1), (1,0), (0,-1), (1,-1).

| # | call | expected |
|---|---|---|
| 1 | `bq1.can_step(1, 1, 1, 0, B1)` | ? |
| 2 | `bq1.can_step(1, 1, 2, 1, B1)` | ? |
| 3 | `bq1.can_step(1, 1, 0, 1, B1)` | ? |
| 4 | `bq1.can_step(1, 1, 3, 1, B1)` | ? |
| 5 | `m.can_step(-1, 0, 0, 0, B3)` | ? |
