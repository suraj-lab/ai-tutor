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

## The picture: where the column numbers come from

The numbers in Step 5 come from $A$ and $\mathbf{x}$, not from $A\mathbf{x}$. $\mathbf{x}$ says how much of each column to take.

```
   x                 A's columns
┌─────┐
│  4  │ ───────────▶  column 1 = (2, 0, 1)
│  2  │ ───────────▶  column 2 = (1, 3, −1)
└─────┘
```

Scale each column, then add the results across each row:

```
   4 ×  ( 2 )   +   2 ×  ( 1 )   =   (10)
        ( 0 )            ( 3 )       ( 6)
        ( 1 )            (−1 )       ( 2)
```

Top row: $8 + 2 = 10$. Middle: $0 + 6 = 6$. Bottom: $4 + (-2) = 2$.

## Step 5: check by columns (same numbers, grouped differently)
This is a check, not new arithmetic. If the column way and the row way disagree, there's a slip somewhere.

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


Matrix times vector is done. $A\mathbf{x} = (10, 6, 2)$, and both methods agree.

- **Row view:** each entry is a dot product of one row of $A$ with $\mathbf{x}$.
- **Column view:** $4 \times \text{column 1} + 2 \times \text{column 2}$ gives the same vector.

Your slips today were $2 \times 4$ written as 6 (it's 8) and the sign of $(-1) \times 2$, which you got right. The worksheet is saved and the notes are committed and pushed (`78cfe38`).

Next session is 03 Matrices, session 2: addition and scaling, the shape rule, the identity matrix and transformations. The first item in the "Next session" list in `00 Progress.md` says this.

---
---


Yes. Both ways use the same six products. They're just grouped differently.

**The row way** takes each row of $A$ and dots it with $\mathbf{x}$. Row 1 is $2 \cdot 4 + 1 \cdot 2 = 8 + 2$.

**The column way** asks a different question. $x_1$ multiplies the first column, and $x_2$ multiplies the second. So $A\mathbf{x}$ is a recipe: take $x_1$ copies of column 1, $x_2$ copies of column 2, and add them up.

Here is the same calculation grouped by column:

| | row 1 | row 2 | row 3 |
|---|---|---|---|
| $x_1$ × column 1 $= 4 \times (2, 0, 1)$ | $4 \times 2 = 8$ | $4 \times 0 = 0$ | $4 \times 1 = 4$ |
| $x_2$ × column 2 $= 2 \times (1, 3, -1)$ | $2 \times 1 = 2$ | $2 \times 3 = 6$ | $2 \times (-1) = -2$ |
| Add | $8 + 2 = 10$ | $0 + 6 = 6$ | $4 + (-2) = 2$ |

The 8 in row 1 is the $2 \times 4$ from the row way, so nothing new is being calculated.

**Why it matters:** a system like $A\mathbf{x} = \mathbf{b}$ asks which mix of the columns of $A$ gives $\mathbf{b}$. That's the question Gauss-Jordan answers.

Check it yourself: if $\mathbf{x} = (0, 1)$, which column does $A\mathbf{x}$ pick out? Write the vector it gives.

---
---


The numbers don't come from $A\mathbf{x}$. $A\mathbf{x}$ is the answer we're trying to get, not an input. Every number in the table comes from $A$ and $\mathbf{x}$, which were given:

| Number in the table | Where it comes from |
|---|---|
| $4$ | the first entry of $\mathbf{x}$ |
| $(2, 0, 1)$ | column 1 of $A$, read top to bottom |
| $2$ | the second entry of $\mathbf{x}$ |
| $(1, 3, -1)$ | column 2 of $A$, read top to bottom |

The products, such as $4 \times 2 = 8$, are multiplications of those inputs. The last row, $(10, 6, 2)$, is the sum of the two products in each column. So the column way is one way to compute $A\mathbf{x}$, and you can check it against the row way you already did.

Where does the 2 in $2 \times (1, 3, -1)$ come from?

---
---


Here's the picture. The 2 is the second entry of $\mathbf{x}$, and it scales column 2.

**Step 1: $\mathbf{x}$ says how much of each column to take**

```
   x                 A's columns
┌─────┐
│  4  │ ───────────▶  column 1 = (2, 0, 1)
│  2  │ ───────────▶  column 2 = (1, 3, −1)
└─────┘
```

**Step 2: scale each column, then add the results**

```
   4 ×  ( 2 )   +   2 ×  ( 1 )   =   (10)
        ( 0 )            ( 3 )       ( 6)
        ( 1 )            (−1 )       ( 2)
```

Each entry of the answer is in one row across the two scaled columns, and adding them gives the entry. The top row is $8 + 2 = 10$, the middle is $0 + 6 = 6$, and the bottom is $4 + (-2) = 2$.

Using the first diagram, which column does the 4 scale?

---
---


I've added the two diagrams to **Worksheet matrix times vector**, in a section called "The picture: where the column numbers come from", just above Step 5. It's committed and pushed as `1389b36`.

The question from the diagram is still open: which column does the 4 scale? You can answer it in chat, or in the worksheet with `/sd`.

---
---


Yes, it's the same arithmetic, just grouped by column. Step 5 is a check, not new work. The row way and the column way must give the same vector, so if they don't, you've made a slip somewhere. It's also the first time you've built $A\mathbf{x}$ as a mix of columns, which is the view Gauss-Jordan uses later.

I can rename Step 5 to "Check by columns" and add a line saying it's the same numbers, grouped differently. Should I?

---
---


Done. Step 5 in **Worksheet matrix times vector** is now "check by columns (same numbers, grouped differently)", with a line saying it's a check and what it's for. Committed as `c19bcc6`.

I also added two rules to `config/learning-philosophy.md`, so future sessions follow them:
- When a step only repeats earlier arithmetic in a different order, say so in one line and say what it's for.
- Diagrams go in the Obsidian notes and worksheets too, not just in chat.

Your open question is still there: which column does the 4 scale?

---
---


Yes. The 4 scales column 1, $(2, 0, 1)$, and the 2 scales column 2.

We've finished matrix times vector. The next part of 03 Matrices is addition, scaling and the shape rule. Do you want to start that now, or stop here? Progress is saved either way.

---
---


Pushed. `ai-tutor` is clean and in sync with `origin/main` at `17975f8`.

The last commit added the chat replies that the link tool appends to the worksheet. The worksheet's contents are otherwise unchanged.

Whenever you're ready, we can start the addition and scaling part of 03 Matrices.

---
---
