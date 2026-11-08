---
topic: Analytical Foundations of Data Science (BUCI091H7), Linear algebra 1.3, matrix times vector worksheet
lecture: "~/ai-tutor/lectures/BUCI091H7/13-matrices_default.txt"
---
# Worksheet: matrix times vector

Keep this note open beside the chat. Fill in the `?` cells yourself, then send your edits with `/sd`. Method: [[03 Matrices]].

## The problem (stays here, no scrolling)

$$
A = \begin{pmatrix} 2 & 1 \\ 0 & 3 \\ 1 & -1 \end{pmatrix},
\qquad
\mathbf{x} = \begin{pmatrix} 4 \\ 2 \end{pmatrix}
$$

Find $A\mathbf{x}$. Each row of $A$ is one dot product with $\mathbf{x}$, which you already know from [[01 Vectors]].

## Step 1: row 1 (one dot product)
Row 1 of $A$ is $(2, 1)$. Dot it with $\mathbf{x} = (4, 2)$.

| Part                               | Calculation | Value |
| ---------------------------------- | ----------- | ----- |
| $2 \times 4$                       | $4 + 4$     | 8     |
| $1 \times 2$                       | 2           | 2     |
| Sum (first entry of $A\mathbf{x}$) | $8 + 2$     | 10    |

## Step 2: row 2
Row 2 of $A$ is $(0, 3)$. Dot it with $\mathbf{x}$.

| Part               | Calculation | Value |
| ------------------ | ----------- | ----- |
| $0 \times 4$       | 0           | 0     |
| $3 \times 2$       | 6           | 6     |
| Sum (second entry) | $0 + 6$     | 6     |

## Step 3: row 3
Row 3 of $A$ is $(1, -1)$. Dot it with $\mathbf{x}$.

| Part | Calculation | Value |
|---|---|---|
| Products: $1 \times 4$ and $(-1) \times 2$ | $4 + (-2)$ | 2 |

## Step 4: the answer, as a column
$$
A\mathbf{x} = \begin{pmatrix} 10 \\ 6 \\ 2 \end{pmatrix}
$$

## Step 5: check the other way (combine the columns)
$A\mathbf{x} = 4\cdot(\text{column 1}) + 2\cdot(\text{column 2})$, where column 1 is $(2, 0, 1)$ and column 2 is $(1, 3, -1)$. Compute both sides and compare with Step 4.

Result: $4(2,0,1) + 2(1,3,-1) = (10, 6, 2)$, the same as Step 4 ✅.

> [!success]- Answer (open only after Step 5)
> $A\mathbf{x} = (10, 6, 2)$. Column view: $4(2,0,1) + 2(1,3,-1) = (8,0,4) + (2,6,-2) = (10,6,2)$.


I've linked the new worksheet. In Obsidian, open **Learning → Analytical Foundations of Data Science → Worksheet matrix times vector**.

Here's the problem:

$$
A = \begin{pmatrix} 2 & 1 \\ 0 & 3 \\ 1 & -1 \end{pmatrix},
\qquad
\mathbf{x} = \begin{pmatrix} 4 \\ 2 \end{pmatrix}
$$

Each entry of $A\mathbf{x}$ is a dot product of one row of $A$ with $\mathbf{x}$, which you already know. Start with row 1, $(2, 1)$, and $\mathbf{x} = (4, 2)$.

What is $2 \times 4$?

---
---


Not quite. Check it: $2 \times 4$ means two lots of 4. What is 4 + 4?

---
---


Yes, 8. No need to apologise; the number check is there for this.

Next product: $1 \times 2$. What is it?

---
---


Yes, 2. Add the two products: what is 8 + 2?

---
---


Step 1 is recorded: the first entry is 10. The worksheet's $2 \times 4$ cell had your 6 in it, so I replaced it with 8.

Row 2 is $(0, 3)$, so the first product is $0 \times 4$. What is it?

---
---


Yes, 0. Next: $3 \times 2$?

---
---


Yes, 6. Add the two products: what is the second entry of $A\mathbf{x}$?

---
---


The second entry is 6, and the worksheet has it. Step 3 is row 3, $(1, -1)$, dotted with $\mathbf{x} = (4, 2)$. The new part is the negative entry, so start with its product: what is $(-1) \times 2$?

---
---


Yes, −2. Now the third entry: $1 \times 4 + (-2)$. What is it?

---
---


Step 4 is filled in: $A\mathbf{x} = (10, 6, 2)$. Each entry matches the row checks.

Step 5 uses the column view: $A\mathbf{x} = 4(\text{column 1}) + 2(\text{column 2})$, with column 1 $= (2, 0, 1)$ and column 2 $= (1, 3, -1)$. Start with the first entry: what is $4 \times 2 + 2 \times 1$?

---
---


Yes, 10. The second entry: $4 \times 0 + 2 \times 3$?

---
---


Yes, 6. The third entry: $4 \times 1 + 2 \times (-1)$?

---
---
