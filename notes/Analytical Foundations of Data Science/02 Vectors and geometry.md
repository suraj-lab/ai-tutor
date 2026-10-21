---
topic: Analytical Foundations of Data Science (BUCI091H7), Linear algebra 1.2, vectors and geometry
lecture: "~/Projects/ai-tutor/lectures/BUCI091H7/12-geometry_default.txt"
---
# Vectors and geometry

**The question:** what do vector addition, scaling and the dot product look like as pictures, and what does the dot product tell you?
**The answer:** a vector is an **arrow**. Adding arrows is **tip to tail**, scaling stretches or flips them, and the dot product measures how much two arrows **point the same way**: $\mathbf{x}\cdot\mathbf{y} = \lVert\mathbf{x}\rVert\,\lVert\mathbf{y}\rVert\cos\theta$.

> [!tip] The one idea
> The **sign of the dot product** tells you the relative direction of two vectors:
> - **positive** → the angle is below $90^\circ$ (roughly the same direction)
> - **zero** → exactly $90^\circ$ (**orthogonal**)
> - **negative** → above $90^\circ$ (roughly opposite)
>
> So one vector $\mathbf{u}$ splits the whole space into three parts: above, on, and below the hyperplane at right angles to it.

*Timestamps are `hh:mm:ss`. Builds on [[01 Vectors]]. Examples were checked in Python.*

---

## Part 1 — Two ways to see a vector (00:00:36–00:03:44)

For $\mathbf{a} = \begin{pmatrix}4\\6\end{pmatrix}$ in $\mathbb{R}^2$:

| View | Meaning | Lecture |
|---|---|---|
| **Point** | the point with x-coordinate 4 and y-coordinate 6, fixed in space | 00:00:53–00:01:21 |
| **Direction** (arrow) | something you can place anywhere that takes you 4 units along x and 6 along y | 00:01:21–00:02:06 |

"This is the same vector. This is simply a different interpretation" (00:01:48–00:01:54).

**Physics.** Arrow diagrams matter whenever you have **directed quantities**: bodies with a velocity, and forces acting on them. "Forces that point in the same direction can amplify each other and forces that point in opposite direction can cancel each other out" (00:02:13–00:02:47).

**Higher dimensions.** You can draw 2D and 3D, but not 4D and up (and data science mostly lives there). "The intuition that we gain from lower dimensional space is very useful in higher dimensional space as well ... only there you don't have the capacity to visualize them anymore. But the mathematics work the same" (00:03:06–00:03:44).

---

## Part 2 — Addition: tip to tail (00:03:44–00:06:48)

$$\mathbf{a} = \begin{pmatrix}6\\4\end{pmatrix},\quad \mathbf{b} = \begin{pmatrix}4\\-2\end{pmatrix},\quad \mathbf{a} + \mathbf{b} = \begin{pmatrix}10\\2\end{pmatrix}$$

Method (00:04:12–00:04:57):
1. Place $\mathbf{a}$ at the origin. It ends at $(6, 4)$.
2. Place $\mathbf{b}$ starting where $\mathbf{a}$ ended: 4 along x, $-2$ along y.
3. Draw an arrow from the **origin** to the **final point**: that's $\mathbf{a} + \mathbf{b}$.

Follow the path:

| Step | Move | You are at |
|---|---|---|
| start | | $(0, 0)$ |
| after $\mathbf{a}$ | $+(6, 4)$ | $(6, 4)$ |
| after $\mathbf{b}$ | $+(4, -2)$ | $(10, 2)$ |

The single arrow from the origin to $(10, 2)$ is $\mathbf{a} + \mathbf{b}$. Going the other way ($\mathbf{b}$ first: $(0,0) \to (4,-2) \to (10,2)$) arrives at the same point.

