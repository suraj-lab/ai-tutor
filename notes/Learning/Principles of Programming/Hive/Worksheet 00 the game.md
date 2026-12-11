---
topic: "Hive project — understanding the game before any code"
source: "Project brief.docx (Basic notions, Moves, Endgame, Indication of moves, Board representation) and .guides/img pictures"
---
# Worksheet 00 — the game

Back to [[project-2]]. No code in this worksheet: only the rules, on real boards from the brief.

Fill in each `?` yourself. We go one part at a time.

---

## Part 1 — The board

The board is an endless **honeycomb**: six-sided cells packed together. Every cell touches exactly **6** others:

```
     NW   NE
   W   [@]   E
     SW   SE
```

There is **no** straight "north" or "south" neighbour. A honeycomb doesn't have one.

### How the program draws it as text

Each cell is one character with a space between cells. `.` means empty. **Each row is shifted one space further right than the row below it.** That shift is what makes the rows sit like a honeycomb.

The brief's picture of the six neighbours (`0`) of a black queen `q`:

```
  0 0 .
 0 q 0
. 0 0
```

- The top row is shifted right, so its first two cells sit **above-left** and **above-right** of `q`. Those are q's NW and NE neighbours. The third cell (`.`) is too far right to touch `q`.
- The bottom row is shifted left, so its last two cells sit **below-left** and **below-right** of `q`: SW and SE. The first cell (`.`) is too far left.

### Coordinates

Every cell has a pair `(x, y)`, with `(0, 0)` in the middle (brief's picture `hexagon-grid.jpg`).

| What the brief says | Meaning |
|---|---|
| `(n+1, m)` is east of `(n, m)` | **x** counts along a row |
| `(n, m+1)` is north-east of `(n, m)` | **y** counts up the slanted rows |

Labels in the brief's picture around the centre:

```
     (-1,1)  (0,1)  (1,1)
  (-1,0)  (0,0)  (1,0)
(-1,-1) (0,-1) (1,-1)
```

(Same shifting as the text drawing: each row up moves half a cell right.)

**Check 1.** From `(0, 0)`, the cell `(-1, 1)` sits above and to the left. Which of the six directions is that?

> North-west ✅

---

## Part 2 — Pieces, and the brief's example board B1

| Letter | Piece | Side | How it moves |
|---|---|---|---|
| `Q` | queen | White (you) | 1 step |
| `q` | queen | Black (computer) | 1 step |
| `S` | spider | White | exactly 3 steps |
| `s` | spider | Black | exactly 3 steps |

**Capital = White, lower case = Black.** Each side has exactly one queen and any number of spiders. Nothing new is ever placed. You only move what's already on the board.

The brief's example board `B1`:

| Piece | Side | (x, y) |
|---|---|---|
| S | White | (-1, -1) |
| Q | White | (-1, 0) |
| S | White | (0, 0) |
| s | Black | (0, 1) |
| q | Black | (1, 1) |

Drawn:

```
  . s q      ← y = 1
 Q S .       ← y = 0
S . .        ← y = -1
```

(x runs from -1 to 1 along each row.)

**Check 2.** How many of the black queen's six neighbours are occupied?

> First answer 2 ❌, then **1, only `s`** ✅ after drawing an extra ring of empty cells:
>
> ```
>    . . . .      ← y = 2
>   . s q .       ← y = 1
>  Q S . .        ← y = 0
> S . . .         ← y = -1
> ```
>
> Lesson: the printout stops at the outermost pieces, so neighbours can be **off the picture**. The `S` below `s` is two cells from `q`, not one.

---

## Part 3 — A move, and the five rules

A move = **lift** one piece → take **steps** → put it down. While the piece is lifted, **it doesn't count as being on the board**.

| Rule | Plain words |
|---|---|
| **Rule 0** | Every step lands on an **empty** cell that touches **at least one other piece**. You can't walk off into open space. |
| **Rule 1** (freedom to move) | To step from A to its neighbour B, look at the **two cells that touch both A and B**. If **both** are occupied, the gap is too narrow and the piece can't slide through. |
| **Rule 2** (one hive) | After lifting, the pieces left behind must still be **one connected group**. |
| **Rule 3** | A queen moves exactly **1** step. |
| **Rule 4** | A spider moves exactly **3** steps: all three cells different, never its starting cell, each one next to the last. |

Rule 1 in a picture (stepping west from `@`). The two cells touching both `@` and its west cell are its NW and SW:

```
  X .        X = occupied
 [w] @       w = target (west of @)
  X .
```

Both occupied → blocked. If either is empty → it can slide.

The brief says black queen `q` on B1 can move to `(0, 2)` or `(1, 0)`.

**Check 3.** Why can't the black queen step **east**, to `(2, 1)`? (Hint: remember the lifted piece doesn't count.)

