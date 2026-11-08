---
topic: Analytical Foundations of Data Science (BUCI091H7), Linear algebra 1.3, matrix addition and scaling worksheet
lecture: "~/ai-tutor/lectures/BUCI091H7/13-matrices_default.txt"
---
# Worksheet: matrix addition and scaling

Keep this note open beside the chat. Fill in the `?` cells yourself. Method: [[03 Matrices]], Part 3.

## The problem (stays here, no scrolling)

$$
A = \begin{pmatrix} 3 & -1 \\ 0 & 2 \end{pmatrix},
\qquad
B = \begin{pmatrix} 1 & 4 \\ -2 & 5 \end{pmatrix}
$$

Find $2A - B$.

## The rule, in plain words
- **Scaling** $cA$: multiply every entry of $A$ by $c$. The shape stays the same.
- **Adding or subtracting**: match entries by position. Top-left with top-left, and so on. Both matrices must have the same shape.

## Step 1: scale $A$ by 2
|       | column 1         | column 2             |
| ----- | ---------------- | -------------------- |
| row 1 | $2 \times 3 = 6$ | $2 \times (-1) = -2$ |
| row 2 | $2 \times 0 = 0$ | $2 \times 2 = 4$     |

So $2A = \begin{pmatrix} 6 & -2 \\ 0 & 4 \end{pmatrix}$.

## Step 2: subtract $B$ position by position
| Position     | $2A$ entry | $B$ entry | $2A - B$ entry |
| ------------ | ---------- | --------- | -------------- |
| top-left     | 6          | 1         | 5              |
| top-right    | -2         | 4         | -6             |
| bottom-left  | 0          | $-2$      | 2              |
| bottom-right | 4          | 5         | -1             |

## Step 3: the shape rule
Can you compute $A + C$ when $C$ is $3 \times 2$? Say why or why not, in one sentence.

Rows are across, columns are down. Size is always rows × columns.

```
A: 2 rows × 2 columns         C: 3 rows × 2 columns
┌───────┐                    ┌───────┐
│ a   b │  row 1             │ c   d │  row 1
│ e   f │  row 2             │ g   h │  row 2
└───────┘                    │ i   j │  row 3  ← no partner in A
                                 └───────┘
```

Look at both pictures. Which entries of $C$ have no partner in $A$?

> Learner's answer (session 6, 08/11): they are different shapes, so it won't work. Confirmed. Both must match in rows and columns, not just columns.

> [!success]- Answer (open only after Step 3)
> $2A - B = \begin{pmatrix} 5 & -6 \\ 2 & -1 \end{pmatrix}$. You can't add $A$ ($2 \times 2$) and $C$ ($3 \times 2$), because the entries don't line up by position. Only matrices of the same shape can be added.


I've made and linked a new worksheet, **Worksheet matrix addition and scaling**. Open it in Obsidian under the same Analytical Foundations folder.

Here is the problem:

$$
A = \begin{pmatrix} 3 & -1 \\ 0 & 2 \end{pmatrix},
\qquad
B = \begin{pmatrix} 1 & 4 \\ -2 & 5 \end{pmatrix}
$$

Find $2A - B$. Scaling comes first: multiply every entry of $A$ by 2. Start with the top-left entry: what is $2 \times 3$?

---
---


Yes, 6. Next entry: row 1, column 2 is $2 \times (-1)$. What is it?

---
---


Yes, −2. Row 2 now: what is $2 \times 0$?

---
---


Yes, 0. Last entry of $2A$: what is $2 \times 2$?

---
---


Yes, 4, so $2A = \begin{pmatrix} 6 & -2 \\ 0 & 4 \end{pmatrix}$.

Step 2 subtracts $B$ position by position. Top-left: $6 - 1$. What is it?

---
---


Your table already has the top-left row filled in. Top-left is 5, which is right.

Next, top-right: $-2 - 4$. What is it?

---
---


Yes, −6. Bottom-left: the $2A$ entry is 0 and $B$ has $-2$, so what is $0 - (-2)$?

---
---


Yes, 2. Bottom-right is the last one: $4 - 5$. What is it?

---
---


All four entries are right, so $2A - B = \begin{pmatrix} 5 & -6 \\ 2 & -1 \end{pmatrix}$.

Step 3 is the shape rule. Can you add $A$ (2 × 2) and $C$ (3 × 2)? Say why or why not in one sentence.

---
---


Yes, rows go across and columns go down. $A$ has 2 rows and 2 columns, and $C$ has 3 rows and 2 columns. I've added the diagram under Step 3 in the worksheet.

Look at the two pictures. Which entries of $C$ have no partner in $A$?

---
---


Addition and scaling are done, and the shape rule is clear now. Your answer is in the worksheet, and the progress note is updated.

- **Shape rule:** matrices can be added or subtracted only when they have the same number of rows and the same number of columns.
- **Repo:** pushed to `origin/main` at `179ce4a`, and the working tree is clean.

Next is the identity matrix and transformations (03 Matrices, Parts 6–7). Do you want to start now, or stop here?

---
---


Stopping here is fine. Your progress is in `00 Progress.md`, and everything is pushed to `origin/main` at `179ce4a`.

Next time, the "Next session" list starts with the identity matrix and transformations (03 Matrices, Parts 6–7). Charge up, and enjoy the rest of your evening.

---
---
