---
topic: Practice paper — vector distances and angles
lecture: "1.1, 1.2"
---
# Worksheet practice paper — vectors

## The problem — Task 1 (20 marks)

Given the seven vectors

$$
\mathbf{o}=\begin{pmatrix}-3\\5\\8\\6\end{pmatrix},\quad
\mathbf{p}_1=\begin{pmatrix}-3\\-1\\7\\-9\end{pmatrix},\quad
\mathbf{p}_2=\begin{pmatrix}4\\-3\\-1\\-6\end{pmatrix},\quad
\mathbf{p}_3=\begin{pmatrix}-4\\9\\-5\\5\end{pmatrix},
$$
$$
\mathbf{p}_4=\begin{pmatrix}4\\2\\6\\-9\end{pmatrix},\quad
\mathbf{p}_5=\begin{pmatrix}-7\\1\\5\\-2\end{pmatrix},\quad
\mathbf{p}_6=\begin{pmatrix}-9\\8\\0\\-9\end{pmatrix}.
$$

> The name $\mathbf{o}$ labels the given vector; it is not the zero vector.

**(a)** Given two points represented by $\mathbf{a}$ and $\mathbf{b}$, what does the expression $\lVert\mathbf{a}-\mathbf{b}\rVert$ mean? How is it computed? (5 marks)

**(b)** Rank the points represented by $\mathbf{p}_1,\ldots,\mathbf{p}_6$ according to their distance from $\mathbf{o}$, from closest to furthest. (5 marks)

**(c)** How do you compute the angle between two vectors $\mathbf{a}$ and $\mathbf{b}$? Provide the formula and explain all the notation used in it. (5 marks)

**(d)** Rank the points represented by $\mathbf{p}_1,\ldots,\mathbf{p}_6$ according to their angle to $\mathbf{o}$, from smallest to largest. (5 marks)

## Lesson route

This is a practice paper. The learner produces the answers on pencil and paper. Teach prerequisite ideas, check understanding, then return to each subtask. No completed paper answers in advance.

1. Vector subtraction and length → (a), (b).
2. Dot product and angle → (c), (d).
3. Later worksheets: eigenvectors and eigendecomposition; SVD; Boolean logic.

Sources: [[01 Vectors]], [[02 Vectors and geometry]]; lecture 1.2, 00:07:35–00:09:06 (subtraction), 00:10:35–00:11:27 (length).

## Working space

| Part | Learner's working | Check |
|---|---|---|
| (a) Meaning and computation | Pencil | ✅ distance between the points; subtract, square the entries of the result, add, square root |
| (b) Distance calculations and ranking | Pencil | ✅ $\mathbf p_5,\mathbf p_3,\mathbf p_1,\mathbf p_4,\mathbf p_6,\mathbf p_2$ |
| (c) Angle rule and notation | Pencil | ✅ $\cos\theta=\frac{\mathbf a\cdot\mathbf b}{\lVert\mathbf a\rVert\lVert\mathbf b\rVert}$, then $\theta=\arccos(\cdot)$; notation explained |
| (d) Angle calculations and ranking | Pencil | ✅ $\mathbf p_5,\mathbf p_3,\mathbf p_6,\mathbf p_1,\mathbf p_4,\mathbf p_2$ |

## Task 1 — results

Distances $\lVert\mathbf p_i-\mathbf o\rVert$ (sums of squares in brackets):

| Point | Sum of squares | Distance |
|---|---|---|
| $\mathbf p_1$ | 262 | 16.19 |
| $\mathbf p_2$ | 338 | 18.38 |
| $\mathbf p_3$ | 187 | 13.67 |
| $\mathbf p_4$ | 287 | 16.94 |
| $\mathbf p_5$ | 105 | 10.25 |
| $\mathbf p_6$ | 334 | 18.28 |

Angles to $\mathbf o$, with $\lVert\mathbf o\rVert=\sqrt{134}=11.58$:

