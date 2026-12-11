---
topic: "Hive project — the six directions as (x, y) changes"
source: "Project brief: coordinate system section, hexagon-grid.jpg, Spider.generate_move hint"
---
# Worksheet 01 — the six directions

Back to [[project-2]] · previous: [[Worksheet 00 the game]]

Every rule (Rule 0, Rule 1, one hive, surrounded, the `\ - /` notation) needs one thing: **the six neighbours of a cell `(x, y)`**. Work them out here before any code.

Given by the brief:

| Change | Direction | Source |
|---|---|---|
| `(x+1, y)` | east | brief, coordinate section |
| `(x, y+1)` | north-east | brief, coordinate section |
| `(x-1, y+1)` | north-west | brief, spider hint; you confirmed in Check 1 |

The cells around `(0, 0)`:

```
     (-1,1)  (0,1)  (1,1)
  (-1,0)  (0,0)  (1,0)
(-1,-1) (0,-1) (1,-1)
```

## Fill in

| Change       | Cell from (0,0) | Direction  |
| ------------ | --------------- | ---------- |
| `(x-1, y)`   | -1,0            | west ✅     |
| `(x, y-1)`   | 0,-1            | south west ✅ |
| `(x+1, y-1)` | 1,-1            | south east ✅ |

**Check:** which two cells in the picture above are **not** neighbours of `(0, 0)`?

> **(-1,-1) and (1,1)** ✅. They sit on the far corners, two cells away. Both x and y change in the **same** direction there, but in every neighbour either one coordinate stays the same or they change in **opposite** directions.

## Result: the six neighbours of `(x, y)`

| Change | Direction |
|---|---|
| `(x+1, y)` | east |
| `(x-1, y)` | west |
| `(x, y+1)` | north-east |
| `(x-1, y+1)` | north-west |
| `(x, y-1)` | south-west |
| `(x+1, y-1)` | south-east |

Next: [[Worksheet 02 constructors]].


✅ Yes. Both sides would have to pass one after the other, so the program prints *"Game over. Draw."*

**That's the whole game covered:** board, pieces, the five movement rules, move notation, and the end of the game. You got all 10 checks, and two of them needed a second look. Everything is written up in **Worksheet 00 the game**.

## Next: the six directions in numbers

Every rule needs the same thing: **the 6 neighbours of a cell `(x, y)`** as coordinate changes. You already have three of them:

| Change | Direction |
|---|---|
| `(x+1, y)` | east |
| `(x, y+1)` | north-east |
| `(x-1, y+1)` | north-west |

```
     (-1,1)  (0,1)  (1,1)
  (-1,0)  (0,0)  (1,0)
(-1,-1) (0,-1) (1,-1)
```

I've linked **Worksheet 01 directions** with the remaining three to fill in.

**First one:** which direction is `(x-1, y)`?

---
---


Good first step: you put in `x = 0, y = 0` and found the actual cells. That's the "check with a number" method. The column wants a **compass direction** for each, though, like east or north-east.

Find your first cell, `(-1, 0)`, in the picture:

```
     (-1,1)  (0,1)  (1,1)
  (-1,0)  (0,0)  (1,0)
(-1,-1) (0,-1) (1,-1)
```

It's in the same row as `(0, 0)`, directly to its left. **Which of the six directions is that?**

---
---


✅ Yes, west. I've kept your cell column in the worksheet and added a direction column next to it.

| Change | Cell from (0,0) | Direction |
|---|---|---|
| `(x-1, y)` | (-1,0) | west ✅ |
| `(x, y-1)` | (0,-1) | ? |
| `(x+1, y-1)` | (1,-1) | ? |

```
     (-1,1)  (0,1)  (1,1)
  (-1,0)  (0,0)  (1,0)
(-1,-1) (0,-1) (1,-1)
```

Next, `(0, -1)` is in the row below `(0, 0)`. **Is it below-left or below-right of `(0, 0)`, and what's that direction's name?**

---
---


✅ Both right. Here are all six:

| Change | Direction |
|---|---|
| `(x+1, y)` | east |
| `(x-1, y)` | west |
| `(x, y+1)` | north-east |
| `(x-1, y+1)` | north-west |
| `(x, y-1)` | south-west |
| `(x+1, y-1)` | south-east |

Opposite directions undo each other. East is `+1` on x and west is `-1`. North-east is `+1` on y and south-west is `-1`.

```
     (-1,1)  (0,1)  (1,1)
  (-1,0)  (0,0)  (1,0)
(-1,-1) (0,-1) (1,-1)
```

**Last check:** the picture has 8 cells around `(0, 0)`, but a cell only has 6 neighbours. **Which two cells in the picture are *not* neighbours of `(0, 0)`?**

---
---


The coordinate grid just above the question. Here it is again, with `(0, 0)` in brackets:

```
     (-1,1)   (0,1)   (1,1)
  (-1,0)  [(0,0)]  (1,0)
(-1,-1)  (0,-1)  (1,-1)
```

There are 8 cells around `(0, 0)`, but only 6 of them are neighbours. You've just named those 6 in your table.

**Which two cells are left over?**

---
---
