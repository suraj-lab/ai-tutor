---
topic: Exam pack card — Q1 logic and binary (print, 1 side)
lecture: "4.1 Logic, 4.2 Boolean algebra, Lecture 5 Parts 1-3, Revision Session EVENING"
---
# Q1 — Logic and binary

## DNF: is it, and how to write it

**DNF = an OR of clauses; each clause is an AND of literals** (a variable, or $\neg$variable). Write this line first (Rev 00:07:26).

| Not DNF if… | Example |
|---|---|
| it uses $\oplus$ or $\to$ | $(A\oplus B)\vee\dots$ |
| $\neg$ sits on a bracket | $\neg(A\wedge B)\vee\dots$ |
| there is $\vee$ inside a clause, or nesting | $A\wedge(B\vee C)$ |

**Still DNF:** $A\wedge B\wedge C$ (one clause), $A\vee B\vee C$ (three one-letter clauses). Rev 00:09:12–00:10:26.

**DNF from a truth table** (4.2, 00:31:08): write one clause per row where the formula is 1. Use $x$ if $x=1$ and $\neg x$ if $x=0$, then OR the clauses. E.g. rows 110 and 111 give $(X\wedge Y\wedge\neg Z)\vee(X\wedge Y\wedge Z)$.

**Rewrites** (4.1, 00:20:48, 00:26:26; 4.2, 00:14:29, 00:32:05)

| Rule | |
|---|---|
| Implication | $X\to Y\equiv\neg X\vee Y$ |
| XOR | $X\oplus Y\equiv(X\wedge\neg Y)\vee(\neg X\wedge Y)$ |
| De Morgan (push $\neg$ inwards, flip the operator) | $\neg(A\wedge B)\equiv\neg A\vee\neg B$; $\neg(A\vee B)\equiv\neg A\wedge\neg B$ |
| Double negation | $\neg\neg A\equiv A$ |
| Distribute $\wedge$ over $\vee$ | $A\wedge(B\vee C)\equiv(A\wedge B)\vee(A\wedge C)$ |

## Truth table

| $X$ | $Y$ | $\wedge$ | $\vee$ | $\oplus$ (differ) | $X\to Y$ (0 only for 1→0) |
|---|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 0 | 1 |
| 0 | 1 | 0 | 1 | 1 | 1 |
| 1 | 0 | 0 | 1 | 1 | **0** |
| 1 | 1 | 1 | 1 | 0 | 1 |

Steps (Rev 00:14:17–00:20:54):
1. Name the formula $\psi$, and name its clauses $\alpha, \beta, \gamma$.
2. One column per variable, one per clause, and a last column for $\psi$.
3. Rows: the rightmost variable alternates 0,1; the next goes 0,0,1,1; the left one 0,0,0,0,1,1,1,1.
4. Fill $\wedge$ by finding its 1s and $\to$ by finding its 0s. 0s go everywhere else, or 1s for $\to$.
5. "The only satisfying assignment is $X=1, Y=1, Z=0$", or list them all.
6. Re-check what you copied from the paper.

## Two's complement → decimal (Lecture 5 Part 2, 00:05:55; Rev 01:28:38)

1. "The most significant bit is 1, therefore the number is negative." If it is 0, convert as normal.
2. Flip the bits, then add 1.
3. Convert to decimal, and put a − in front.

Example: `111…11101` → flip `000…00010` → +1 `000…00011` = 3. Answer **−3**.

The range of $n$ bits is $-2^{n-1}$ to $2^{n-1}-1$. For 8 bits that is −128 to 127.

## Decimal → IEEE 754 single (Lecture 5 Part 3; Rev 01:31:57)

`sign (1) | exponent (8) | fraction (23)`

| Step | 1/7 worked |
|---|---|
| 1. Sign: + → 0, − → 1 | 0 |
| 2. Fraction to binary: ×2 and write down the whole part; keep only the fraction; stop when it repeats | $\frac17\to\frac27$ **0**; $\frac27\to\frac47$ **0**; $\frac47\to\frac87$ **1** (keep $\frac17$, repeats) |
| | $0.001001001\ldots_2$ |
| 3. Normalise to $1.\ldots\times2^e$ | $1.001001\ldots\times2^{-3}$ |
| 4. $E=e+127$ (lecture's bias; David said 128 in Rev, see crib) | $-3+127=124$ |
| 5. $E$ in 8 bits | `01111100` |
| 6. Fraction = 23 bits after the leading 1 (the 1 is not stored) | `00100100100100100100100` + next bits `1001…` |
| 7. Round to nearest: the next bit is 1 with more after it → +1 | `…100100101` |
| 8. Assemble | **`0 | 01111100 | 00100100100100100100101`** |

**Powers of 2:**

```
2^7  2^6  2^5  2^4  2^3  2^2  2^1  2^0      2^-1  2^-2   2^-3   2^-4
128   64   32   16    8    4    2    1      0.5   0.25   0.125  0.0625
```

**Integer → binary:** take away 128, 64, … in turn; write 1 if it fits, 0 if not. $124 = 64+32+16+8+4$, which gives `01111100`.

**Other lecture examples:** $-0.75 = -1.1_2\times2^{-1}$ gives `1 01111110 1000…0`. Decode `1 10000001 0100…`: $E=129$, $e=2$, $-1.25\times2^2=-5$.

**Decode a word:** $(-1)^S\,(1+F)\,2^{E-127}$, where $F$ is the fraction bits read as $0.b_1b_2\ldots$