| Point | $\mathbf p_i\cdot\mathbf o$ | $\lVert\mathbf p_i\rVert$ | $\cos\theta$ | $\theta$ |
|---|---|---|---|---|
| $\mathbf p_1$ | 6 | 11.83 | 0.0438 | $87.5^\circ$ |
| $\mathbf p_2$ | −71 | 7.87 | −0.779 | $141.2^\circ$ |
| $\mathbf p_3$ | 47 | 12.12 | 0.335 | $70.4^\circ$ |
| $\mathbf p_4$ | −8 | 11.70 | −0.059 | $93.4^\circ$ |
| $\mathbf p_5$ | 54 | 8.89 | 0.525 | $58.3^\circ$ |
| $\mathbf p_6$ | 13 | 15.03 | 0.0747 | $85.7^\circ$ |

> [!warning] Slips this session
> - Read $\lVert\mathbf a-\mathbf b\rVert$ as “length of a minus length of b”, then as “direction”. Fixed with a road diagram.
> - $(-3)^2$ answered as $-9$; re-tested with $(-2)^2$ and passed, then $0\div12$ wrongly answered as $0.978$.
> - Task 1(b): missed one column twice — used $6-(-5)=11$ for $\mathbf p_3$'s fourth entry instead of $6-5=1$, and left $\mathbf p_6$'s third entry as $0$ instead of $0-8=-8$.
> - Task 1(d): did not multiply the two lengths before dividing ($-0.344$ instead of $-0.059$); squared $\mathbf p_6$'s $-9$ as $4$, giving length $12.21$ instead of $15.03$; entered $\arccos(-0.779)$ as $141.76^\circ$ instead of $141.16^\circ$ (calculator in degree mode).
> - Could not recall the angle rule; needed a full worked example before rearranging it into symbols.

**Distance and angle are independent.** The two rankings differ ($\mathbf p_4$ jumps from fourth by distance to fifth by angle; $\mathbf p_6$ from fifth to third), which is exactly what the two different measures should do.

## Session state

The existing progress record says vector length, dot product and angles have been practised before; retention needed checking.

### Task 1(a) — observed this session

- Initially interpreted $\lVert\mathbf a-\mathbf b\rVert$ as subtracting two lengths; later confused length with direction. The road diagram and explicit arrow-versus-length comparison helped.
- Computed $(5,4)-(2,4)=(3,0)$ and the reversed subtraction $(-3,0)$ independently. Initially gave the latter length as $-3$ and $(-3)^2$ as $-9$. After a sign table, correctly answered $(-2)^2=4$ and $\sqrt9=3$. Re-test negative squares later without hints.
- On a second example, independently subtracted $(5,6)-(2,2)=(3,4)$, supplied squares $9,16$ and $\sqrt{25}=5$. Tutor supplied the calculation structure and addition.
- Learner's explanation after scaffolding: “it describes the length of distance from a to b”; wording refined to “the straight-line distance between the points.”
- Learner then stated the computation unaided in words: subtract the vectors, add the squared entries of the result, then take the square root.
- Task 1(a)'s two ideas have been articulated after guided examples. Four-dimensional application and delayed retention have not yet been checked. No original-paper numerical rankings have been computed.


We’ll use the paper as a **learning map**, not an answer sheet. I’ll teach the ideas, use small examples to find gaps, and check your pencil-and-paper reasoning.

The route:
1. Vector distances and angles.
2. Eigenvectors, matrix inverses and eigendecomposition.
3. SVD.
4. Boolean logic and truth tables.

I’ve linked **“Worksheet practice paper - vectors”** in Obsidian. Existing notes are untouched.

Your progress record says you’ve practised vector lengths and angles before, so we’ll check what remains familiar rather than restart everything.

**For Question 1(a), the expression is**
\[
\|\mathbf a-\mathbf b\|.
\]
**What do you think it means?** “I don’t remember” is enough to tell me where to begin.

---
---


Not quite. Those are two different operations:

| Expression | What happens first |
|---|---|
| \(\|\mathbf a\|-\|\mathbf b\|\) | Find each length, then subtract the lengths |
| \(\|\mathbf a-\mathbf b\|\) | Subtract the **vectors**, then find the length of the result |

Let’s work just on the subtraction. For
\[
\mathbf a=\begin{pmatrix}5\\4\end{pmatrix},
\qquad
\mathbf b=\begin{pmatrix}2\\4\end{pmatrix},
\]
we subtract matching entries.

**What vector do you get for \(\mathbf a-\mathbf b\)?**

---
---


