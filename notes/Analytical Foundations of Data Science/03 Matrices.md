---
topic: Analytical Foundations of Data Science (BUCI091H7), Linear algebra 1.3, matrices
lecture: "~/Projects/ai-tutor/lectures/BUCI091H7/13-matrices_default.txt"
---
# Matrices

**The question:** what is a matrix, and how does it act on a vector?
**The answer:** a matrix is a **table of numbers**. You can add and scale matrices entry by entry, and you can **multiply a matrix by a vector** to get a new vector. That product is a **transformation** of the vector.

> [!tip] The one idea
> Matrix times vector can be read two ways, and they give the same answer:
> - **Columns:** $A\mathbf{x}$ is the columns of $A$, each scaled by an entry of $\mathbf{x}$, then added.
> - **Rows:** each entry of $A\mathbf{x}$ is a **dot product** of one row of $A$ with $\mathbf{x}$.
>
> And what $A$ does to the standard unit vectors tells you what it does to **everything**.

*Timestamps are `hh:mm:ss`. Builds on [[01 Vectors]] and [[02 Vectors and geometry]]. Examples were checked in Python.*

---

## Part 1 — Why matrices? (00:00:46–00:01:56)

Matrices are "multifunctional" (00:00:46–00:00:59). One use in data science: a data set is often in a raw form, and you want to **transform** it so it's easier to work with or so models pick up its structure. The lecture shows a data set that looks structureless until a simple transformation reveals plenty of structure. "Matrices are one way in which you can perform these types of operations on data sets" (00:01:20–00:01:52).

---

## Part 2 — What a matrix is (00:01:56–00:03:46)

Like a vector, a collection of numbers, but arranged in a **table** instead of a single column.

An **$m \times n$ matrix** $A$ has $m \cdot n$ entries, $m$ **rows** and $n$ **columns**:

$$A = \begin{pmatrix} a_{11} & a_{12} & \cdots & a_{1n} \\ a_{21} & a_{22} & \cdots & a_{2n} \\ \vdots & & & \vdots \\ a_{m1} & a_{m2} & \cdots & a_{mn} \end{pmatrix}$$

- The entry $a_{ij}$ is in **row $i$, column $j$** (00:02:09–00:02:57).
- $a_{11}$ is top left, $a_{1n}$ top right. Going **down**, the first index grows. Going **right**, the second grows.
- $m$ and $n$ are the **dimensions** of the matrix (00:03:03).
- If $m = n$, it's a **square** matrix. Square matrices "have a lot of special properties that non-square matrices don't have" (00:03:03–00:03:15).
- "Real matrix": the entries are real numbers. You could use complex or natural numbers, but this module uses reals (00:03:15–00:03:38).

---

## Part 3 — Addition and scaling (00:03:46–00:10:39)

Exactly like vectors: **entry by entry**.

| Operation | Rule | Condition |
|---|---|---|
| **Addition** $A + B$ | add the entries at the same position | **same dimensions** ("same number of columns and rows", 00:03:58–00:04:11) |
| **Scaling** $c\,A$ | multiply every entry by $c$ | none. The result keeps the dimensions (00:04:54–00:05:47) |

"We usually implicitly assume that whenever we write something like $A + B$ that the dimensions are so that this operation is well defined" (00:06:20–00:06:41).

