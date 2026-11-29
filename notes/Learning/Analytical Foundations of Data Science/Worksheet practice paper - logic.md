---
topic: Practice paper — logic (truth tables and DNF)
lecture: "4.1 Logic, 4.2 Boolean algebra"
---
# Worksheet practice paper — logic

## Question 4

We are given four boolean expressions

$$\alpha = a \lor c \lor (a \rightarrow \lnot d)$$
$$\beta = c \lor \lnot b \lor (\lnot b \oplus \lnot d)$$
$$\gamma = (\lnot b \rightarrow \lnot a) \lor \lnot(c \lor d)$$
$$\delta = \alpha \land \beta \land \gamma$$

**(a)** Create a truth-table with one column for each expression $\alpha$, $\beta$, $\gamma$, $\delta$. You can add additional columns to aid the construction. (10 marks)

**(b)** Express the proposition $\delta$ in DNF. (5 marks)

## Method and provenance

| Step | What | Lecture (timestamp) |
|---|---|---|
| Truth table layout | One column per variable, then all combinations. Rightmost variable alternates 0, 1; each variable to its left doubles the block. | 4.1, 00:22:33–00:23:15 |
| Helper columns | Add negated variables, then sub-propositions, then the expressions. | 4.1, 00:23:15–00:23:33 |
| Order of working | Fill one column at a time. Each new column uses only columns already filled in. | 4.1, 00:23:31–00:24:14 |
| Negation | Flip the values of the variable. | 4.1, 00:23:33–00:23:37 |
| OR | Put 1 if either column has a 1. | 4.1, 00:23:58–00:24:14 |
| Implication $X \rightarrow Y$ | Same as $\lnot X \lor Y$. False only when $X$ is 1 and $Y$ is 0. | 4.1, 00:21:47 and 00:24:26–00:24:45 |
| XOR $X \oplus Y$ | 1 when the two values are different. | 4.1, 00:25:24–00:26:16 |
| Number of rows | 2 to the power of the number of variables, here $2^4 = 16$. | 4.2, 00:33:54 |
| DNF, part (b) | Replace implication and XOR, push negations in with De Morgan, remove double negation, distribute AND over OR, until only OR of ANDs remains. | 4.2, 00:32:12–00:33:35 and 00:34:28–00:36:18 |

> [!note] Not from the lecture
> The order of the helper columns is ours. The lecture does not show this exact paper layout.

## Warm-up: two variables (work by hand first)

Same method as the paper, on $X \rightarrow Y$ (4.1, 00:23:21–00:24:17). Fill the X and Y columns first (rightmost variable alternates).

```text
row  X  Y | ¬X | ¬X∨Y | X→Y
  1  0 0 |  1 |   1   |  1
  2  0 1 |  1 |   1   |  1
  3  1 0 |  0 |   0   |  0
  4  1 1 |  0 |   1   |  1
```

## Truth table (work by hand)

```text
row  a b c d | ¬a ¬b ¬d | a→¬d ¬b→¬a ¬b⊕¬d | c∨d ¬(c∨d) | α β γ δ
-----------------------------------------------------------------
  1  0 0 0 0 | 1  1  1  |  1     1     0   |  0    1    | 1 1 1 1
  2  0 0 0 1 | 1  1  0  |  1     1     1   |  1    0    | 1 1 1 1
  3  0 0 1 0 | 1  1  1  |  1     1     0   |  1    0    | 1 1 1 1
  4  0 0 1 1 | 1  1  0  |  1     1     1   |  1    0    | 1 1 1 1
  5  0 1 0 0 | 1  0  1  |  1     1     1   |  0    1    | 1 1 1 1
  6  0 1 0 1 | 1  0  0  |  1     1     0   |  1    0    | 1 0 1 0
  7  0 1 1 0 | 1  0  1  |  1     1     1   |  1    0    | 1 1 1 1
  8  0 1 1 1 | 1  0  0  |  1     1     0   |  1    0    | 1 1 1 1
  9  1 0 0 0 | 0  1  1  |  1     0     0   |  0    1    | 1 1 1 1
 10  1 0 0 1 | 0  1  0  |  0     0     1   |  1    0    | 1 1 0 0
 11  1 0 1 0 | 0  1  1  |  1     0     0   |  1    0    | 1 1 0 0
 12  1 0 1 1 | 0  1  0  |  0     0     1   |  1    0    | 1 1 0 0
 13  1 1 0 0 | 0  0  1  |  1     1     1   |  0    1    | 1 1 1 1
 14  1 1 0 1 | 0  0  0  |  0     1     0   |  1    0    | 1 0 1 0
 15  1 1 1 0 | 0  0  1  |  1     1     1   |  1    0    | 1 1 1 1
 16  1 1 1 1 | 0  0  0  |  0     1     0   |  1    0    | 1 1 1 1
```