> "That cell has no pieces around it" ✅ (refined: the only piece touching `(2, 1)` is `q` itself, which is lifted, so Rule 0 fails).

**Check 4 (Rule 1).** `P` steps east into the empty centre. Which two cells touch both `P` and the centre?

```
  a b .
 P . c
. d e
```

> **a and d** ✅. Both occupied, so the gate is shut and the step breaks Rule 1 (the brief's own example).

**Check 5 (Rule 2).** Lift `@`. Which piece is cut off?

```
  a b .
 @ . c
d . e
```

> First "d and a" ❌. Then, laying the neighbour pattern over `a`: **a still touches b** ✅. Chain a–b–c–e stays joined, and **only d** is cut off, so `@` can't move at all. Rule 2 is checked at the moment of lifting.

---

**Check 6 (Rule 4).** A spider goes `X → 1 → 2 → X`. What does that break?

> **It ends on its starting cell, which is not allowed** ✅.

---

## Part 4 — Writing a move (notation)

### 4a — Naming pieces

Spiders of one side are numbered **bottom row first**, and **left to right** within a row. Queens are always number 1 (`Q1`, `q1`).

Brief's example:

```
   s s S      ← y = 3
  . Q .       ← y = 2
 . S .        ← y = 1
. q .         ← y = 0
```

**Check 7.** There are two White spiders. Which one is `S1`?

> **The one in the lower row (y = 1)** ✅. (It's the middle cell of its row, which the brief calls "north-east of the black queen".)

### 4b — Pointing at a cell next to a piece

| Written | Cell |
|---|---|
| `\S2` | north-west of S2 |
| `-S2` | west of S2 |
| `/S2` | south-west of S2 |
| `S2\` | south-east of S2 |
| `S2-` | east of S2 |
| `S2/` | north-east of S2 |

Symbol **before** = a cell on the left; **after** = a cell on the right. The slant shows up or down.

**Check 8.** On B1, which cell is `\S2`?

```
  . s q      ← y = 1
 Q S .       ← y = 0
S . .        ← y = -1
```

> **S2 is the S next to Q (at (0, 0)). `\S2` is the empty cell above Q and west of s** ✅. That's `(-1, 1)`, matching the brief's test `rel2coords('\\S2', B1) == (-1, 1)`.

### 4c — A whole move

A move is: **the moving piece's name**, then **one target cell per step**, separated by spaces. A queen has 1 target and a spider has 3.

- Targets use the piece numbering from **before** the move.
- You can't point at a cell relative to the moving piece itself (it's lifted).
- The same cell can often be named more than one way. Any valid name is fine.

Brief's examples: `q1 S1\` and `s1 \s2 s2/ S2/`.

**Check 9.** On B1, write a move that sends the black queen to `(1, 0)`, the empty cell right of S2.

> **`q1 S2-`** ✅. Another valid name for the same cell: `q1 s1\` (south-east of s1).

---

## Part 5 — Turns and the end of the game

- White (you) moves first, then Black (computer), and so on alternately.
- If a side has **no legal move**, it must **pass**. Typing `PASS` is only accepted if White really has no legal move (otherwise: "You cannot pass.").
- After **every** move, check for the end:

| Situation | Result |
|---|---|
| Only the Black queen surrounded (all 6 neighbours occupied, by either side) | White wins |
| Only the White queen surrounded | Black wins |
| Both queens surrounded | Draw |
| Neither side can move (two passes in a row) | Draw |

- `QUIT` instead of a move: ask for a file name, save the board, stop.

**Check 10.** White types `PASS` (and really has no move). Black then has no legal move either. What happens?

> **Draw** ✅ ("Game over. Draw.").

---

## Done — summary

10 checks, 2 needed a second look (neighbours off the printed edge; `a` still touching `b`). Next: [[Worksheet 01 directions]].


The worksheet is in Obsidian at **Learning › Principles of Programming › Hive › Worksheet 00 the game**. Here's Part 1.

## Part 1: The board

The board is an endless **honeycomb** of six-sided cells. Every cell touches exactly **6** others, and there's no straight north or south:

```
     NW   NE
   W   [@]   E
     SW   SE
```

The program draws the board as text. Each cell is one character, and `.` means empty. **Each row is shifted one space further right than the row below it**, which is what makes the rows sit like a honeycomb. Here's the brief's own picture of the 6 neighbours (`0`) of a black queen `q`:

```
  0 0 .
 0 q 0
. 0 0
```

Every cell also has coordinates `(x, y)`, with `(0, 0)` in the middle. Here are the labels from the brief's diagram:

```
     (-1,1)  (0,1)  (1,1)
  (-1,0)  (0,0)  (1,0)
(-1,-1) (0,-1) (1,-1)
```

**Check 1:** From `(0, 0)`, the cell `(-1, 1)` sits above it and to the left. Which of the six directions is that?

---
---


**1. Shorter expressions: agreed, from the start.** I've added a table to `project-2.md` listing the tools you've been taught that replace whole loops, and where each fits in Hive:

- **List and set comprehensions with an `if` filter** (lecture 45). Use them for things like "the 6 neighbours of a cell", "all occupied cells", or "all the White pieces".
- **Nested comprehensions** (45, at 00:11:23). Use them to extend every spider path by every direction in one line.
- **`map`, `filter`, `enumerate`, `zip`, `sorted`** (48). Use them for things like reading a file line into numbers and numbering spiders in order.
- **`sum`, `min`, `max`.** Use them for counting occupied neighbours and finding the edges of the board.

One caveat: `any()`, `all()` and `lambda` would shorten some functions, but **they aren't in the recordings I have**. If one would really help, I'll point it out, mark it "not from the lecture", and you decide.

**2. Why bring anything over from Battleships?** The checklist is the feedback you got on Project 1. Its own note says to revisit it at the next project, so that the same points don't come up again. Most of it applies to any project, such as reusing helpers and not changing data you only meant to look at. It's step 3 work, after the program works. I reworded one item that clashed with your preference. "Readability over cleverness" is now **"short *and* readable"**. If you'd rather drop the checklist completely, say so and I'll remove it.

Back to the board:

```
     (-1,1)  (0,1)  (1,1)
  (-1,0)  (0,0)  (1,0)
(-1,-1) (0,-1) (1,-1)
```

**Check 1:** From `(0, 0)`, the cell `(-1, 1)` sits above it and to the left. Which of the six directions is that?

---
---


Starting again from the top.

## Part 1: The board

**The shape.** Picture a honeycomb that goes on forever. Each cell is a hexagon, and each hexagon touches **6** others: two above, two beside, two below.

```
     NW   NE          (above-left, above-right)
   W   [@]   E        (left, right)
     SW   SE          (below-left, below-right)
```

There is no "straight up" or "straight down", because hexagons don't line up that way.

**How the program prints it.** Each cell is one character, with a space between cells. `.` means an empty cell. **Every row is pushed one space further right than the row below it.** That shift is what makes the text look like a honeycomb.

The brief's example, with the 6 neighbours of `q` shown as `0`:

```
  0 0 .
 0 q 0
. 0 0
```

- Because the top row is pushed right, its first two cells sit above-left and above-right of `q`. Its third cell is too far right to touch `q`.
- Because the bottom row is pushed left, its last two cells sit below-left and below-right of `q`. Its first cell is too far left.

**Coordinates.** Each cell has an address `(x, y)`, and the middle cell is `(0, 0)`. The brief gives two facts:

| Change | Direction |
|---|---|
| x goes up by 1 | one step **east** (right) |
| y goes up by 1 | one step **north-east** (above-right) |

The cells around `(0, 0)`, laid out the same pushed-right way:

```
     (-1,1)  (0,1)  (1,1)
  (-1,0)  (0,0)  (1,0)
(-1,-1) (0,-1) (1,-1)
```

**Check 1:** From `(0, 0)`, the cell `(-1, 1)` sits above it and to the left. Which of the six directions is that?

---
---


✅ Yes, north-west. The brief's spider hint confirms it: it gives `(x-1, y+1)` as the "north west" step.

## Part 2: Pieces, and a real board

| Letter | Piece | Side | How far it moves |
|---|---|---|---|
| `Q` | queen | White (you) | 1 step |
| `q` | queen | Black (computer) | 1 step |
| `S` | spider | White | exactly 3 steps |
| `s` | spider | Black | exactly 3 steps |

**Capital letters are White and lower case are Black.** Each side has exactly one queen and any number of spiders. No pieces are ever added. You only move the ones already on the board.

Here is the brief's example board **B1**:

| Piece | (x, y) |
|---|---|
| S | (-1, -1) |
| Q | (-1, 0) |
| S | (0, 0) |
| s | (0, 1) |
| q | (1, 1) |

Printed, with x running from -1 to 1 along each row:

```
  . s q      ← y = 1
 Q S .       ← y = 0
S . .        ← y = -1
```

**Check 2:** The black queen `q` has 6 neighbouring cells. How many of them have a piece on them?

---
---


Not quite. Here's a format that makes it easier to see.

The printed board only shows the area that has pieces on it, so some of q's neighbours are **off the edge of the picture**. Here's the same board with an extra ring of empty cells drawn around it:

```
   . . . .      ← y = 2
  . s q .       ← y = 1
 Q S . .        ← y = 0
S . . .         ← y = -1
```

And here's the neighbour pattern again. Find `q`, then check the two cells above it, the one on each side, and the two below it:

```
  0 0 .
 0 q 0
. 0 0
```

Lay that pattern over `q` in the bigger board. **Which pieces are actually touching `q`?**

---
---


✅ Right, only `s`. Two things to remember:
- **The printout stops at the outermost pieces**, so some neighbours are off the edge of the picture.
- The `S` underneath `s` looks close, but it's **two cells** from `q`, not one.

## Part 3a: What a move is, and Rule 0

A move has three stages:
1. **Lift** one piece off the board.
2. Move it one **step** at a time to neighbouring cells.
3. **Put it down** where it finishes.

The key detail: **while the piece is lifted, it doesn't count as being on the board.** It can't be used as support.

**Rule 0:** every step must land on a cell that is
- **empty**, and
- **touching at least one *other* piece**.

In other words, you can't walk off into open space. You have to stay in contact with the hive.

The brief says the black queen on B1 can move to `(0, 2)` or `(1, 0)`:

```
   . . . .      ← y = 2
  . s q .       ← y = 1
 Q S . .        ← y = 0
S . . .         ← y = -1
```

**Check 3:** Why can't `q` step **east**, to the empty cell `(2, 1)` on its right?

---
---


✅ Close. One detail makes it exact: `(2, 1)` **does** touch a piece, and that piece is `q` itself. But `q` has been lifted, so it doesn't count. With `q` gone, nothing else touches `(2, 1)`, so Rule 0 blocks the step.

That's why the "lifted piece doesn't count" detail matters. It will matter again in the code.

## Part 3b: Rule 1, squeezing through a gap

Pieces are solid hexagons, so they have to **slide** between cells. For any step from cell A to its neighbour B, exactly **two cells touch both A and B**. Think of them as the two posts of a gate. **If both posts are occupied, the gap is too narrow** and the step isn't allowed. If either post is empty, the piece can slide through.

Here's the brief's example. `P` wants to step **east** into the empty centre cell. The other pieces are labelled so we can talk about them:

```
  a b .
 P . c
. d e
```

**Check 4:** Which two lettered cells touch **both** `P` and the empty centre cell?

---
---


✅ Yes, `a` and `d`. Both are occupied, so the gap is closed and P can't slide east. That's exactly the brief's example of breaking Rule 1.

## Part 3c: Rule 2, "one hive"

When you **lift** a piece, all the pieces left on the board must still form **one connected group**. "Connected" means you can get from any piece to any other by hopping between pieces that touch. If lifting a piece splits the group in two, that piece isn't allowed to move at all.

Here's the brief's example. `@` is the piece that wants to move, and the others are labelled:

```
  a b .
 @ . c
d . e
```

**Check 5:** Imagine `@` has been lifted off. Which piece is left **cut off** from the rest?

---
---


`d` is right. `a` isn't, though. Let's check `a` on its own.

With `@` lifted, the board is:

```
  a b .
 _ . c
d . e
```

The neighbour pattern again:

```
  0 0 .
 0 X 0
. 0 0
```

Lay the pattern over `a`. Its "same row" neighbours are the cells directly left and right of it.

**Which piece is `a` still touching?**

---
---


✅ Exactly. With `@` lifted, `a` touches `b`, `b` touches `c`, and `c` touches `e`, so those four still form one chain. **Only `d` is cut off.** That split breaks Rule 2, so `@` isn't allowed to move at all.

Rule 2 is checked **once, at the moment of lifting**. Rules 0 and 1 are checked **at every step**.

## Part 3d: How far each piece moves

**Rule 3, queen:** exactly **1 step** to any of its 6 neighbours, as long as Rules 0, 1 and 2 allow it.

**Rule 4, spider:** exactly **3 steps**, with these conditions:
- all three cells it visits are **different** from each other
- **none** of them is the cell it started on
- each step goes to a cell **next to** the previous one
- Rules 0, 1 and 2 still apply

**Check 6:** A spider starts on cell `X`. It steps to cell `1`, then to cell `2`, then **back onto `X`**. Which condition of Rule 4 does that break?

---
---


✅ Correct. Ending on its starting cell is banned, even though each single step was fine.

That covers all the movement rules. Next is how you **type** a move.

## Part 4a: Naming pieces

Each piece gets a name made of its **letter plus a number**:
- **Queens** are always number 1, so `Q1` is the White queen and `q1` is the Black queen.
- **Spiders** are numbered separately for each side, starting from the **bottom row** and going **left to right** within a row. The next row up carries on the count.

Here's the brief's example:

```
   s s S      ← y = 3 (top)
  . Q .       ← y = 2
 . S .        ← y = 1
. q .         ← y = 0 (bottom)
```

**Check 7:** There are two White spiders (`S`). Which one is `S1`?

---
---


✅ That's the right spider: the one in the **lower** row, `y = 1`, gets numbered first. One small correction: it's the middle cell of its row, so its x isn't 0. The brief describes it as "north-east of the black queen". For naming, all you need is the row order.

## Part 4b: Pointing at a cell next to a piece

To say *where* a piece moves, you name a cell **next to another piece**. You do that by putting `\`, `-` or `/` **before** or **after** that piece's name:

| Written | Cell |
|---|---|
| `\S2` | north-west of S2 |
| `-S2` | west of S2 |
| `/S2` | south-west of S2 |
| `S2\` | south-east of S2 |
| `S2-` | east of S2 |
| `S2/` | north-east of S2 |

**Memory trick:** a symbol *before* the name means a cell on the **left**, and *after* means a cell on the **right**. The slant shows up or down: `\S2` leans up-left, and `S2/` leans up-right.

Back to board B1:

```
  . s q      ← y = 1
 Q S .       ← y = 0
S . .        ← y = -1
```

**Check 8:** In B1, which cell is `\S2`? First work out which `S` is S2.

---
---


✅ Spot on. S2 is the `S` at `(0, 0)`, and `\S2` is the empty cell above-right of `Q` and left of `s`, which is `(-1, 1)`. The brief uses this exact case as a test: `rel2coords('\\S2', B1) == (-1, 1)`.

## Part 4c: A whole move

A typed move has two parts, separated by spaces:
1. **The name of the piece that moves.**
2. **One target cell for each step.** A queen has 1 target and a spider has 3.

The brief's examples are `q1 S1\` and `s1 \s2 s2/ S2/`.

Three details:
- Pieces in the targets are named by their positions **before** the move.
- You **can't** name a target relative to the piece that's moving, because it has been lifted.
- The same cell can often be named in more than one way, and any correct name is accepted.

```
  . s q      ← y = 1
 Q S .       ← y = 0
S . .        ← y = -1
```

**Check 9:** Write the move that sends the black queen to the empty cell just **right of S2** (`(1, 0)`).

---
---


✅ Correct. `q1 s1\` would also work, since the same cell is south-east of s1. Both names point to `(1, 0)`.

## Part 5: Turns and the end of the game

- White (you) moves first, then Black (the computer), taking turns.
- A side with **no legal move** must **pass**. You can type `PASS`, but the program only accepts it if White really has no legal move. Otherwise it prints *"You cannot pass."*
- Typing `QUIT` instead of a move asks for a file name, saves the board to that file, and ends the program.
- After **every** move, the program checks whether the game is over:

| Situation | Result |
|---|---|
| Only the Black queen is surrounded (all 6 neighbours occupied, by either side's pieces) | White wins |
| Only the White queen is surrounded | Black wins |
| Both queens are surrounded | Draw |
| Neither side can move | Draw |

**Check 10:** White types `PASS` because it really has no move. Then Black has no legal move either. What happens?

---
---