Yes:
\[
\mathbf a-\mathbf b=
\begin{pmatrix}5-2\\4-4\end{pmatrix}
=
\begin{pmatrix}3\\0\end{pmatrix}.
\]

This arrow moves **3 units horizontally and 0 vertically**.

The bars in \(\|\mathbf a-\mathbf b\|\) ask for the length of that arrow.

**How long is the arrow \(\begin{pmatrix}3\\0\end{pmatrix}\)?**

---
---


Yes—if you mean **square each entry, add the squares, then take the square root**:

\[
\left\|\begin{pmatrix}3\\0\end{pmatrix}\right\|
=\sqrt{3^2+0^2}.
\]

We don’t square the pair \((3,0)\) as one number.

**What does \(\sqrt{3^2+0^2}\) give you?**

---
---


Yes:
\[
\|\mathbf a-\mathbf b\|=\sqrt{9+0}=3.
\]

For \(\mathbf a=(5,4)\) and \(\mathbf b=(2,4)\), the points are 3 units apart:

```text
b = (2,4) ──── 3 units ──── a = (5,4)
```

**So, in your own words, what does \(\|\mathbf a-\mathbf b\|\) measure?**

---
---


Yes—the **length of the difference vector** \(\mathbf a-\mathbf b\). Geometrically, that is the **straight-line distance between the two points**.

\[
\mathbf a=\begin{pmatrix}5\\4\end{pmatrix},
\qquad
\mathbf b=\begin{pmatrix}2\\4\end{pmatrix}.
\]

**If we reverse the subtraction to \(\mathbf b-\mathbf a\), what vector do we get?**

---
---


Yes:
\[
\mathbf b-\mathbf a=\begin{pmatrix}-3\\0\end{pmatrix}.
\]

The arrow now points the opposite way.

**What is its length, \(\sqrt{(-3)^2+0^2}\)?**

---
---


Not quite—**length cannot be negative**. The minus sign tells us the arrow’s direction, not its length.

For \(\mathbf b-\mathbf a=(-3,0)\), first we square the entries:
\[
(-3)^2=(-3)\times(-3).
\]

**What is \((-3)\times(-3)\)?**

---
---


It is **\(9\), not \(-9\)**. Two negative factors multiply to a positive:

| Expression | Meaning | Result |
|---|---|---|
| \(3\times(-3)\) | Positive × negative | \(-9\) |
| \((-3)\times(-3)\) | Negative × negative | \(9\) |

The brackets matter: \((-3)^2\) means **the whole number \(-3\) multiplied by itself**.

**Using that rule, what is \((-2)^2=(-2)\times(-2)\)?**

---
---


Yes, \((-2)^2=4\).

Returning to our arrow \((-3,0)\):
\[
\|(-3,0)\|=\sqrt{(-3)^2+0^2}=\sqrt{9}.
\]

**What is \(\sqrt{9}\)?**

---
---


Yes. Both arrows have length \(3\):

\[
\|\mathbf a-\mathbf b\|=3,
\qquad
\|\mathbf b-\mathbf a\|=3.
\]

Reversing the subtraction changes the **direction**, not the **distance**.

For Question 1(a):
\[
\|\mathbf a-\mathbf b\|
\]

**How would you now explain what this measures, in your own words?**

---
---


Not direction—the bars ask **“how far?”**, not “which way?”

Imagine two places on a straight road:

```text
B ● ─────────────── ● A
         3 metres
```

| Notation | What it describes |
|---|---|
| \(\mathbf a-\mathbf b\) | The arrow from B to A |
| \(\|\mathbf a-\mathbf b\|\) | The arrow’s length: **3 metres** |

**If you walk back from A to B, how far do you walk?**

---
---


Yes—**3 metres**, whichever way you walk.

\[
\|\mathbf a-\mathbf b\|
\]

means **the distance between the points A and B**. The subtraction makes the arrow; the bars measure its length.

```text
B ● ─────── 3 metres ─────── ● A
```

**Does \(\|\mathbf a-\mathbf b\|\) tell us how far apart A and B are, or which direction to travel?**

---
---


Yes—**the distance between the two points**.

Let’s try points that differ both horizontally and vertically:
\[
\mathbf a=\begin{pmatrix}5\\6\end{pmatrix},
\qquad
\mathbf b=\begin{pmatrix}2\\2\end{pmatrix}.
\]

