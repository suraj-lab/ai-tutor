---
topic: "Hive project — Queen.is_surrounded"
lecture: "[[10 Codio - cross_check]] (return False inside the loop, True after it); [[08 Dictionaries, tuples and strings]] (tuple indexing `d[0]`); uses piece_at ([[Worksheet 03 piece_at]])"
source: "Project brief: Endgame (definition of surrounded); Queen.is_surrounded"
format: "cut depth (project-2 Schedule): one case → skeleton → tests table"
---
# Worksheet 08 — Queen.is_surrounded

Back to [[project-2]] · previous: [[Worksheet 07 coords2rel]]

## 1. The contract in one line

Brief, "Endgame": *"the queen of a side is surrounded if it has some piece (either of the same side or the opposite) in all the cells adjacent to its location."*

**Plain words:** all six neighbours of the queen are occupied → `True`. One empty neighbour is enough for `False`.

## 2. One case (the only question before the code)

```
  . s q      ← y = 1
 Q S .       ← y = 0
S . .        ← y = -1
```

`bq1` is at `(1, 1)`. Is it surrounded? Name one empty neighbour. **?**

## 3. Skeleton — fill the `?` in `hive.py`

The six neighbour changes are the ones from [[Worksheet 01 directions]]. The loop shape is `cross_check`'s: **return `False` the moment something fails, `True` only after the loop** ([[10 Codio - cross_check]]).

```python
  def is_surrounded(self, B: Board) -> bool:
    for d in [(1,0), (0,1), (-1,1), (-1,0), (0,-1), (1,-1)]:
      if piece_at(self.x + ?, self.y + ?, B) == ?:
        return ?
    return ?
```

`d` is one tuple, e.g. `(1, 0)`; `d[0]` is its x change, `d[1]` its y change.

## 4. Tests — the calls are picked, you fill "expected" and type them

Extra board for a surrounded queen (type it in the test):

| name | piece | position |
|---|---|---|
| `q` | `Queen(..., True)` | (0, 0) |
| ring | six `Spider(..., False)` | (1,0), (0,1), (-1,1), (-1,0), (0,-1), (1,-1) |

`B2 = [q]` + the six spiders.

| # | call | expected |
|---|---|---|
| 1 | `bq1.is_surrounded(B1)` | ? |
| 2 | `wq1.is_surrounded(B1)` | ? |
| 3 | `q.is_surrounded(B2)` | ? |
| 4 | `q.is_surrounded(B2` with the spider at (1,0) left out`)` | ? |
| 5 | `q.is_surrounded([q])` | ? |

Write each as `assert ... == True` / `== False`, then `python -m pytest`.