## Part (b) — DNF of δ (replacement rules)

Method: 4.2, 00:32:12–00:33:35 and 00:34:28. Replace anything that is not ∧, ∨ or ¬ first. Then push negations in (De Morgan, double negation) and distribute ∧ over ∨, until the formula is an ∨ of ∧-clauses.

Replacements we need first:
- $X \rightarrow Y \equiv \lnot X \lor Y$ (4.1, 00:21:47)
- $X \oplus Y \equiv (X \land \lnot Y) \lor (\lnot X \land Y)$ (4.1, 00:26:49–00:27:03)

Start: $\delta = \alpha \land \beta \land \gamma$, with $\alpha = a \lor c \lor (a \rightarrow \lnot d)$, $\beta = c \lor \lnot b \lor (\lnot b \oplus \lnot d)$, $\gamma = (\lnot b \rightarrow \lnot a) \lor \lnot(c \lor d)$.

Replacement 1 (4.1, 00:21:47): $a \rightarrow \lnot d \equiv \lnot a \lor \lnot d$. So $\alpha = a \lor c \lor (\lnot a \lor \lnot d)$.

Replacement 2 (4.2, 00:32:12, double negation): $\lnot b \rightarrow \lnot a \equiv \lnot\lnot b \lor \lnot a \equiv b \lor \lnot a$.

Replacement 3 (4.2, 00:32:12, De Morgan): $\lnot(c \lor d) \equiv \lnot c \land \lnot d$. So $\gamma = (b \lor \lnot a) \lor (\lnot c \land \lnot d)$.

Replacement 4 (4.1, 00:26:49–00:27:03): $\lnot b \oplus \lnot d \equiv (\lnot b \land d) \lor (b \land \lnot d)$. So $\beta = c \lor \lnot b \lor ((\lnot b \land d) \lor (b \land \lnot d))$.

Route chosen by the learner: read the DNF off the truth table (4.2, 00:31:07–00:32:03). One clause per row where $\delta = 1$. A variable that is 1 appears as it is, a variable that is 0 appears negated.

| row | a b c d | clause |
|---|---|---|
| 1 | 0 0 0 0 | $\lnot a \land \lnot b \land \lnot c \land \lnot d$ |
| 2 | 0 0 0 1 | $\lnot a \land \lnot b \land \lnot c \land d$ |
| 3 | 0 0 1 0 | $\lnot a \land \lnot b \land c \land \lnot d$ |
| 4 | 0 0 1 1 | $\lnot a \land \lnot b \land c \land d$ |
| 5 | 0 1 0 0 | $\lnot a \land b \land \lnot c \land \lnot d$ |
| 7 | 0 1 1 0 | $\lnot a \land b \land c \land \lnot d$ |
| 8 | 0 1 1 1 | $\lnot a \land b \land c \land d$ |
| 9 | 1 0 0 0 | $a \land \lnot b \land \lnot c \land \lnot d$ |
| 13 | 1 1 0 0 | $a \land b \land \lnot c \land \lnot d$ |
| 15 | 1 1 1 0 | $a \land b \land c \land \lnot d$ |
| 16 | 1 1 1 1 | $a \land b \land c \land d$ |

**Answer (b):** $\delta$ is the OR of the 11 clauses above, in row order. Checked against $\delta$ on all 16 rows (no mismatches).

Not simplified. The lecture's DNF rules do not include the complement or annulment laws (4.2, 00:03:03 and 00:06:36).

## Next

Part (a) complete: full truth table filled in, rows 1 to 16.

Part (b) complete: DNF read off the truth table (see above). Not simplified.

Open for the learner: none in this paper section.