To find \(\|\mathbf a-\mathbf b\|\), we first subtract the vectors.

**What is \(\mathbf a-\mathbf b\)?**

---
---


Yes:
\[
\mathbf a-\mathbf b=\begin{pmatrix}3\\4\end{pmatrix}.
\]

To find its length, we square each entry:
\[
\|\mathbf a-\mathbf b\|=\sqrt{3^2+4^2}.
\]

**What are \(3^2\) and \(4^2\)?**

---
---


Yes. Adding those squares gives:
\[
\|\mathbf a-\mathbf b\|=\sqrt{9+16}=\sqrt{25}.
\]

**What is \(\sqrt{25}\)?**

---
---


Yes—the points are **5 units apart**:
\[
\|\mathbf a-\mathbf b\|=\sqrt{3^2+4^2}=5.
\]

You used three steps:
1. Subtract matching entries.
2. Square each difference and add.
3. Take the square root.

**For Question 1(a), how would you now explain \(\|\mathbf a-\mathbf b\|\) in your own words?**

---
---


Yes. You can simply say **“the straight-line distance between points A and B.”** “Length of distance” isn’t needed.

Question 1(a) also asks **how it is computed**.

**What steps would you write for calculating \(\|\mathbf a-\mathbf b\|\)?**

---
---


Yes—that answers **how to compute it**. Together with “the straight-line distance between the points,” you have both parts of 1(a).

For **1(b)**, we use the same method with four entries. Start with:
\[
\mathbf p_1=\begin{pmatrix}-3\\-1\\7\\-9\end{pmatrix},
\qquad
\mathbf o=\begin{pmatrix}-3\\5\\8\\6\end{pmatrix}.
\]

**What vector do you get for \(\mathbf p_1-\mathbf o\)?**

---
---


**Either order works for distance.** I chose \(\mathbf p_1-\mathbf o\), but \(\mathbf o-\mathbf p_1\) is equally valid.

Reversing the subtraction reverses the arrow, but keeps its length:
\[
\|\mathbf p_1-\mathbf o\|=\|\mathbf o-\mathbf p_1\|.
\]

Like our earlier arrows \((3,0)\) and \((-3,0)\): both had length \(3\).

Using
\[
\mathbf p_1=\begin{pmatrix}-3\\-1\\7\\-9\end{pmatrix},
\qquad
\mathbf o=\begin{pmatrix}-3\\5\\8\\6\end{pmatrix},
\]
**what do you get for \(\mathbf p_1-\mathbf o\)?**

---
---


Correct:
\[
\mathbf p_1-\mathbf o=\begin{pmatrix}0\\-6\\-1\\-15\end{pmatrix}.
\]

Next, square each of the four entries.

**What are the four squares?**

---
---


All four correct, including \((-15)^2=225\).

**What is the sum \(0+36+1+225\)?**

---
---


\[
\|\mathbf p_1-\mathbf o\|=\sqrt{262}.
\]

**Which two whole numbers does \(\sqrt{262}\) fall between?** (Try \(16^2\) and \(17^2\).)

---
---


Fair. Then use it — but for the **ranking itself**, don’t take square roots.

Squaring never reorders numbers, so the order of \(\sqrt{\text{sum}}\) is the same as the order of the **sums of squares**. Compare the sums, then take roots only if you want the actual distances.

Our rows so far (entries of \(\mathbf p_i-\mathbf o\), then the sum of their squares):

| Point | \(\mathbf p_i-\mathbf o\) | Sum of squares | Distance |
|---|---|---|---|
| \(\mathbf p_1\) | \((0,-6,-1,-15)\) | \(262\) | \(\sqrt{262}=16.19\) |
| \(\mathbf p_2\) | ? | ? | |
| \(\mathbf p_3\) | ? | ? | |
| \(\mathbf p_4\) | ? | ? | |
| \(\mathbf p_5\) | ? | ? | |
| \(\mathbf p_6\) | ? | ? | |

This is the pencil-and-paper part of 1(b). **Fill the five rows and send me the five sums** (or tell me to check your `/sd` working).

---
---


Three of those match mine: \(\mathbf p_2=18.38\), \(\mathbf p_4=16.94\), \(\mathbf p_5=10.25\). Two do not: \(\mathbf p_3\) and \(\mathbf p_6\).

