---
topic: Analytical Foundations of Data Science (BUCI091H7), Linear algebra 1.1, vectors
lecture: "~/Projects/ai-tutor/lectures/BUCI091H7/11-vectors_default.txt (slides: 11-vectors.pdf)"
---
# Vectors

**The question:** how do you represent an object in a data set mathematically, and what can you do with it?
**The answer:** as a **vector**: a column of numbers, one per property. You can add and subtract vectors, scale them by a number, and combine two of them with the **dot product**, which gives a single number.

> [!tip] The one idea
> Every operation is **component by component**, the same thing you'd do with plain numbers, applied to every entry.
> - `+`, `−`, scaling: the result is a **vector**.
> - dot product: the result is a **number**. This is the odd one out, and [[02 Vectors and geometry]] shows why it matters.

*Timestamps are `hh:mm:ss`. The slide text loses its minus signs in the PDF, so the transcript is the source. Examples were checked in Python.*

---

## Part 1 — Why vectors? (00:00:43–00:03:27)

Take a data set of dogs. Three things you want to do with any data set:

| Task | In words | Lecture |
|---|---|---|
| **Query** | is there an object with these properties? | 00:01:19–00:01:39 |
| **Compare** | how similar are two objects? A similarity measure. | 00:01:39–00:01:57 |
| **Partition** | group the objects into a finite number of groups | 00:01:57–00:02:15 |

To do any of this you must represent each object as a mathematical thing: "the weapon of choice here are vectors" (00:02:15–00:02:29). A vector is "just a bunch of numbers ... we write it in a column" (00:02:29).

$$\text{dog} = \begin{pmatrix} \text{age} \\ \text{height} \\ \text{number of teeth} \end{pmatrix}$$

Geometrically you can split a data set in two with a line (in higher dimensions a **hyperplane**). This is how support vector machines in machine learning work (00:02:50–00:03:27; the geometry is in [[02 Vectors and geometry]]).

---

## Part 2 — What a vector is (00:03:35–00:05:12)

A **real $d$-dimensional vector** $\mathbf{x}$ is a collection of $d$ real numbers $x_i$, for $i = 1, \dots, d$, arranged in a column:

$$\mathbf{x} = \begin{pmatrix} x_1 \\ x_2 \\ \vdots \\ x_d \end{pmatrix}$$

- The numbers $x_i$ are the **entries** or **coordinates**.
- The **dimension** is the number of entries (00:04:38).
- $\mathbb{R}^d$ is the set of all $d$-dimensional vectors (00:04:51–00:05:12).
- Notation: the lecturer writes vectors in **bold** (blue on the slides). Other books use an arrow, a bar or a dot (00:04:06–00:04:34).
- Entries can be negative (00:08:23).

---

## Part 3 — Standard unit vectors (00:05:12–00:06:38)

The vectors with **a single 1 and zeros elsewhere**. In $\mathbb{R}^d$ there are exactly $d$ of them, because the 1 can go in any of $d$ positions (00:05:19–00:05:37).

$$\mathbf{e}_x = \begin{pmatrix}1\\0\end{pmatrix},\quad \mathbf{e}_y = \begin{pmatrix}0\\1\end{pmatrix} \qquad\text{in } \mathbb{R}^2$$

$$\mathbf{e}_x = \begin{pmatrix}1\\0\\0\end{pmatrix},\quad \mathbf{e}_y = \begin{pmatrix}0\\1\\0\end{pmatrix},\quad \mathbf{e}_z = \begin{pmatrix}0\\0\\1\end{pmatrix} \qquad\text{in } \mathbb{R}^3$$

In higher dimensions the axes aren't given letters: they're $x_1, x_2, \dots, x_d$ (00:06:23). "They'll crop up a lot": [[03 Matrices]] uses them to understand what a matrix does.

---

## Part 4 — Addition and subtraction (00:06:38–00:08:38)

Both vectors must have the **same dimension**, "otherwise this definition doesn't work". Add or subtract **entry by entry**:

$$\mathbf{x} + \mathbf{y} = \begin{pmatrix} x_1 + y_1 \\ \vdots \\ x_d + y_d \end{pmatrix}, \qquad \mathbf{x} - \mathbf{y} = \begin{pmatrix} x_1 - y_1 \\ \vdots \\ x_d - y_d \end{pmatrix}$$

The lecture's example (00:08:08–00:08:23):

$$\begin{pmatrix}7\\-1\\0\\5\end{pmatrix} + \begin{pmatrix}1\\2\\1\\0\end{pmatrix} = \begin{pmatrix}7+1\\-1+2\\0+1\\5+0\end{pmatrix} = \begin{pmatrix}8\\1\\1\\5\end{pmatrix}$$

