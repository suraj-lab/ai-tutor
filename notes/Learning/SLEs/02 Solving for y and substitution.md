---
topic: Systems of Linear Equations — substitution
lecture: "~/Downloads/21-SLEs (session 2.1)"
previous: "[[01 Minus in front of a bracket]]"
---
# Solving for y, then substitution

## Part 0 — What is the question even asking? (start here)

> [!question] It's a number puzzle
> **I'm thinking of two numbers, $x$ and $y$.**
> - They **add up to 7**: $x + y = 7$
> - The **gap** between them is 3: $x - y = 3$
>
> **What are they?**

> [!warning] $x - y = 3$ does NOT mean "$y$ is 3"
> It means $x$ is **3 bigger** than $y$, the gap between them.
> ```
>  0   1   2   3   4   5   6   7
>          y           x
>          2 ◄─ gap 3 ─► 5
> ```

### Solve it by trying pairs (no algebra)
List pairs that **add to 7**, then **work out** the gap for each:

| $y$ | $x$ | $x + y$ | $x - y$ | Both clues? |
|---|---|---|---|---|
| 0 | 7 | 7 ✓ | 7 | ❌ |
| 1 | 6 | 7 ✓ | 5 | ❌ |
| **2** | **5** | **7 ✓** | **3 ✓** | ✅ |
| 3 | 4 | 7 ✓ | 1 | ❌ |

**Answer: $x = 5,\ y = 2$.** Solving a system = finding the pair that passes **both** clues.

### Practice — puzzle way
Make the table on paper. Fill in **both** clue columns for every row.

**P1.** $x + y = 10$, $x - y = 4$
> [!success]- Answer
> (10,0) gap 10 · (9,1) gap 8 · (8,2) gap 6 · **(7,3) gap 4 ✓** → $x = 7,\ y = 3$
> Trap: (6,4) adds to 10 but the gap is $6 - 4 = 2$, not 4.

**P2.** $x + y = 8$, $x - y = 2$
> [!success]- Answer
> (8,0) gap 8 · (7,1) gap 6 · (6,2) gap 4 · **(5,3) gap 2 ✓** → $x = 5,\ y = 3$

### Why bother with substitution then?
Trying pairs is slow, and it fails when the answer isn't a whole number (e.g. $x = 3.6$).
**Substitution is the same search written in algebra**: each step is one column of the table.

| Table | Substitution step |
|---|---|
| "$x$ is whatever makes 7" | ① $x = 7 - y$ |
| Work out the gap using that $x$ | ② $(7 - y) - y$ |
| Gap column goes 7, 5, 3, 1: down 2 each row | ③ $7 - 2y$ |
| Find the row where the gap is 3 | ④ $7 - 2y = 3 \Rightarrow y = 2$ |
| Read off $x$ | ⑤ $x = 7 - 2 = 5$ |

---

## Part 1 — Three rules for solving one equation

> [!tip] Rule 1 — Undo × with ÷
> $3y$ means $3 \times y$. To undo it, **divide** by 3. Never subtract.
> $3y = 6 \;\Rightarrow\; y = 6 \div 3 = 2$ ✅  (not $6 - 3 = 3$ ❌)

> [!tip] Rule 2 — Minus in front of the y? Move it across
> $7 - 2y = 3$ is awkward. **Add $2y$ to both sides** so it becomes positive:
>
> | Step | |
> |---|---|
> | Add $2y$ to both sides | $7 = 3 + 2y$ |
> | Take away 3 | $4 = 2y$ |
> | Divide by 2 | $2 = y$ |

> [!tip] Rule 3 — Always check
> Put your answer back into the **original** equation.
> $7 - 2(2) = 3$ ✓. Five seconds. Catches almost every mistake.

### Practice — one equation
**A1.** $3 + 4y = 19$
> [!success]- Answer
> Take away 3: $4y = 16$. Divide by 4: $y = 4$. Check: $3 + 16 = 19$ ✓

**A2.** $15 - 3y = 6$
> [!success]- Answer
> Add $3y$: $15 = 6 + 3y$. Take away 6: $9 = 3y$. Divide by 3: $y = 3$. Check: $15 - 9 = 6$ ✓

