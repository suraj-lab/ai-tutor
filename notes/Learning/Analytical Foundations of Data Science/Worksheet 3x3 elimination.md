---
topic: Analytical Foundations of Data Science (BUCI091H7), Linear algebra 2.1, elimination worksheet
lecture: "~/ai-tutor/lectures/BUCI091H7/21-SLEs_default.txt"
---
# Worksheet: 3×3 elimination

Keep this note open beside the chat. Fill in the `?` cells yourself, then send your edits with `/sd`. Method: [[04 Systems of linear equations]].

## The system (stays here, no scrolling)

| Name | $x_1$ | $x_2$ | $x_3$ | $=$ |
|---|---|---|---|---|
| E1 | 3 | 1 | 2 | 3 |
| E2 | 6 | −1 | 1 | 3 |
| E3 | 2 | 3 | 1 | 7 |

Each number in the table is **the number in front of** that letter. "$-x_2$" means the number is $-1$.

## The move, in plain words
1. Pick two equations.
2. Multiply them so the **$x_1$ numbers are the same**. Ask "3 times what gives 6?" rather than a formula.
3. Subtract one from the other, **one column at a time**. The $x_1$ column becomes 0.

> [!note] Not from the lecture
> To avoid fractions, you can multiply **both** equations. The lecture allows it: multiplying an equation by a non-zero number doesn't change the solutions (00:25:14).

## Step 1: remove $x_1$ from E2 (done in session 5)
3 times **2** gives 6, so subtract 2 × E1 from E2.

| | $x_1$ | $x_2$ | $x_3$ | $=$ |
|---|---|---|---|---|
| E2 | 6 | −1 | 1 | 3 |
| 2 × E1 | 6 | 2 | 4 | 6 |
| **E2 − 2×E1** (call it **R2**) | 0 | −3 | −3 | −3 |

## Step 2: remove $x_1$ from E3, whole numbers only
E1 has 3, E3 has 2. Both become 6: multiply E3 by 3 and E1 by 2.

| | $x_1$ | $x_2$ | $x_3$ | $=$ |
|---|---|---|---|---|
| 3 × E3 | ? | ? | ? | ? |
| 2 × E1 | ? | ? | ? | ? |
| **3×E3 − 2×E1** (call it **R3**) | 0 | ? | ? | ? |

## Step 3: two equations, two unknowns
Copy R2 and R3 here, then remove $x_2$ or $x_3$ using the same move.

| | $x_2$ | $x_3$ | $=$ |
|---|---|---|---|
| R2 | −3 | −3 | −3 |
| R3 | ? | ? | ? |
| ? | | | |

## Step 4: back-substitute, answer with labels
$x_3 = ?$, $x_2 = ?$, $x_1 = ?$

## Step 5: check in all three equations
| Equation | Left side with your numbers | Should equal |
|---|---|---|
| E1 | ? | 3 |
| E2 | ? | 3 |
| E3 | ? | 7 |

> [!success]- Answer (open only after Step 5)
> $x_1 = 1$, $x_2 = 2$, $x_3 = -1$. R3 is $7x_2 - x_3 = 15$. R2 divided by $-3$ is $x_2 + x_3 = 1$. Adding them gives $8x_2 = 16$.


The worksheet is linked. In Obsidian, open **Learning → Analytical Foundations of Data Science → Worksheet 3x3 elimination**. My replies will appear there too.

Here's the system again:

| | $x_1$ | $x_2$ | $x_3$ | $=$ |
|---|---|---|---|---|
| E1 | 3 | 1 | 2 | 3 |
| E3 | 2 | 3 | 1 | 7 |

We're removing $x_1$ from E3, and we'll stay with whole numbers. The $x_1$ numbers are 3 and 2, and both can become 6. E3 becomes 6 if you multiply it by 3, and E1 becomes 6 if you multiply it by 2.

**First piece:** multiply every number in E3 by 3. What do you get for $x_1$, $x_2$, $x_3$ and $=$?

You can fill in the "3 × E3" row in the worksheet and send it with `/sd`, or just type the four numbers here.

---
---