- **Commutative = parallelogram.** Start with $\mathbf{b}$ then $\mathbf{a}$ and you "end up at the very same point". The two orders draw a parallelogram (00:04:57–00:05:20).
- **Many vectors:** chain them one after another. For $\mathbf{a}, \mathbf{b}, \mathbf{c}, \mathbf{d}$ with sum $\begin{pmatrix}1\\-2\end{pmatrix}$, any order of the chain ends at the same point (00:05:20–00:06:40). "Maybe a little bit surprising if you look at this arrow interpretation."
- **Physics link:** adding forces is putting their arrows tip to tail.

---

## Part 3 — Subtraction: from $\mathbf{b}$ to $\mathbf{a}$ (00:06:48–00:09:08)

- Only a nice picture for **two** vectors. Rewrite longer ones as addition: $\mathbf{a} - \mathbf{b} - \mathbf{c} = \mathbf{a} + (-\mathbf{b}) + (-\mathbf{c})$ (00:06:48–00:07:22).
- Place $\mathbf{a}$ and $\mathbf{b}$ at the same point. $\mathbf{a} - \mathbf{b}$ is the arrow **from the tip of $\mathbf{b}$ to the tip of $\mathbf{a}$** (00:07:35–00:07:55).
- Use: if two points are given by vectors, $\mathbf{a} - \mathbf{b}$ is the **direction of the line** through them (00:08:02–00:08:17).

> [!tip] How to remember the direction (00:08:22–00:09:03)
> "I often forget in what direction this vector is supposed to point." Write $\mathbf{b} + (\mathbf{a} - \mathbf{b}) = \mathbf{a}$. Going along $\mathbf{b}$ and then along $\mathbf{a} - \mathbf{b}$ lands you at $\mathbf{a}$, so $\mathbf{a} - \mathbf{b}$ points **from $\mathbf{b}$ to $\mathbf{a}$**.

For the example, $\mathbf{a} - \mathbf{b} = (2, 6)$ and $\mathbf{b} - \mathbf{a} = (-2, -6)$. Adding $\mathbf{b}$ to $\mathbf{a} - \mathbf{b}$ gives $\mathbf{a}$ again (I checked).

---

## Part 4 — Scaling: stretch, shrink, flip (00:09:08–00:10:31)

| Scalar | Effect on the arrow |
|---|---|
| $c > 1$ | same direction, **longer** |
| $0 < c < 1$ | same direction, **shorter** |
| $c < 0$ | **direction flips** |
| $c = -1$ | $-\mathbf{a}$: just flip it |

- $1.5\,\begin{pmatrix}2\\3\end{pmatrix} = \begin{pmatrix}3\\4.5\end{pmatrix}$: "extending the vector by 50% of its length" (00:09:18–00:09:36).
- $-\mathbf{a} = (-1)\,\mathbf{a}$ (00:09:50–00:10:03).
- A scalar between $-1$ and $0$, such as $-0.75$, gives a vector that points the opposite way and is 25% shorter (00:10:06–00:10:23).

---

## Part 5 — Length of a vector (00:10:31–00:17:22)

The **length** (Euclidean norm) of $\mathbf{x}$, written $\lVert\mathbf{x}\rVert$, is "a positive number" (00:10:50–00:11:12):

$$\lVert\mathbf{x}\rVert = \sqrt{x_1^2 + x_2^2 + \dots + x_d^2} = \sqrt{\mathbf{x}\cdot\mathbf{x}}$$

(square every entry, add, take the square root). The dot product of a vector with itself "exactly" gives the sum of squares (00:11:28–00:11:45).

**Why squares and a root? Pythagoras** (00:11:59–00:13:15). In 2D the arrow is the hypotenuse of a right triangle with legs $a_1$ and $a_2$:

$$\lVert\mathbf{a}\rVert^2 = a_1^2 + a_2^2$$

"In higher dimensions, you can just believe me, it works exactly the same ... I would take a ruler to it and measure its length."

Example (00:16:51–00:17:19): $\mathbf{x} = (1, -2, 5)$:

$$\lVert\mathbf{x}\rVert = \sqrt{1^2 + (-2)^2 + 5^2} = \sqrt{1 + 4 + 25} = \sqrt{30} \approx 5.48$$

### Special cases (00:13:23–00:14:46)
- **Only the zero vector has length 0.** Every other vector has non-zero length (00:13:28–00:13:41).
- A **unit vector** has length 1. The standard unit vectors qualify: $\sqrt{1^2 + 0^2 + 0^2} = 1$ (00:13:41–00:14:15).
- There are others: $\left(\sqrt{\tfrac12}, \sqrt{\tfrac12}\right)$ has length $\sqrt{\tfrac12 + \tfrac12} = 1$ (00:14:15–00:14:46).

### Making any vector a unit vector (00:14:46–00:16:51)
For a non-zero $\mathbf{x}$, multiply by the reciprocal of its length:

$$\frac{1}{\lVert\mathbf{x}\rVert}\,\mathbf{x} \quad\text{has length } 1 \text{ and points the same way as } \mathbf{x}.$$

Why: the length of $c\,\mathbf{x}$ is $c\,\lVert\mathbf{x}\rVert$ for $c > 0$, and with $c = 1/\lVert\mathbf{x}\rVert$ that is $1$. (The lecturer shows it with the dot-product rules from [[01 Vectors]], pulling the scalar out of the square root.)