---

## Part 5 — The inverse vector and the zero vector (00:08:38–00:10:46)

**Inverse:** $-\mathbf{x}$ negates every entry, like $2$ and $-2$ (00:08:38–00:09:16):

$$\mathbf{a} = \begin{pmatrix}0\\-2\\5\\-3\end{pmatrix} \quad\Rightarrow\quad -\mathbf{a} = \begin{pmatrix}0\\2\\-5\\3\end{pmatrix}$$

**Zero vector** $\mathbf{0}$: all $d$ entries are 0 (00:10:24–00:10:46).

"All of these operations so far we simply operate component-wise. We do the same operations we would do with single numbers but now we apply them to all numbers in the vector" (00:09:38–00:09:55).

---

## Part 6 — Properties of addition (00:10:46–00:13:32)

The lecturer checks which laws from ordinary numbers still hold. All follow from the entry-wise definition (00:10:06–00:10:24: "I encourage you to verify them yourself").

| Property | Statement | Why it matters |
|---|---|---|
| **Commutative** | $\mathbf{x} + \mathbf{y} = \mathbf{y} + \mathbf{x}$ | order of two doesn't matter |
| **Associative** | $(\mathbf{x} + \mathbf{y}) + \mathbf{z} = \mathbf{x} + (\mathbf{y} + \mathbf{z})$ | with commutative: **add in any order** |
| **Neutral element** | $\mathbf{x} + \mathbf{0} = \mathbf{x}$ | zero changes nothing |
| **Inverse operations** | $\mathbf{x} - \mathbf{x} = \mathbf{0}$ | adding then subtracting changes nothing |

- "The second property could hold without the commutativity ... but both together mean you can add them in any way you like" (00:11:56–00:12:14).
- Inverse operations in action: $(\mathbf{x} + \mathbf{y}) - \mathbf{x} = \mathbf{y} + (\mathbf{x} - \mathbf{x}) = \mathbf{y} + \mathbf{0} = \mathbf{y}$ (00:12:32–00:13:18).
- Why check at all: "there are mathematical objects where this doesn't hold and we have to get into the habit of checking these things and making them very explicit" (00:13:10–00:13:32).

---

## Part 7 — Scaling (00:13:32–00:17:06)

There are two kinds of multiplication, "both a little bit odd ... where vectors behave quite differently to numbers" (00:13:32–00:13:50).

**Scaling:** a **number** (a **scalar**) times a vector, entry by entry. "We're not multiplying two vectors together" (00:13:50–00:14:22).

$$a\,\mathbf{x} = \begin{pmatrix} a x_1 \\ \vdots \\ a x_d \end{pmatrix}$$

The result is a **vector** (number in, vector in, vector out).

| Property | Statement |
|---|---|
| additivity in the scalar | $(c + d)\,\mathbf{a} = c\,\mathbf{a} + d\,\mathbf{a}$ |
| additivity in the vectors | $c\,(\mathbf{x} + \mathbf{y}) = c\,\mathbf{x} + c\,\mathbf{y}$ |
| zero | $0\,\mathbf{x} = \mathbf{0}$ |
| one | $1\,\mathbf{x} = \mathbf{x}$ |

(00:14:29–00:16:07.) "These properties are useful if you want to simplify certain operations ... sometimes it's more convenient to do it in one way or another" (00:15:33).

**Convention:** write the scalar to the **left** of the vector. Not strictly needed, but "it highlights which of those two elements is the scalar and which is the vector" (00:16:07–00:16:29).

Example (00:16:37–00:16:55):

$$10 \begin{pmatrix}1\\4\\0\\-5\\2\end{pmatrix} = \begin{pmatrix}10\\40\\0\\-50\\20\end{pmatrix}$$

---

## Part 8 — The dot product (00:17:06–00:20:35)

The second product: two vectors **of the same dimension**. Multiply entry by entry, then **sum**:

$$\mathbf{x} \cdot \mathbf{y} = x_1 y_1 + x_2 y_2 + \dots + x_d y_d$$

"I'm multiplying two vectors, but what I'm getting out at the end is not another vector. It is a single number. That's what makes this somewhat odd" (00:17:36–00:17:58).

> [!note] Not from the lecture: a numerical example
> $\begin{pmatrix}1\\2\\3\end{pmatrix} \cdot \begin{pmatrix}4\\5\\6\end{pmatrix} = 1\cdot4 + 2\cdot5 + 3\cdot6 = 32$. And $\begin{pmatrix}2\\-1\end{pmatrix} \cdot \begin{pmatrix}1\\2\end{pmatrix} = 2 - 2 = 0$.