So we can find the slip. **What difference vectors did you get for \(\mathbf p_3-\mathbf o\) and \(\mathbf p_6-\mathbf o\)?**

---
---


Both slips are in a single column:

- **\(\mathbf p_3\)** — your fourth entry is \(11\); \(\mathbf o\) and \(\mathbf p_3\) both have a 5 in that position. Also check the sign of your \(13\) (you subtracted the other way round; the length is unaffected, the entries are not).
- **\(\mathbf p_6\)** — your third entry is \(0\). \(\mathbf p_6\) has \(0\) there, but \(\mathbf o\) has \(8\), and every entry gets subtracted.

**Redo those two rows and give me the corrected vectors, sums and distances.**

---
---


Yes. Now **what are the two corrected sums, and the two distances?**

---
---


Distances to \(\mathbf o\): \(\mathbf p_5=10.25\), \(\mathbf p_3=13.67\), \(\mathbf p_1=16.19\), \(\mathbf p_4=16.94\), \(\mathbf p_6=18.28\), \(\mathbf p_2=18.38\).

**Write the ranking from closest to furthest** — that is your answer to 1(b).

---
---


Ranking confirmed: \(\mathbf p_5,\ \mathbf p_3,\ \mathbf p_1,\ \mathbf p_4,\ \mathbf p_6,\ \mathbf p_2\).

One check to note on your paper: \(\mathbf p_6\) and \(\mathbf p_2\) are nearly tied (sums \(334\) vs \(338\)). Comparing rounded distances there is risky — comparing the sums of squares is exact, so state which one you used.

Now 1(c): **how do you find the angle between two vectors \(\mathbf a\) and \(\mathbf b\)?** Write whatever rule or formula you remember, and say what each symbol means.

---
---


Notes: **[[02 Vectors and geometry]] → Part 6 — Angles and the dot product** (lecture 1.2, 00:17:23–00:24:27). The three lines you need are under “Computing the angle” (00:22:09), and in the transcript at 00:18:20 and 00:23:24.

The one idea is just this: the dot product is the two lengths multiplied by the cosine of the angle between them:
\[
\mathbf x\cdot\mathbf y=\lVert\mathbf x\rVert\,\lVert\mathbf y\rVert\cos\theta .
\]

Let us re-anchor it on something you can see. Take
\[
\mathbf x=\begin{pmatrix}3\\0\end{pmatrix},\qquad \mathbf y=\begin{pmatrix}0\\4\end{pmatrix}.
\]

**What is \(\mathbf x\cdot\mathbf y\)?**

---
---


The dot product is **one number, not a pair**: multiply matching entries, then add the results.
\[
\mathbf x\cdot\mathbf y=3\cdot 0+0\cdot 4=0+0=0 .
\]

Putting that into the formula:
\[
0=3\cdot 4\cdot\cos\theta=12\cos\theta .
\]

**What is \(\cos\theta\)?**

---
---


Not quite. The equation is
\[
0=12\cos\theta .
\]

To get \(\cos\theta\) on its own, divide both sides by \(12\):
\[
\cos\theta=\frac{0}{12}.
\]

**What is \(0\) divided by \(12\)?**

---
---


Yes, \(\cos\theta=0\).

**Which angle has a cosine of \(0\)?** (Use \(\arccos\) on a calculator, or reason it out from the two arrows.)

---
---


Then \(\theta=90^\circ\) — consistent with both arrows: \((3,0)\) points along the \(x\)-axis, \((0,4)\) along the \(y\)-axis.

Now the same step with letters. Starting from
\[
\mathbf x\cdot\mathbf y=\lVert\mathbf x\rVert\,\lVert\mathbf y\rVert\cos\theta,
\]
**rearrange it so that \(\cos\theta\) is alone on one side.** Write the result.

---
---


Worked example, all four steps:

\[
\mathbf a=\begin{pmatrix}6\\0\end{pmatrix},\qquad \mathbf b=\begin{pmatrix}3\\4\end{pmatrix}
\]