Example: $\mathbf{x} = (3, 4)$ has length $5$, so $\tfrac15(3, 4) = (\tfrac35, \tfrac45)$ is a unit vector (I checked; the lecture doesn't use this one).

---

## Part 6 — Angles and the dot product (00:17:23–00:24:27)

The **angle between two vectors**: place both at a point, draw the two lines along their directions, and measure the angle $\theta$ between the lines (00:17:34–00:18:14).

> [!tip] The key formula (00:18:14–00:18:35)
> $$\mathbf{x}\cdot\mathbf{y} = \lVert\mathbf{x}\rVert\,\lVert\mathbf{y}\rVert\cos\theta$$
> Usually you compute the dot product entry by entry (easy). The formula matters for what it **tells you**.

### The cosine, as needed here (00:19:04–00:20:11)
$\cos$ takes an angle and returns a number between $-1$ and $1$:

| Angle | Degrees | Radians | $\cos\theta$ |
|---|---|---|---|
| same direction | 0 | 0 | $1$ |
| right angle | 90 | $\pi/2$ | $0$ |
| opposite | 180 | $\pi$ | $-1$ |
| right angle | 270 | $3\pi/2$ | $0$ |
| full turn | 360 | $2\pi$ | $1$ |

### What the dot product says about direction (00:20:11–00:22:09)
| Situation | $\cos\theta$ | Dot product |
|---|---|---|
| unit vectors, same direction ($\theta = 0^\circ$) | $1$ | $1$ |
| any vectors at $90^\circ$ | $0$ | $0$ |
| unit vectors, opposite directions ($\theta = 180^\circ$) | $-1$ | $-1$ |

- At $90^\circ$ the dot product is $0$ **whatever the lengths**: "as soon as there is a zero in this multiplication, this is going to be zero" (00:21:10–00:21:30).
- "The sign of the dot product tells us something about the relative orientation of the vectors": positive for the same general direction, zero for orthogonal, negative for opposite (00:21:44–00:22:09).

### Computing the angle (00:22:09–00:24:27)
In 2D you could measure it. In high dimensions you can't, so rearrange the formula:

$$\cos\theta = \frac{\mathbf{x}\cdot\mathbf{y}}{\lVert\mathbf{x}\rVert\,\lVert\mathbf{y}\rVert} \qquad\Rightarrow\qquad \theta = \arccos\!\left(\frac{\mathbf{x}\cdot\mathbf{y}}{\lVert\mathbf{x}\rVert\,\lVert\mathbf{y}\rVert}\right)$$

- $\arccos$ is the inverse of $\cos$: it maps a number between $-1$ and $1$ back to the angle (00:22:46–00:23:12).
- Memory tip from the lecturer: remember the first formula, then solve for $\cos\theta$ and apply $\arccos$ to both sides (00:23:15–00:23:56).
- A calculator or computer gives $\theta$, "usually in radians, not in degrees" (00:24:13–00:24:23).

Worked example (mine, checked in Python): $\mathbf{x} = (1, 0)$, $\mathbf{y} = (1, 1)$. Dot product $= 1$, $\lVert\mathbf{x}\rVert = 1$, $\lVert\mathbf{y}\rVert = \sqrt2$, so $\cos\theta = 1/\sqrt2$ and $\theta = 45^\circ = \pi/4$.

---

## Part 7 — One vector splits space in three (00:24:27–00:30:11)

Fix a vector $\mathbf{u}$ and place it at the origin. Imagine the **hyperplane** through the origin at $90^\circ$ to $\mathbf{u}$ (in 3D a plane, in 2D a line) (00:24:49–00:25:52). It divides space into "the space above the plane, the space below, and then the plane itself".

```
              u  (call this direction "up")
              ↑
              │         v with u·v > 0  → above, angle < 90°
  ────────────┼────────────  hyperplane through the origin, at 90° to u
              │         v with u·v = 0  → on the plane (orthogonal)
              │         v with u·v < 0  → below, angle > 90°
```

| Dot product with $\mathbf{u}$ | Angle $\theta$ | Where the point $\mathbf{v}$ lies |
|---|---|---|
| $\mathbf{u}\cdot\mathbf{v} > 0$ | $< 90^\circ$ | **above** the hyperplane |
| $\mathbf{u}\cdot\mathbf{v} = 0$ | $= 90^\circ$ | **on** the hyperplane: $\mathbf{u}$ and $\mathbf{v}$ are **orthogonal** |
| $\mathbf{u}\cdot\mathbf{v} < 0$ | $> 90^\circ$ | **below** the hyperplane |

(00:25:52–00:27:47.) "Above" just means "in the direction $\mathbf{u}$ points", even if it's drawn pointing down (00:26:20–00:26:39).

"This single vector $\mathbf{u}$, this direction, immediately halves our space ... and that's all done with a single vector, which is quite amazing" (00:27:47–00:28:02). This is how a support vector machine splits a data set ([[01 Vectors]] Part 1).

### The lecture's 2D example (00:28:02–00:30:11)
$\mathbf{v} = (-1, 3)$. The line through the origin at $90^\circ$ to $\mathbf{v}$ is the boundary.

| Point | Dot product with $\mathbf{v}$ | Result | Position |
|---|---|---|---|
| $\mathbf{a} = (3, 1)$ | $(-1)(3) + (3)(1) = 0$ | zero | **on** the line |
| $\mathbf{b} = (2, 4)$ | $(-1)(2) + (3)(4) = 10$ | positive | **above** |
| $\mathbf{c} = (1, -3)$ | $(-1)(1) + (3)(-3) = -10$ | negative | **below** |

"We don't care so much about this value, but it's larger than zero as expected." And "if you do this with trigonometry, things are much more complicated" (00:28:51–00:29:34).

> [!tip] Link to the equations lecture
> The line "all points on this line satisfy $-x_1 + 3x_2 = 0$" is a **linear equation** written as a dot product with the normal vector $(-1, 3)$ ([[04 Systems of linear equations]], 00:05:23–00:07:05).

---

> [!warning] Common slips
> - Drawing $\mathbf{a} - \mathbf{b}$ pointing from $\mathbf{a}$ to $\mathbf{b}$. It points from $\mathbf{b}$ to $\mathbf{a}$ (check with $\mathbf{b} + (\mathbf{a} - \mathbf{b}) = \mathbf{a}$).
> - Forgetting the square root in the length, or squaring a negative entry wrongly ($(-2)^2 = 4$).
> - Mixing up the two uses of $\arccos$: it takes a **number** in $[-1, 1]$ and returns an **angle**.
> - Thinking the dot product is only $0$ for **unit** vectors. It's $0$ for **any** two vectors at $90^\circ$.
> - Dividing by a zero vector's length when "normalising". The zero vector can't be made a unit vector.

---

## Practice

**1.** For $\mathbf{a} = (6, 4)$ and $\mathbf{b} = (4, -2)$, compute $\mathbf{a} + \mathbf{b}$, $\mathbf{a} - \mathbf{b}$ and $\mathbf{b} - \mathbf{a}$. Which one points from $\mathbf{b}$ to $\mathbf{a}$?
> [!success]- Answer
> $(10, 2)$, $(2, 6)$ and $(-2, -6)$. $\mathbf{a} - \mathbf{b}$ points from $\mathbf{b}$ to $\mathbf{a}$, since $\mathbf{b} + (\mathbf{a} - \mathbf{b}) = \mathbf{a}$.

**2.** What are the lengths of $(3, 4)$ and $(1, -2, 5)$?
> [!success]- Answer
> $\sqrt{9 + 16} = 5$ and $\sqrt{1 + 4 + 25} = \sqrt{30} \approx 5.48$.

**3.** Make $(3, 4)$ into a unit vector pointing the same way. Check that its length is 1.
> [!success]- Answer
> Divide by the length 5: $\left(\tfrac35, \tfrac45\right)$. Length: $\sqrt{\tfrac{9}{25} + \tfrac{16}{25}} = \sqrt1 = 1$.

**4.** Is $\left(\tfrac{1}{\sqrt2}, \tfrac{1}{\sqrt2}\right)$ a unit vector? Is it a *standard* unit vector?
> [!success]- Answer
> It's a unit vector: $\tfrac12 + \tfrac12 = 1$. It's not a standard unit vector, because those have a single 1 and zeros elsewhere.

**5.** What is the angle between $(1, 0)$ and $(1, 1)$? Between $(1, 0)$ and $(0, 1)$? Between $(1, 0)$ and $(-1, 0)$?
> [!success]- Answer
> $45^\circ$, $90^\circ$ and $180^\circ$. Dot products $1$, $0$ and $-1$; with the lengths this gives $\cos\theta = 1/\sqrt2$, $0$ and $-1$.

**6.** Two vectors have dot product $12$ and lengths $4$ and $6$. What is the angle?
> [!success]- Answer
> $\cos\theta = \dfrac{12}{4 \cdot 6} = \tfrac12$, so $\theta = \arccos(\tfrac12) = 60^\circ$ ($\pi/3$ radians).

**7.** With $\mathbf{u} = (-1, 3)$, are $(-3, 1)$, $(1, -3)$ and $(0, 0)$ above, on or below the line through the origin at $90^\circ$ to $\mathbf{u}$?
> [!success]- Answer
> $(-3, 1)$: $3 + 3 = 6 > 0$, above. $(1, -3)$: $-1 - 9 = -10 < 0$, below. $(0, 0)$: dot product $0$, on the line (the origin is always on it).

**8.** The dot product of two non-zero vectors is $0$. What do you know about them?
> [!success]- Answer
> They are **orthogonal**: the angle between them is $90^\circ$. This holds whatever their lengths: they don't have to be unit vectors.

**9.** What does multiplying $\mathbf{a}$ by $-0.75$ do to its direction and its length?
> [!success]- Answer
> The direction **flips** (negative scalar) and the length becomes $75\%$ of the original, i.e. 25% shorter.

**10.** Explain in one sentence why the dot product is not usually computed with $\lVert\mathbf{x}\rVert\,\lVert\mathbf{y}\rVert\cos\theta$.
> [!success]- Answer
> You'd need two square roots and the angle first, but the entry-wise sum $x_1 y_1 + \dots + x_d y_d$ is much easier. The formula is used for what it *means*, and to find $\theta$.

---

## Next
- [[03 Matrices]]: tables of numbers, and how they transform vectors.