**A3.** $20 - 4y = 8$
> [!success]- Answer
> Add $4y$: $20 = 8 + 4y$. Take away 8: $12 = 4y$. Divide by 4: $y = 3$. Check: $20 - 12 = 8$ ✓

---

## Part 2 — Substitution

**Two equations, two unknowns.** The goal: turn them into **one equation, one unknown** (which Part 1 handles).

![[attachments/04-two-lines-cross.svg]]

### The 6 steps
Copy these onto paper and tick them off each time.

| #   | Step                                    | Example: $x + y = 7$, $x - y = 3$ |
| --- | --------------------------------------- | --------------------------------- |
| ①   | Get $x$ on its own in equation 1        | $x = 7 - y$                       |
| ②   | **Replace** $x$ in equation 2 with that | $(7 - y) - y = 3$                 |
| ③   | Tidy up                                 | $7 - 2y = 3$                      |
| ④   | Solve for $y$ (Part 1)                  | $7 = 3 + 2y \to 4 = 2y \to y = 2$ |
| ⑤   | Put $y$ back into step ①                | $x = 7 - 2 = 5$                   |
| ⑥   | Check **both** equations                | $5 + 2 = 7$ ✓  $5 - 2 = 3$ ✓      |

**Answer:** $(x, y) = (5, 2)$, always written in the order (x, y).

> [!warning] Common slips
> - Step ②: put it into the **other** equation. Putting it back into equation 1 just gives $7 = 7$, which is true but tells you nothing.
> - Step ⑤: don't stop once you have $y$. You need $x$ too.
> - Writing $(2, 5)$ instead of $(5, 2)$: check fails, $2 - 5 \ne 3$.

### Practice — fill in the blanks
**B1.** $x + y = 9$, $x - y = 1$

① $x = 9 - y$  ② $(9 - y) - y = 1$  ③ $9 - 2y = 1$  ④ $y = \;?$  ⑤ $x = \;?$
> [!success]- Answer
> ④ $9 = 1 + 2y \to 8 = 2y \to y = 4$  ⑤ $x = 9 - 4 = 5$  → $(5, 4)$
> ⑥ $5 + 4 = 9$ ✓  $5 - 4 = 1$ ✓

**B2.** $x + y = 12$, $x - y = 2$ *(do all 6 steps)*
> [!success]- Answer
> ① $x = 12 - y$ ② $(12 - y) - y = 2$ ③ $12 - 2y = 2$ ④ $12 = 2 + 2y \to 10 = 2y \to y = 5$ ⑤ $x = 7$
> → $(7, 5)$. ⑥ $7 + 5 = 12$ ✓ $7 - 5 = 2$ ✓

**B3.** $x + y = 10$, $x - y = 4$ *(the one from the end of the session)*
> [!success]- Answer
> ① $x = 10 - y$ ② $(10 - y) - y = 4$ ③ $10 - 2y = 4$ ④ $10 = 4 + 2y \to 6 = 2y \to y = 3$ ⑤ $x = 7$
> → $(7, 3)$. ⑥ $7 + 3 = 10$ ✓ $7 - 3 = 4$ ✓

### Stretch — once B1–B3 feel easy
**C1.** $x + 2y = 8$, $x - y = 2$
> [!success]- Answer
> ① $x = 8 - 2y$ ② $(8 - 2y) - y = 2$ ③ $8 - 3y = 2$ ④ $8 = 2 + 3y \to 6 = 3y \to y = 2$ ⑤ $x = 8 - 4 = 4$
> → $(4, 2)$. ⑥ $4 + 4 = 8$ ✓ $4 - 2 = 2$ ✓

**C2.** $x + y = 6$, $2x - y = 3$ *(uses brackets from [[01 Minus in front of a bracket]])*
> [!success]- Answer
> ① $x = 6 - y$ ② $2(6 - y) - y = 3$ ③ $12 - 2y - y = 3 \to 12 - 3y = 3$ ④ $12 = 3 + 3y \to 9 = 3y \to y = 3$ ⑤ $x = 3$
> → $(3, 3)$. ⑥ $3 + 3 = 6$ ✓ $6 - 3 = 3$ ✓

---

## Next session
1. Warm-up: one of each from A, B, C.
2. **Elimination**: a faster method that adds or subtracts whole equations. This is the method the lecture builds on.