| Step | What we do | Numbers |
|---|---|---|
| 1 | Dot product: multiply matching entries, add | \(6\cdot3+0\cdot4=18\) |
| 2 | Lengths: square entries, add, square root | \(\lVert\mathbf a\rVert=6\), \(\lVert\mathbf b\rVert=\sqrt{9+16}=5\) |
| 3 | Divide the dot product by the two lengths multiplied | \(\dfrac{18}{6\cdot5}=\dfrac{18}{30}=0.6\) |
| 4 | That is \(\cos\theta\); undo cosine with \(\arccos\) | \(\theta=\arccos(0.6)=53.13^\circ\) |

Now look at step 3. **Where did the 18 come from, and where did the 30 come from?**

---
---


Exactly. So step 3, in words: **the dot product, divided by the two lengths multiplied.**

**Now write that same step in symbols** — start with \(\cos\theta=\) and use \(\mathbf a\cdot\mathbf b\), \(\lVert\mathbf a\rVert\), \(\lVert\mathbf b\rVert\).

---
---


That is the formula. 1(c) also asks you to **explain all the notation used in it**.

**Say in one line what each of these means:** \(\mathbf a\cdot\mathbf b\), \(\ \lVert\mathbf a\rVert\), \(\ \lVert\mathbf b\rVert\), \(\ \theta\), and \(\arccos\).

---
---


Plain words first, one line each:

| Notation | Read as | What it means |
|---|---|---|
| \(\mathbf a\cdot\mathbf b\) | “a dot b”, the dot product | Multiply matching entries of \(\mathbf a\) and \(\mathbf b\), add the results. A single number. |
| \(\lVert\mathbf a\rVert\) | “the norm of a”, the length of \(\mathbf a\) | Square every entry of \(\mathbf a\), add them, take the square root. How long the arrow is. |
| \(\lVert\mathbf b\rVert\) | “the norm of b”, the length of \(\mathbf b\) | Same, for \(\mathbf b\). |
| \(\theta\) | “theta”, the angle between \(\mathbf a\) and \(\mathbf b\) | Measured where the two arrows meet when both start at the same point. Between \(0^\circ\) and \(180^\circ\). |
| \(\arccos\) | “arc cosine”, the inverse cosine | Undoes \(\cos\): takes a number in \([-1,1]\) and gives back the angle that has that cosine. |

The order matters here: cosine takes **an angle and returns a number**; \(\arccos\) takes **a number and returns an angle**. Mixing those two up is the commonest slip on this question.

**Which symbol in the table tells you how long an arrow is?**

---
---


The double bars, yes — \(\lVert\ \rVert\).

On to 1(d). Same formula, now with \(\mathbf o\) as one of the vectors. For each point we need three numbers: \(\mathbf p_i\cdot\mathbf o\), \(\lVert\mathbf o\rVert\), \(\lVert\mathbf p_i\rVert\).

\[
\mathbf o=\begin{pmatrix}-3\\5\\8\\6\end{pmatrix},\qquad
\mathbf p_1=\begin{pmatrix}-3\\-1\\7\\-9\end{pmatrix}.
\]

**What is \(\mathbf p_1\cdot\mathbf o\)?** (Four products, then add — watch the signs.)

---
---


Correct: \(9-5+56-54=6\).

Next, the length of \(\mathbf p_1\):
\[
\lVert\mathbf p_1\rVert=\sqrt{(-3)^2+(-1)^2+7^2+(-9)^2}.
\]

**What is the sum inside the root, and the length to 2 decimal places?**

---
---


That is \(\lVert\mathbf o\rVert=\sqrt{134}=11.58\) — you have just computed the other one, which we need for every row anyway.

For \(\mathbf p_1\) the entries are \(-3,-1,7,-9\):
\[
9+1+49+81=140,\qquad \lVert\mathbf p_1\rVert=\sqrt{140}.
\]

**What is \(\sqrt{140}\) to 2 decimal places?**

---
---


\(\sqrt{140}=11.83\). That is the last of the three numbers for this row:
\[
\mathbf p_1\cdot\mathbf o=6,\qquad \lVert\mathbf o\rVert=11.58,\qquad \lVert\mathbf p_1\rVert=11.83 .
\]

**Divide the dot product by the product of the lengths, then take \(\arccos\): what angle do you get for \(\mathbf p_1\)?**

---
---


\(\theta\approx87.5^\circ\) for \(\mathbf p_1\). That is one row done.

Two shortcuts before the remaining five:

- \(\lVert\mathbf o\rVert\) is the same in every row, so it cannot change the order. For ranking, compare \(\dfrac{\mathbf p_i\cdot\mathbf o}{\lVert\mathbf p_i\rVert}\) — the distances and angles order the same way.
- Cosine **decreases** as the angle grows from \(0^\circ\) to \(180^\circ\), so the smallest angle is the **largest** cosine.

Fill the remaining rows:

| Point | \(\mathbf p_i\cdot\mathbf o\) | \(\lVert\mathbf p_i\rVert\) | \(\cos\theta\) | \(\theta\) |
|---|---|---|---|---|
| \(\mathbf p_1\) | \(6\) | \(11.83\) | \(0.0438\) | \(87.5^\circ\) |
| \(\mathbf p_2\) | ? | ? | ? | ? |
| \(\mathbf p_3\) | ? | ? | ? | ? |
| \(\mathbf p_4\) | ? | ? | ? | ? |
| \(\mathbf p_5\) | ? | ? | ? | ? |
| \(\mathbf p_6\) | ? | ? | ? | ? |

**Send me the five rows, then the ranking from smallest angle to largest.**

---
---


Three of the four match mine: dot product \(-71\), length \(7.87\), cosine \(-0.779\). The angle does not: \(\arccos(-0.779)=141.16^\circ\), not \(141.76^\circ\). Re-enter that number and check the calculator is in **degree** mode, not radian.

Continue with \(\mathbf p_3,\mathbf p_4,\mathbf p_5,\mathbf p_6\).

---
---


That is the right answer — it differs from mine only because we rounded the cosine differently. Both count as \(141.2^\circ\).

Now \(\mathbf p_3,\mathbf p_4,\mathbf p_5,\mathbf p_6\).

---
---


All four match: \(47,\ 12.12,\ 0.335,\ 70.44^\circ\).

Next three: \(\mathbf p_4,\mathbf p_5,\mathbf p_6\).

---
---


Not what I get. **What dot product and what length did you get for \(\mathbf p_4\)?** \(\mathbf p_4=(4,2,6,-9)\), \(\mathbf o=(-3,5,8,6)\).

---
---


Both of those are right. So the slip is in the division itself.

The bottom of the fraction is the two lengths **multiplied**: \(\lVert\mathbf p_4\rVert\times\lVert\mathbf o\rVert\).

**What is \(11.704\times11.576\)?**

---
---


So the fraction is:
\[
\cos\theta=\frac{-8}{135.49}.
\]

**What is \(-8\div135.49\)?**

---
---


\(\cos\theta=-0.059\), so \(\theta=\arccos(-0.059)=93.4^\circ\).

Last two rows: \(\mathbf p_5\) and \(\mathbf p_6\).

---
---


\(\mathbf p_5\) is right (\(58.34^\circ\); your 58.36 is rounding).

\(\mathbf p_6\) is not: I get \(85.7^\circ\), and \(84.72\) looks like a transposed digit. **What were your three numbers for \(\mathbf p_6\)** — dot product, length, cosine?

---
---


Dot product \(13\) is right. The length is not: \(\mathbf p_6\)'s last entry is \(-9\), so it contributes \(81\), not \(4\).

\[
81+64+0+81=226 .
\]

**What is \(\sqrt{226}\), and then the cosine?**

---
---


All six now agree:

| Point | \(\theta\) |
|---|---|
| \(\mathbf p_1\) | \(87.5^\circ\) |
| \(\mathbf p_2\) | \(141.2^\circ\) |
| \(\mathbf p_3\) | \(70.4^\circ\) |
| \(\mathbf p_4\) | \(93.4^\circ\) |
| \(\mathbf p_5\) | \(58.3^\circ\) |
| \(\mathbf p_6\) | \(85.7^\circ\) |

**Write the ranking from smallest angle to largest** — that is 1(d).

---
---


Correct:
\[
\mathbf p_5\ (58.3^\circ),\ \mathbf p_3\ (70.4^\circ),\ \mathbf p_6\ (85.7^\circ),\ \mathbf p_1\ (87.5^\circ),\ \mathbf p_4\ (93.4^\circ),\ \mathbf p_2\ (141.2^\circ).
\]

