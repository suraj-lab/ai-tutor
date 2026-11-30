---
topic: "Contingency tables and trees: lesson worksheet"
lecture: "lectures/BUCI091H7/Sec 2_3_default.txt"
---
# Worksheet: MBA contingency table

> [!question] The problem
> 360 MBA graduates, by program and engagement level (slide 39). Check the totals, then read off marginal, joint and conditional probabilities. Then build the tree for the 44 funds (slide 44).

| MBA program | Low $(E_1)$ | Medium $(E_2)$ | High $(E_3)$ | Row total |
|---|---|---|---|---|
| Full time $(M_1)$ | 210 | 20 | 5 | ? |
| Part time $(M_2)$ | 64 | 17 | 7 | ? |
| Executive $(M_3)$ | 6 | 16 | 15 | ? |
| **Column total** | ? | ? | ? | ? |

Revision: [[25 Contingency tables and tree diagrams]].

## Part 1 — Totals (00:01:46–00:03:38)

Fill in the totals above. Check: the row totals add up to ? and the column totals add up to ?

## Part 2 — Out of whom? (00:03:38–00:06:26)

| Question in words | Out of whom? (denominator) | Fraction | Decimal | Marginal, joint or conditional? |
|---|---|---|---|---|
| A graduate has low engagement | ? | ? | ? | ? |
| A graduate is part time **and** medium engagement | ? | ? | ? | ? |
| **Of the executives**, the share highly engaged | ? | ? | ? | ? |
| **Of the low-engagement graduates**, the share part time | ? | ? | ? | ? |
| **Of the part-time graduates**, the share with low engagement | ? | ? | ? | ? |

Are engagement and program independent? Compare $P(E_3)$ with $P(E_3 \mid M_3)$: ?

## Part 3 — The fund tree (00:07:23–00:11:20)

| Expense ratio | Bond $(B)$ | Stock $(S)$ | Row total |
|---|---|---|---|
| Low $(L)$ | 11 | 3 | 14 |
| Medium $(M)$ | 7 | 9 | 16 |
| High $(H)$ | 3 | 11 | 14 |
| **Column total** | 21 | 23 | 44 |

| Branch | Fraction | Decimal |
|---|---|---|
| $P(B)$ | ? | ? |
| $P(S)$ | ? | ? |
| $P(L \mid B)$ | ? | ? |
| $P(M \mid B)$ | ? | ? |
| $P(H \mid B)$ | ? | ? |
| $P(L \mid S)$ | ? | ? |
| $P(M \mid S)$ | ? | ? |
| $P(H \mid S)$ | ? | ? |

| Leaf (multiply along the path) | Value | Check: cell ÷ 44 |
|---|---|---|
| $B$ and $L$ | ? | ? |
| $B$ and $M$ | ? | ? |
| $B$ and $H$ | ? | ? |
| $S$ and $L$ | ? | ? |
| $S$ and $M$ | ? | ? |
| $S$ and $H$ | ? | ? |
| **Sum of the leaves** | ? | |

## Next

Bayes: [[Worksheet Bayes pregnancy test]].