> [!note] Not from the lecture: a checked example (the lecture's own example was garbled in the transcript)
> $$2\begin{pmatrix}1&0\\-1&3\end{pmatrix} - \begin{pmatrix}0&1\\1&1\end{pmatrix} = \begin{pmatrix}2&0\\-2&6\end{pmatrix} - \begin{pmatrix}0&1\\1&1\end{pmatrix} = \begin{pmatrix}2&-1\\-3&5\end{pmatrix}$$
> The lecturer does the scaling first, then the subtraction (00:08:03–00:08:15). "Use a calculator" for the arithmetic (00:09:10).

### Properties (00:05:47–00:10:39)
All of them hold "because everything, addition and scaling, is defined entry-wise, and so if I look at a single entry this all works out because this works out with regular numbers" (00:06:54–00:07:08).

| Property | Statement |
|---|---|
| additivity in the scalar | $(c + d)\,A = c\,A + d\,A$ |
| additivity in the matrices | $c\,(A + B) = c\,A + c\,B$ |
| zero matrix | $0\,A = O$ (all zeros, same dimensions as $A$) |
| one | $1\,A = A$ |
| commutative | $A + B = B + A$ |
| associative | $(A + B) + C = A + (B + C)$ |
| neutral element | $A + O = A$ |
| inverse operations | $A - A = O$ |

"At this point it's not very clear why we want to do that. And hopefully that will become clearer through the rest of the lectures" (00:10:39–00:10:49).

---

## Part 4 — Column vectors (00:10:49–00:12:18)

Data points are vectors, so matrices can transform data sets (00:10:56–00:11:13). The connection: the **column vectors** of an $m \times n$ matrix are its $n$ columns, each read as an $m$-dimensional vector.

$$\begin{pmatrix} 1 & 2 \\ 3 & 4 \end{pmatrix} \quad\text{has column vectors}\quad \begin{pmatrix}1\\3\end{pmatrix},\ \begin{pmatrix}2\\4\end{pmatrix}$$

(The lecture uses a $3 \times 4$ matrix, so four column vectors in $\mathbb{R}^3$ (00:11:29–00:12:09).)

---

## Part 5 — Matrix times vector (00:12:18–00:18:51)

Multiply an $m \times n$ matrix $A$ by an $n$-dimensional vector $\mathbf{x}$: the matrix is on the **left**, the vector on the **right**.

> [!warning] Two conditions (00:12:58–00:13:26)
> 1. **Order matters.** "This is one of those operations that doesn't commute. So we can't just swap these two things around."
> 2. **The sizes must match:** the number of **columns** of $A$ must equal the **dimension** of $\mathbf{x}$ ("this $n$ and this $n$ has to be the same number").

### View 1: combine the columns (00:13:26–00:14:29)
Take the first entry of $\mathbf{x}$ and scale the first column by it. Second entry, second column. Continue to the last. **Add** everything up:

$$A\mathbf{x} = x_1 \begin{pmatrix}\text{column 1}\end{pmatrix} + x_2 \begin{pmatrix}\text{column 2}\end{pmatrix} + \dots + x_n \begin{pmatrix}\text{column } n\end{pmatrix}$$

"This is just a bunch of scaling vectors and then adding them together."

### View 2: row by row (00:14:29–00:16:33)
"Imagine walking down the vector and walking along the first row of the matrix", multiplying entries and adding. That gives the **first entry** of the result. Then the second row for the second entry, and so on:

$$(A\mathbf{x})_i = a_{i1}x_1 + a_{i2}x_2 + \dots + a_{in}x_n$$

"This is quite similar to a dot product in some sense, but we're walking along rows here" (00:16:24). Each entry is **row $i$ dotted with $\mathbf{x}$**.

### The shape changes (00:16:43–00:17:13)
An $m \times n$ matrix turns an $n$-dimensional vector into an **$m$-dimensional** one. If $m \ne n$ the dimension changes (more or fewer entries).

### Worked example (00:17:07–00:18:51): a $3 \times 2$ matrix times a vector in $\mathbb{R}^2$
$$\begin{pmatrix} 7 & 5 \\ 1 & -2 \\ 0 & 3 \end{pmatrix} \begin{pmatrix} 1 \\ 2 \end{pmatrix} = \begin{pmatrix} 7\cdot1 + 5\cdot2 \\ 1\cdot1 + (-2)\cdot2 \\ 0\cdot1 + 3\cdot2 \end{pmatrix} = \begin{pmatrix} 17 \\ -3 \\ 6 \end{pmatrix}$$

The same answer by columns:
$$1\begin{pmatrix}7\\1\\0\end{pmatrix} + 2\begin{pmatrix}5\\-2\\3\end{pmatrix} = \begin{pmatrix}7\\1\\0\end{pmatrix} + \begin{pmatrix}10\\-4\\6\end{pmatrix} = \begin{pmatrix}17\\-3\\6\end{pmatrix}$$

"We transformed the two-dimensional vector into a three-dimensional vector. So this lives in $\mathbb{R}^3$ now" (00:18:35–00:18:51).

---

## Part 6 — The identity matrix and the product's properties (00:18:51–00:22:31)

**Identity matrix** $I$: always **square**. Ones on the diagonal ($a_{11}, a_{22}, \dots, a_{nn}$), zeros everywhere else (00:18:56–00:19:33):

$$I_3 = \begin{pmatrix}1&0&0\\0&1&0\\0&0&1\end{pmatrix}$$

| Property | Statement | Lecture |
|---|---|---|
| **$I$ is neutral** | $I\mathbf{x} = \mathbf{x}$ | 00:19:33–00:20:21 |
| **commutes with scalars** | $A(c\,\mathbf{x}) = (c\,A)\mathbf{x} = c\,(A\mathbf{x})$ | 00:20:21–00:20:57 |
| **distributes over vector addition** | $A(\mathbf{x} + \mathbf{y}) = A\mathbf{x} + A\mathbf{y}$ | 00:20:57–00:21:23 |
| **distributes over matrix addition** | $(A + B)\mathbf{x} = A\mathbf{x} + B\mathbf{x}$ | 00:21:23–00:21:44 |
| **no commutativity** | $A\mathbf{x} \ne \mathbf{x}A$ (the second often isn't even defined) | 00:21:44–00:22:31 |

- The lecturer's advice: draw a $3 \times 3$ identity matrix, multiply any vector onto it, and "see why exactly you get back the same vector" (00:19:53–00:20:21).
- For scalars: "if you imagine doing this by hand, you probably want to scale the vector or the result, but not the matrix", since the matrix has more entries (00:20:42–00:20:57).
- Why check these: "some of the properties that we're used to, like commutativity with numbers, they don't hold for certain mathematical objects" (00:22:17–00:22:31).

---

## Part 7 — Geometric intuition: transformations (00:22:31–00:30:38)

The lecture takes a grid of points (vectors) and multiplies each by a $2 \times 2$ matrix, so the output is again points in the plane (00:22:42–00:23:12).

### The unit square (00:23:12–00:24:38)
Look at the standard unit vectors $(1, 0)$ and $(0, 1)$. They span the **unit square**, and the matrix sends them onto two new vectors, so the square becomes a **parallelogram**. "That actually gives you a good intuition what's happening ... this is what's happening everywhere in this space."

### The standard unit vectors describe everything (00:24:38–00:27:34)
Split any vector using addition and scaling:

$$\begin{pmatrix}x\\y\end{pmatrix} = x\begin{pmatrix}1\\0\end{pmatrix} + y\begin{pmatrix}0\\1\end{pmatrix} = x\,\mathbf{e}_x + y\,\mathbf{e}_y$$

Then use the product's properties from Part 6 (additivity, scalars commute):

$$A\begin{pmatrix}x\\y\end{pmatrix} = x\,(A\mathbf{e}_x) + y\,(A\mathbf{e}_y)$$

So if you know the two vectors $A\mathbf{e}_x$ and $A\mathbf{e}_y$ (the first and second **columns** of $A$), you know where **every** point goes: "looking at what happens to the standard unit vectors under a matrix operation tells you in some sense exactly what's going on in the whole space" (00:27:18–00:27:34).

> [!note] Not from the lecture: a checked example
> For $D = \begin{pmatrix}2&0\\0&3\end{pmatrix}$: $D\mathbf{e}_x = (2, 0)$ and $D\mathbf{e}_y = (0, 3)$, so $D\begin{pmatrix}1\\1\end{pmatrix} = (2, 3)$.

### Lines stay lines (00:27:34–00:28:33)
The lines drawn between points in the original picture become **lines** in the transformed picture, "not some other kind of curve or some polynomial or a circle". "Lines remain lines under matrix vector multiplication, which is one of the reasons why these transformations are also called **linear transformations**, because they preserve linearity."

### Arrow pictures and the origin (00:28:33–00:30:38)
Drawing a small arrow from each point to where it moves shows the pushing: some rotation, some squeezing (00:28:57–00:29:45). And the zero vector stays put: $A\mathbf{0} = \mathbf{0}$, "no matter what you write here you're just multiplying things with zeros and then adding them up" (00:29:45–00:30:14). If $A$ isn't square, the two zero vectors have different dimensions.

---

> [!warning] Common slips
> - Adding matrices of different dimensions: undefined.
> - Multiplying with the wrong sizes: columns of $A$ must equal the dimension of $\mathbf{x}$.
> - Writing the vector on the left, $\mathbf{x}A$. The matrix goes on the **left**.
> - Getting row and column mixed up in $a_{ij}$: **row first, column second**.
> - Losing a sign in the entry-by-entry arithmetic. The lecturer admits "I often get wrong as well": check with a calculator.
> - Forgetting that the output dimension is the number of **rows** of $A$.

---

## Practice

**1.** A matrix is $3 \times 4$. How many rows, columns and entries does it have? Where is $a_{23}$?
> [!success]- Answer
> 3 rows, 4 columns, $3 \cdot 4 = 12$ entries. $a_{23}$ is in row 2, column 3.

**2.** Can you add a $2 \times 3$ matrix and a $3 \times 2$ matrix?
> [!success]- Answer
> No. Addition needs the **same** dimensions, and $2 \times 3 \ne 3 \times 2$.

**3.** Compute $2\begin{pmatrix}1&0\\-1&3\end{pmatrix} - \begin{pmatrix}0&1\\1&1\end{pmatrix}$.
> [!success]- Answer
> Scale first: $\begin{pmatrix}2&0\\-2&6\end{pmatrix}$. Then subtract: $\begin{pmatrix}2&-1\\-3&5\end{pmatrix}$.

**4.** Compute $\begin{pmatrix}7&5\\1&-2\\0&3\end{pmatrix}\begin{pmatrix}1\\2\end{pmatrix}$. What dimension goes in and what comes out?
> [!success]- Answer
> $\begin{pmatrix}17\\-3\\6\end{pmatrix}$. A vector in $\mathbb{R}^2$ goes in and one in $\mathbb{R}^3$ comes out (the matrix has 3 rows).

**5.** Compute the same product using the **columns** of the matrix.
> [!success]- Answer
> $1\begin{pmatrix}7\\1\\0\end{pmatrix} + 2\begin{pmatrix}5\\-2\\3\end{pmatrix} = \begin{pmatrix}7\\1\\0\end{pmatrix} + \begin{pmatrix}10\\-4\\6\end{pmatrix} = \begin{pmatrix}17\\-3\\6\end{pmatrix}$. Same answer as the row view.

**6.** $A$ is $2 \times 3$. Can you compute $A\mathbf{x}$ for $\mathbf{x} \in \mathbb{R}^2$? For $\mathbf{x} \in \mathbb{R}^3$? What dimension is the result in the second case?
> [!success]- Answer
> Not for $\mathbb{R}^2$: $A$ has 3 columns but $\mathbf{x}$ has 2 entries. For $\mathbb{R}^3$ yes, and the result is in $\mathbb{R}^2$ (the number of rows).

**7.** What is $I_3\begin{pmatrix}4\\-1\\2\end{pmatrix}$?
> [!success]- Answer
> $\begin{pmatrix}4\\-1\\2\end{pmatrix}$. The identity matrix is the neutral element for the matrix-vector product.

**8.** Write down the column vectors of $\begin{pmatrix}1&2\\3&4\end{pmatrix}$.
> [!success]- Answer
> $\begin{pmatrix}1\\3\end{pmatrix}$ and $\begin{pmatrix}2\\4\end{pmatrix}$.

**9.** For $A = \begin{pmatrix}2&0\\0&3\end{pmatrix}$, where do $\mathbf{e}_x$ and $\mathbf{e}_y$ go? Use that to find $A\begin{pmatrix}1\\1\end{pmatrix}$.
> [!success]- Answer
> $A\mathbf{e}_x = (2, 0)$ and $A\mathbf{e}_y = (0, 3)$ (the columns of $A$). Then $A\begin{pmatrix}1\\1\end{pmatrix} = 1\cdot(2,0) + 1\cdot(0,3) = (2, 3)$.

**10.** Is $A\mathbf{x}$ the same as $\mathbf{x}A$?
> [!success]- Answer
> No. The product doesn't commute. For example, with $A$ being $2 \times 2$ and $\mathbf{x}$ a column, $A\mathbf{x}$ is defined but $\mathbf{x}A$ is not, because the sizes don't match.

---

## Next
- [[04 Systems of linear equations]]: using what you now know to solve several equations at once.