Note the two rankings are different — \(\mathbf p_6\) is fifth by distance but third by angle. That is expected: distance and angle measure different things, so 1(d) is not a copy of 1(b).

Task 1 is done, with all the arithmetic done by you. I’ve written the results table and the slips into the worksheet.

Next is Task 2 — eigenvectors and eigendecomposition. Your record says those are not started, so it is a longer piece of teaching than 1 was, starting from what an eigenvector is.

**Continue into Task 2 now, or stop here?**

---
---


Stopped. Task 1 is recorded and pushed (`d1c0d2c`): the results tables, the slips, and “Task 2 next” in **[[Worksheet practice paper - vectors]]** and the module’s `00 Progress.md`.

Three things to re-test unannounced next time, from this session’s slips:

- \((-3)^2=9\), not \(-9\)
- multiply the two lengths **before** dividing in \(\cos\theta\)
- \((-9)^2=81\) when finding a length

Untouched files in your working tree are not mine: `config/course.md`, two Battleships worksheets, the untracked Probability notes and `Sec 2_*` transcripts, `.obsidian/`. I left them out of the commit.

For the Python lectures: `notes/Learning/Principles of Programming/` is up to date on your side.

---
---


Committed and pushed: `65d5f1a` — both Battleships worksheets plus the untracked `Battleships feedback - next-project checklist.md` (I took that as part of the finished project; say if you wanted it left out).

Still uncommitted, untouched by me:

- `config/course.md` — modified
- `.obsidian/`, `lectures/BUCI091H7/Sec 2_1..2_4_default.txt` — untracked
- the Probability notes and four worksheet notes (23–27) — untracked
- the practice-paper worksheet shows modified again because my chat replies are appended to it

Worth knowing: the module notes 23–27 and the four probability worksheets are written but never committed. Want those in too?

---
---


We stopped after **Task 1 (vectors)**. The next part is **Task 2: eigenvectors and eigendecomposition**.

I’ve linked the existing worksheet; open **Worksheet practice paper - vectors** in Obsidian.

I haven’t pulled from Git: there are existing local changes, including to this worksheet, and I don’t want to risk overwriting them. Shall we continue with Task 2?

---
---


Let’s begin with a quick warm-up before Task 2.

What is \((-3)^2\)?

---
---


Correct: \((-3)^2 = (-3)\times(-3)=9\).

For Task 2, we’ll start with the idea of an eigenvector.

Suppose a matrix changes the vector \(\begin{pmatrix}1\\2\end{pmatrix}\) into \(\begin{pmatrix}3\\6\end{pmatrix}\).

**What number could you multiply both entries of the first vector by to get the second?**

---
---


Exactly: multiplying both entries by **3** gives \(\begin{pmatrix}3\\6\end{pmatrix}\).

The matrix has stretched the vector without moving it off its original line. That makes \(\begin{pmatrix}1\\2\end{pmatrix}\) an **eigenvector** of this matrix. The number it was multiplied by, **3**, is its **eigenvalue**.

Now suppose a matrix changes \(\begin{pmatrix}1\\2\end{pmatrix}\) into \(\begin{pmatrix}2\\5\end{pmatrix}\).

Can you get the second vector by multiplying **both entries** of the first by the same number?

---
---


Correct. The first entry was multiplied by **2**, but \(2\times2=4\), not \(5\). So it wasn’t the same multiplier for both entries.

For this matrix, \(\begin{pmatrix}1\\2\end{pmatrix}\) is **not** an eigenvector.

One more: a matrix changes \(\begin{pmatrix}1\\2\end{pmatrix}\) into \(\begin{pmatrix}-2\\-4\end{pmatrix}\).

Is \(\begin{pmatrix}1\\2\end{pmatrix}\) an eigenvector of this matrix?

---
---


Yes! Both entries are multiplied by the same number, so it is an eigenvector.

\[
\begin{pmatrix}1\\2\end{pmatrix}
\quad\longrightarrow\quad
\begin{pmatrix}-2\\-4\end{pmatrix}
\]

What is its **eigenvalue**—the number both entries were multiplied by?

---
---


Correct: the eigenvalue is **\(-2\)**. The negative sign means the vector points in the opposite direction, but it stays on the same line.

Next, let’s look at the actual paper. Do you have Task 2 in front of you?

---
---
