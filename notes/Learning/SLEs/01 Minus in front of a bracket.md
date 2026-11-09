---
topic: Systems of Linear Equations — foundations
lecture: "~/Downloads/21-SLEs (session 2.1)"
---
# A minus in front of a bracket

**The question:** what is $8 - 3(2 - y)$?
**The answer:** $2 + 3y$. This note explains why the answer has a **plus**.

> [!tip] The one idea
> As **$y$ gets bigger**, the bracket $(2 - y)$ gets **smaller**.
> So you **take away less**, so you have **more left**.
> More left as $y$ grows → the answer has $+3y$, not $-3y$.

---

## 1. Just numbers first

Pick $y = 1$ and do the bracket first:

| Step | Working | Result |
|---|---|---|
| Bracket | $2 - 1$ | $1$ |
| 3 lots of it | $3 \times 1$ | $3$ |
| Take away from 8 | $8 - 3$ | $\mathbf{5}$ |

No algebra. Just arithmetic.

---

## 2. Do it for several values of $y$

| $y$ | Bracket $2 - y$ | $8 - 3 \times \text{bracket}$ | Answer |
|---|---|---|---|
| 0 | 2 | $8 - 6$ | **2** |
| 1 | 1 | $8 - 3$ | **5** |
| 2 | 0 | $8 - 0$ | **8** |

Look at the answers: **2 → 5 → 8**.
- When $y = 0$ the answer is **2**.
- Each time $y$ goes up by 1, the answer goes **up by 3**.

So the answer is "2, plus 3 for every $y$":

$$\boxed{2 + 3y}$$

Check: $y=0 \to 2$ ✓  $y=1 \to 5$ ✓  $y=2 \to 8$ ✓

> [!warning] The wrong answer $2 - 3y$
> $y=1 \to 2 - 3 = -1$ ✗ (should be 5)
> $y=2 \to 2 - 6 = -4$ ✗ (should be 8)
> It goes **down** when it should go **up**.

---

## 3. Picture: what is $3(2 - y)$?

Each "lot" is a bar of length 2 with a piece of size $y$ cut off.

![[attachments/01-three-lots.svg]]

---

## 4. Picture: $8 - 3(2 - y)$

Take away the **whole** bars (6), then **give back** the bits that were cut off ($3y$), because they were never really there.

![[attachments/02-take-away-give-back.svg]]

> [!example] Money version
> You have £8. You buy 3 items at £2 each, but each has a £$y$ discount.
> You hand over £6, then get £$y$ back three times.
> Money left: $8 - 6 + 3y$.

---

## 5. The quick method (once 1–4 make sense)

![[attachments/03-arrows-method.svg]]

1. **Circle the number in front *with* its minus sign:** $(-3)$
2. **Write each term in the bracket with its sign:** $+2$ and $-y$
3. **Multiply the circled number into each one:**
   - $(-3) \times (+2) = -6$ (different signs → minus)
   - $(-3) \times (-y) = +3y$ (same signs → plus)
4. **Tidy up:** $8 - 6 + 3y = 2 + 3y$
5. **Check:** put $y = 1$ into the original and into your answer. They must match.

### Sign rule

| × | **+** | **−** |
|---|---|---|
| **+** | + | − |
| **−** | − | **+** |

**Same signs → plus. Different signs → minus.**

### Why minus × minus = plus

Count down and watch the pattern:

| | Result |
|---|---|
| $(-3) \times 2$ | $-6$ |
| $(-3) \times 1$ | $-3$ |
| $(-3) \times 0$ | $0$ |
| $(-3) \times (-1)$ | $+3$ ← pattern keeps going up by 3 |
| $(-3) \times (-2)$ | $+6$ |

---

## 6. Practice

Do the **numbers-only** version first (pick $y = 1$), then try the quick method, then check they match.

**Q1.** $10 - 2(4 - 1)$  *(numbers only)*
> [!success]- Answer
> Bracket: $4 - 1 = 3$. Times 2: $6$. $10 - 6 = \mathbf{4}$.

**Q2.** $10 - 2(4 - y)$
> [!success]- Answer
> $(-2)(+4) = -8$, $(-2)(-y) = +2y$ → $10 - 8 + 2y = \mathbf{2 + 2y}$
> Check $y=1$: original $10 - 2(3) = 4$; answer $2 + 2 = 4$ ✓

**Q3.** $7 - 3(2 - y)$
> [!success]- Answer
> $(-3)(+2) = -6$, $(-3)(-y) = +3y$ → $7 - 6 + 3y = \mathbf{1 + 3y}$
> Check $y=1$: original $7 - 3(1) = 4$; answer $1 + 3 = 4$ ✓

**Q4.** $12 - 4(3 - y)$
> [!success]- Answer
> $(-4)(+3) = -12$, $(-4)(-y) = +4y$ → $12 - 12 + 4y = \mathbf{4y}$
> Check $y=1$: original $12 - 4(2) = 4$; answer $4(1) = 4$ ✓

**Q5.** $5 - 2(1 + y)$ *(careful: plus inside this time)*
> [!success]- Answer
> $(-2)(+1) = -2$, $(-2)(+y) = -2y$ → $5 - 2 - 2y = \mathbf{3 - 2y}$
> Check $y=1$: original $5 - 2(2) = 1$; answer $3 - 2 = 1$ ✓

---

## Why this matters for the lecture
Solving systems of equations by **substitution** means putting one equation inside another. That produces exactly these bracket-with-a-minus expressions. Once this note makes sense, substitution is the next step.