| Property | Statement | Lecture |
|---|---|---|
| **Commutative** | $\mathbf{x} \cdot \mathbf{y} = \mathbf{y} \cdot \mathbf{x}$ | 00:18:05 |
| **Commutes with scalars** | $\mathbf{x} \cdot (c\,\mathbf{y}) = (c\,\mathbf{x}) \cdot \mathbf{y} = c\,(\mathbf{x} \cdot \mathbf{y})$ | 00:18:15–00:19:38 |
| **Distributive** | $\mathbf{x} \cdot (\mathbf{y} + \mathbf{z}) = \mathbf{x} \cdot \mathbf{y} + \mathbf{x} \cdot \mathbf{z}$ | 00:19:38–00:20:16 |

Why scalars commute: scaling is entry-wise, so a factor $c$ appears in every term and can be pulled out of the sum (00:18:41–00:19:28).

**Why do we need it?** "The answer to that I can only give you in the next session, because we'll have to talk about the geometric interpretation" (00:20:16–00:20:35): [[02 Vectors and geometry]].

---

> [!warning] Common slips
> - Adding vectors of **different dimensions**: undefined.
> - Thinking the dot product gives a vector. It gives **one number**.
> - Writing a scalar·vector product as vector·scalar. Legal here, but keep the scalar on the left.
> - Confusing the two "products": scaling (number × vector → vector) and dot product (vector · vector → number).
> - Forgetting that entries can be negative when subtracting.

---

## Practice

**1.** Can you compute $\begin{pmatrix}1\\2\end{pmatrix} + \begin{pmatrix}1\\2\\3\end{pmatrix}$?
> [!success]- Answer
> No. The dimensions differ (2 vs 3). Addition needs both vectors to have the same dimension.

**2.** Compute $\mathbf{x} + \mathbf{y}$ and $\mathbf{x} - \mathbf{y}$ for $\mathbf{x} = (3, -1, 4)$ and $\mathbf{y} = (2, 5, -4)$ (written as rows to save space; they are columns).
> [!success]- Answer
> $\mathbf{x} + \mathbf{y} = (5, 4, 0)$ and $\mathbf{x} - \mathbf{y} = (1, -6, 8)$. Entry by entry: $3 \pm 2$, $-1 \pm 5$, $4 \pm (-4)$.

**3.** What is $-\mathbf{a}$ for $\mathbf{a} = (0, -2, 5, -3)$?
> [!success]- Answer
> $(0, 2, -5, 3)$. The inverse negates every entry (and $-0 = 0$).

**4.** Compute $4\,(2, 0, -3)$ and $2\,(1, 3) + (-1)\,(4, -2)$.
> [!success]- Answer
> $(8, 0, -12)$, and $(2, 6) + (-4, 2) = (-2, 8)$.

**5.** How many standard unit vectors does $\mathbb{R}^5$ have? Write $\mathbf{e}_3$ in $\mathbb{R}^4$.
> [!success]- Answer
> Five (the 1 can go in any of 5 positions). $\mathbf{e}_3$ in $\mathbb{R}^4$ is $(0, 0, 1, 0)$.

**6.** Compute $(1, 2, 3) \cdot (4, 5, 6)$ and $(2, -1) \cdot (1, 2)$. What kind of object is the answer?
> [!success]- Answer
> $32$ and $0$. The answer is a **number**, not a vector.

**7.** Simplify $(\mathbf{x} + \mathbf{y}) - \mathbf{x}$ and say which property you used.
> [!success]- Answer
> $\mathbf{y}$. Rearrange (commutative and associative) to $\mathbf{y} + (\mathbf{x} - \mathbf{x})$, then use $\mathbf{x} - \mathbf{x} = \mathbf{0}$ and $\mathbf{y} + \mathbf{0} = \mathbf{y}$ (neutral element).

**8.** True or false: $(c + d)\,\mathbf{a} = c\,\mathbf{a} + d\,\mathbf{a}$. Check with $c = 2$, $d = 3$, $\mathbf{a} = (1, -1)$.
> [!success]- Answer
> True. Left: $5\,(1, -1) = (5, -5)$. Right: $(2, -2) + (3, -3) = (5, -5)$.

**9.** Name the three tasks you want to do with a data set, and what mathematical object represents each object in it.
> [!success]- Answer
> Query, compare (similarity) and partition (group). Each object is represented as a **vector** whose entries are its properties (for a dog: age, height, number of teeth).

---

## Next
- [[02 Vectors and geometry]]: what these operations look like, and what the dot product means.
