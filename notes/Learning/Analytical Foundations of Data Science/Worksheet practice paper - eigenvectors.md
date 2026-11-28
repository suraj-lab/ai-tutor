---
topic: Practice paper — eigenvectors and eigendecomposition
lecture: "1.4, 3.2"
---
# Worksheet practice paper — eigenvectors

## Task 2 — the problem

The matrix

$$
A = \begin{pmatrix}
0 & -20 & -12 \\
-2 & -6 & -6 \\
4 & 4 & 8
\end{pmatrix}
$$

has eigenvalues $2$, $4$ and $-4$.

**(a)** Compute the set of eigenvectors corresponding to the three eigenvalues and compute one concrete eigenvector for each eigenvalue. Explain the approach! (15 marks)

**(b)** Write down the eigendecomposition of $A$ by constructing suitable matrices $P$, $D$ and $P^{-1}$. Hint: You will need to compute the inverse of $P$ using the method discussed in Session 3.1. (15 marks)

**(c)** Use the decomposition from the previous task to compute $A^5 + 3A^3$. Explain your approach. (5 marks)

Show your workings! In particular, when solving a system of linear equations, use the Gauss-Jordan method as discussed in the lecture and annotate every step.

## What we've checked

- $(-3)^2 = 9$ — answered correctly.
- $(1,2)$ changing to $(3,6)$: both entries are multiplied by 3, so $(1,2)$ is an eigenvector and 3 is its eigenvalue.
- $(1,2)$ changing to $(2,5)$: no single number multiplies both entries, so it is not an eigenvector for that matrix.
- $(1,2)$ changing to $(-2,-4)$: correctly identified as an eigenvector with eigenvalue $-2$. A negative multiplier reverses the arrow but keeps it on the same line.

## Part (a) — eigenvalue 2

The lecture starts from $A\mathbf v=\lambda\mathbf v$ and rearranges to $(A-\lambda I)\mathbf v=\mathbf 0$. For $\lambda=2$, subtract 2 from the diagonal of $A$: $2I$ has 2s on the diagonal and zeros elsewhere.

$$
\left(\begin{array}{ccc|c}
-2&-20&-12&0\\
-2&-8&-6&0\\
4&4&6&0
\end{array}\right)
\xrightarrow{R_1\div(-2)}
\left(\begin{array}{ccc|c}
1&10&6&0\\
-2&-8&-6&0\\
4&4&6&0
\end{array}\right)
$$

Then, annotated row operations:

$$
\left(\begin{array}{ccc|c}
1&10&6&0\\0&12&6&0\\4&4&6&0
\end{array}\right)
\xrightarrow{R_3\leftarrow R_3-4R_1}
\left(\begin{array}{ccc|c}
1&10&6&0\\0&12&6&0\\0&-36&-18&0
\end{array}\right)
$$

The first table follows $R_2\leftarrow R_2+2R_1$.

$$
\left(\begin{array}{ccc|c}
1&10&6&0\\0&12&6&0\\0&-36&-18&0
\end{array}\right)
\xrightarrow{R_2\div12}
\left(\begin{array}{ccc|c}
1&10&6&0\\0&1&0.5&0\\0&-36&-18&0
\end{array}\right)
\xrightarrow{R_3\leftarrow R_3+36R_2}
\left(\begin{array}{ccc|c}
1&10&6&0\\0&1&0.5&0\\0&0&0&0
\end{array}\right)
$$

$$
\left(\begin{array}{ccc|c}
1&10&6&0\\0&1&0.5&0\\0&0&0&0
\end{array}\right)
\xrightarrow{R_1\leftarrow R_1-10R_2}
\left(\begin{array}{ccc|c}
1&0&1&0\\0&1&0.5&0\\0&0&0&0
\end{array}\right).
$$

The non-zero rows give $x_1+x_3=0$ and $x_2+0.5x_3=0$. Let the free variable $x_3=t$: then $x_1=-t$ and $x_2=-0.5t$.

**Eigenvectors for eigenvalue 2:** $\mathbf v=(-t,-0.5t,t)$ for $t\ne0$. Choosing $t=2$ gives $(-2,-1,2)$; choosing $t=1$ gives $(-1,-0.5,1)$. The zero vector is excluded.

**Check using the lecture's columns method:**

$$
A\begin{pmatrix}-2\\-1\\2\end{pmatrix}
=-2\begin{pmatrix}0\\-2\\4\end{pmatrix}
-1\begin{pmatrix}-20\\-6\\4\end{pmatrix}
+2\begin{pmatrix}-12\\-6\\8\end{pmatrix}
=\begin{pmatrix}0\\4\\-8\end{pmatrix}
+\begin{pmatrix}20\\6\\-4\end{pmatrix}
+\begin{pmatrix}-24\\-12\\16\end{pmatrix}
=\begin{pmatrix}-4\\-2\\4\end{pmatrix}
=2\begin{pmatrix}-2\\-1\\2\end{pmatrix}.
$$

## Part (a) — eigenvalue 4

Subtract 4 from the diagonal, then use Gauss–Jordan:

$$
\left(\begin{array}{ccc|c}-4&-20&-12&0\\-2&-10&-6&0\\4&4&4&0\end{array}\right)
\xrightarrow{R_1\div(-4)}
\left(\begin{array}{ccc|c}1&5&3&0\\-2&-10&-6&0\\4&4&4&0\end{array}\right)
\xrightarrow{R_2\leftarrow R_2+2R_1}
\left(\begin{array}{ccc|c}1&5&3&0\\0&0&0&0\\4&4&4&0\end{array}\right)
$$

$$
\xrightarrow{R_3\leftarrow R_3-4R_1}
\left(\begin{array}{ccc|c}1&5&3&0\\0&0&0&0\\0&-16&-8&0\end{array}\right)
\xrightarrow{R_2\leftrightarrow R_3}
\left(\begin{array}{ccc|c}1&5&3&0\\0&-16&-8&0\\0&0&0&0\end{array}\right)
\xrightarrow{R_2\div(-16)}
\left(\begin{array}{ccc|c}1&5&3&0\\0&1&0.5&0\\0&0&0&0\end{array}\right)
$$

$$
\xrightarrow{R_1\leftarrow R_1-5R_2}
\left(\begin{array}{ccc|c}1&0&0.5&0\\0&1&0.5&0\\0&0&0&0\end{array}\right).
$$

The rows give $x_1=-0.5x_3$ and $x_2=-0.5x_3$. Let $x_3=t$ be free. The eigenvector set is $(-0.5t,-0.5t,t)$ for $t\ne0$. Choosing $t=2$ gives $(-1,-1,2)$.

**Check:**

$$
A\begin{pmatrix}-1\\-1\\2\end{pmatrix}
=-1\begin{pmatrix}0\\-2\\4\end{pmatrix}
-1\begin{pmatrix}-20\\-6\\4\end{pmatrix}
+2\begin{pmatrix}-12\\-6\\8\end{pmatrix}
=\begin{pmatrix}0\\2\\-4\end{pmatrix}
+\begin{pmatrix}20\\6\\-4\end{pmatrix}
+\begin{pmatrix}-24\\-12\\16\end{pmatrix}
=\begin{pmatrix}-4\\-4\\8\end{pmatrix}
=4\begin{pmatrix}-1\\-1\\2\end{pmatrix}.
$$

## Part (a) — eigenvalue −4

Subtract $-4$ from the diagonal, then use Gauss–Jordan:

$$
\left(\begin{array}{ccc|c}4&-20&-12&0\\-2&-2&-6&0\\4&4&12&0\end{array}\right)
\xrightarrow{R_1\div4}
\left(\begin{array}{ccc|c}1&-5&-3&0\\-2&-2&-6&0\\4&4&12&0\end{array}\right)
\xrightarrow{R_2\leftarrow R_2+2R_1}
\left(\begin{array}{ccc|c}1&-5&-3&0\\0&-12&-12&0\\4&4&12&0\end{array}\right)
$$

$$
\xrightarrow{R_3\leftarrow R_3-4R_1}
\left(\begin{array}{ccc|c}1&-5&-3&0\\0&-12&-12&0\\0&24&24&0\end{array}\right)
\xrightarrow{R_2\div(-12)}
\left(\begin{array}{ccc|c}1&-5&-3&0\\0&1&1&0\\0&24&24&0\end{array}\right)
\xrightarrow{R_3\leftarrow R_3-24R_2}
\left(\begin{array}{ccc|c}1&-5&-3&0\\0&1&1&0\\0&0&0&0\end{array}\right)
$$

$$
\xrightarrow{R_1\leftarrow R_1+5R_2}
\left(\begin{array}{ccc|c}1&0&2&0\\0&1&1&0\\0&0&0&0\end{array}\right).
$$

The rows give $x_1=-2x_3$ and $x_2=-x_3$. Let $x_3=t$ be free. The eigenvector set is $(-2t,-t,t)$ for $t\ne0$. Choosing $t=1$ gives $(-2,-1,1)$.

**Check:**

$$
A\begin{pmatrix}-2\\-1\\1\end{pmatrix}
=-2\begin{pmatrix}0\\-2\\4\end{pmatrix}
-1\begin{pmatrix}-20\\-6\\4\end{pmatrix}
+1\begin{pmatrix}-12\\-6\\8\end{pmatrix}
=\begin{pmatrix}0\\4\\-8\end{pmatrix}
+\begin{pmatrix}20\\6\\-4\end{pmatrix}
+\begin{pmatrix}-12\\-6\\8\end{pmatrix}
=\begin{pmatrix}8\\4\\-4\end{pmatrix}
=-4\begin{pmatrix}-2\\-1\\1\end{pmatrix}.
$$

## Part (b) — eigendecomposition

Lecture 3.2 (00:07:32–00:09:08): $A=PDP^{-1}$, where columns of $P$ are eigenvectors and the diagonal of $D$ contains matching eigenvalues in the same order. The learner constructed $P$ from the three vectors above:

$$P=\begin{pmatrix}-2&-1&-2\\-1&-1&-1\\2&2&1\end{pmatrix}.$$

Matching eigenvalues in the same order give

$$D=\begin{pmatrix}2&0&0\\0&4&0\\0&0&-4\end{pmatrix}.$$

To find $P^{-1}$, use the lecture 3.1 method, starting with $(P\mid I)$:

$$
\left(\begin{array}{ccc|ccc}-2&-1&-2&1&0&0\\-1&-1&-1&0&1&0\\2&2&1&0&0&1\end{array}\right)
\xrightarrow{R_1\div(-2)}
\left(\begin{array}{ccc|ccc}1&0.5&1&-0.5&0&0\\-1&-1&-1&0&1&0\\2&2&1&0&0&1\end{array}\right)
$$

$$
\xrightarrow{R_2\leftarrow R_2+R_1}
\left(\begin{array}{ccc|ccc}1&0.5&1&-0.5&0&0\\0&-0.5&0&-0.5&1&0\\2&2&1&0&0&1\end{array}\right)
\xrightarrow{R_3\leftarrow R_3-2R_1}
\left(\begin{array}{ccc|ccc}1&0.5&1&-0.5&0&0\\0&-0.5&0&-0.5&1&0\\0&1&-1&1&0&1\end{array}\right).
$$

$$
\xrightarrow{R_2\div(-0.5)}
\left(\begin{array}{ccc|ccc}1&0.5&1&-0.5&0&0\\0&1&0&1&-2&0\\0&1&-1&1&0&1\end{array}\right)
\xrightarrow{R_3\leftarrow R_3-R_2}
\left(\begin{array}{ccc|ccc}1&0.5&1&-0.5&0&0\\0&1&0&1&-2&0\\0&0&-1&0&2&1\end{array}\right)
$$

$$
\xrightarrow{R_1\leftarrow R_1-0.5R_2}
\left(\begin{array}{ccc|ccc}1&0&1&-1&1&0\\0&1&0&1&-2&0\\0&0&-1&0&2&1\end{array}\right)
\xrightarrow{R_3\div(-1)}
\left(\begin{array}{ccc|ccc}1&0&1&-1&1&0\\0&1&0&1&-2&0\\0&0&1&0&-2&-1\end{array}\right)
\xrightarrow{R_1\leftarrow R_1-R_3}
\left(\begin{array}{ccc|ccc}1&0&0&-1&3&1\\0&1&0&1&-2&0\\0&0&1&0&-2&-1\end{array}\right).
$$

Thus $P^{-1}=\begin{pmatrix}-1&3&1\\1&-2&0\\0&-2&-1\end{pmatrix}$.

**Inverse check**, using the lecture's pen-and-paper layout (Session 3.1, 00:08:38–00:12:05):

```text
                 P⁻¹
              -1   3   1
               1  -2   0
               0  -2  -1

P   -2 -1 -2   [ 1   0   0 ]
    -1 -1 -1   [ 0   1   0 ]
     2  2  1   [ 0   0   1 ]
```

$PP^{-1}=I$. The learner calculated the first five entries with prompts and supplied the four remaining entries together.

## Part (c) — $A^5+3A^3$

Approach: because $A=PDP^{-1}$, every power is $A^k=PD^kP^{-1}$ (lecture 3.2). So

$$A^5+3A^3=P(D^5+3D^3)P^{-1},$$

and $D^k$ only raises each diagonal entry to the power $k$:

$$D^5+3D^3=\begin{pmatrix}2^5+3(2^3)&0&0\\0&4^5+3(4^3)&0\\0&0&(-4)^5+3((-4)^3)\end{pmatrix}=\begin{pmatrix}56&0&0\\0&1216&0\\0&0&-1216\end{pmatrix}.$$

First product $P(D^5+3D^3)$:

$$\begin{pmatrix}-112&-1216&2432\\-56&-1216&1216\\112&2432&-1216\end{pmatrix}.$$

Then multiply on the right by $P^{-1}$:

$$A^5+3A^3=\begin{pmatrix}-1104&-2768&-2544\\-1160&-168&-1272\\2320&-2096&1328\end{pmatrix}.$$

Checked against a direct computation of $A^5+3A^3$: identical. Also checked $PDP^{-1}=A$ and all three eigenvector pairs.

**Additional details:** Task 2 complete — (a) sets and one eigenvector per eigenvalue with the columns check; (b) $P$, $D$, $P^{-1}$ by $R$-operations on $(P\mid I)$, then $PP^{-1}=I$; (c) the power shortcut and both products. Slips prompted: arithmetic in the $(P\mid I)$ steps (right-hand-side signs, $-56$ vs $-168$ style), and sign errors on negative diagonal powers.

**Next:** Part 2(a) explanation is written; remaining paper items are Task 3 (SVD) and Task 4 (Boolean logic).


## Next

[[Worksheet practice paper - vectors]] · [[06 Eigenvectors and eigenvalues]] · [[08 Eigendecomposition]]


I’ve created and linked **Worksheet practice paper - eigenvectors** in Obsidian. It records what we’ve checked today and has space for Task 2; your Task 1 worksheet is unchanged.

I don’t have the exact wording of Task 2 in the notes. Could you paste it here, or put it in the worksheet and send it with `/sd`?

---
---


Got it. I’ve added the matrix and its three eigenvalues to the worksheet.

Send the questions when you’re ready.

---
---


I’ve added all three questions and the working requirements to the worksheet.

For **part (a)**, we’re given an eigenvalue of **2**. That means we’re looking for non-zero vectors that the matrix \(A\) changes by multiplying every entry by 2.

In symbols, if we call such a vector \(\mathbf v\), we want:

\[
A\mathbf v = 2\mathbf v
\]

Before we calculate: what does the right-hand side, \(2\mathbf v\), mean in plain words?

---
---


Yes—that’s the idea. **\(2\mathbf v\) means multiply every entry of \(\mathbf v\) by 2.**

For example, if

\[
\mathbf v=\begin{pmatrix}1\\3\end{pmatrix},
\]

what would \(2\mathbf v\) be?

---
---


Correct: \(2\mathbf v=\begin{pmatrix}2\\6\end{pmatrix}\).

So for our paper, \(A\mathbf v=2\mathbf v\) says:

> Applying \(A\) to \(\mathbf v\) gives the same result as multiplying every entry of \(\mathbf v\) by 2.

The paper’s vectors have **three entries**. If we call them

\[
\mathbf v=\begin{pmatrix}x\\y\\z\end{pmatrix},
\]

what is \(2\mathbf v\)?

---
---


Exactly:

\[
2\mathbf v=\begin{pmatrix}2x\\2y\\2z\end{pmatrix}.
\]

Now we need the other side, \(A\mathbf v\). We’ll take it one row at a time:

\[
A=\begin{pmatrix}
0&-20&-12\\
-2&-6&-6\\
4&4&8
\end{pmatrix},
\qquad
\mathbf v=\begin{pmatrix}x\\y\\z\end{pmatrix}.
\]

Using the **first row** of \(A\), what is the first entry of \(A\mathbf v\)?

---
---


The **\(0x\)** part is zero, yes. But the first entry also includes the other two products:

\[
(0\times x)+(-20\times y)+(-12\times z).
\]

What does that simplify to?

---
---


Good catch. **Not quite:** I started expanding \(A\mathbf v\) row by row, but that isn’t the sequence used in your eigenvectors lecture. Sorry—I should have followed it.

The lecture’s approach is:

1. Start with \(A\mathbf v=\lambda\mathbf v\).
2. Rearrange it to \((A-\lambda I)\mathbf v=\mathbf 0\).
3. Subtract the eigenvalue from the **diagonal** of \(A\), then use Gauss–Jordan.

We’ll follow that structure and annotate each row operation, as the paper asks.

For the first eigenvalue, \(\lambda=2\), we need \(A-2I\):

\[
A=\begin{pmatrix}
\boxed{0}&-20&-12\\
-2&\boxed{-6}&-6\\
4&4&\boxed{8}
\end{pmatrix}.
\]

The boxes mark the diagonal. Starting with the first box: what is \(0-2\)?

---
---


Yes. From now on, I’ll follow **your lecture notes and their methods**, and I’ll say explicitly if something isn’t in the recordings I have.

For part (a), the lecture’s first calculation for eigenvalue \(2\) is to subtract \(2\) from each diagonal entry of \(A\):

\[
\begin{pmatrix}
\boxed{0}&-20&-12\\
-2&\boxed{-6}&-6\\
4&4&\boxed{8}
\end{pmatrix}
\]

Starting with the first diagonal entry, what is \(0-2\)?

---
---


Correct: \(0-2=-2\).

Next diagonal entry: what is \(-6-2\)?

---
---


Correct: \(-6-2=-8\).

The last diagonal entry is \(8\). What is \(8-2\)?

---
---


Correct. We’ve subtracted \(2\) from each diagonal entry:

\[
A-2I=
\begin{pmatrix}
-2&-20&-12\\
-2&-8&-6\\
4&4&6
\end{pmatrix}.
\]

The lecture’s next step is to put a **zero right-hand side** alongside it:

\[
\left(
\begin{array}{ccc|c}
-2&-20&-12&0\\
-2&-8&-6&0\\
4&4&6&0
\end{array}
\right).
\]

Before we use Gauss–Jordan: can you see which three entries changed from the original \(A\)?

---
---


Yes—the diagonal entries. We change only those because \(I\), the **identity matrix**, has 1s on its diagonal and 0s everywhere else:

\[
2I=
\begin{pmatrix}
2&0&0\\
0&2&0\\
0&0&2
\end{pmatrix}.
\]

So in \(A-2I\), we subtract \(2\) on the diagonal and \(0\) everywhere else.

Does that explain why the other entries stay the same?

---
---


Let’s look at just **one entry outside the diagonal**:

\[
\begin{pmatrix}
0&\boxed{-20}&-12\\
-2&-6&-6\\
4&4&8
\end{pmatrix}
-
\begin{pmatrix}
2&\boxed{0}&0\\
0&2&0\\
0&0&2
\end{pmatrix}
\]

At the boxed position, we calculate \(-20-0\).

What does that give?

---
---


Right: \(-20-0=-20\). It stays the same because we subtracted **zero**.

Now look at the first diagonal position:

\[
\begin{pmatrix}
\boxed{0}&-20&-12\\
-2&-6&-6\\
4&4&8
\end{pmatrix}
-
\begin{pmatrix}
\boxed{2}&0&0\\
0&2&0\\
0&0&2
\end{pmatrix}
\]

Here we subtract \(2\), not \(0\). What does \(0-2\) give?

---
---


Yes, \(-2\). So the diagonal changes because that’s where \(2I\) has its 2s; everywhere else, it has 0s.

For eigenvalue \(2\), our starting table is:

\[
\left(
\begin{array}{ccc|c}
-2&-20&-12&0\\
-2&-8&-6&0\\
4&4&6&0
\end{array}
\right).
\]

In Gauss–Jordan, we work toward a **1 in the top-left corner**. What could we divide the entire first row by to change its first entry from \(-2\) to \(1\)?

---
---


Yes! We work towards a **1 in the top-left position**, then use that row to make the entries beneath it zero. That’s the first stage of Gauss–Jordan.

Our first row is:

\[
(-2,\;-20,\;-12\mid 0)
\]

What could you divide **every entry in the row** by to turn the first \(-2\) into \(1\)?

---
---


Exactly: divide the whole first row by \(-2\).

Starting with the second entry, what is \(-20\div(-2)\)?

---
---


You’re right that \(-12\div(-2)=6\).

For \(-20\div(-2)\), both numbers are negative. Let’s check by multiplying:

\[
(-2)\times 10=-20
\]

So what is \(-20\div(-2)\)?

---
---


Yes, **10**. A negative divided by a negative is positive.

We’ve divided the whole first row by \(-2\), so the table is now:

\[
\left(
\begin{array}{ccc|c}
1&10&6&0\\
-2&-8&-6&0\\
4&4&6&0
\end{array}
\right)
\]

We annotate that step as **\(R_1\div(-2)\)**: “divide row 1 by \(-2\).”

Next we want a zero below the \(1\). The first entry of row 2 is \(-2\). How many copies of row 1 could we **add** to row 2 to make that entry zero?

---
---


Yes! Add **2 copies of row 1** to row 2: \(-2+2(1)=0\).

I’ve put the current table and working space in the worksheet.

Next, the second entry of row 2:

\[
-8+2(10)=\;?
\]

---
---


Correct: \(-8+20=12\).

Now the **third entry**:

\[
-6+2(6)=\;?
\]

---
---


Correct: \(-6+12=6\).

Finally, the **right-hand side**:

\[
0+2(0)=\;?
\]

---
---


Yes, \(0\).

So the new second row is \((0,\;12,\;6\mid 0)\). We annotate the operation as \(R_2 \leftarrow R_2+2R_1\).

\[
\left(
\begin{array}{ccc|c}
1&10&6&0\\
0&12&6&0\\
4&4&6&0
\end{array}
\right)
\]

Next we want a zero beneath the first \(1\), in row 3. How many copies of row 1 could we **subtract** from row 3 to turn its first entry, \(4\), into \(0\)?

---
---


Correct: subtract **4 copies of row 1** from row 3.

We annotate this as \(R_3\leftarrow R_3-4R_1\).

Starting with the second entry of row 3:

\[
4-4(10)=\;?
\]

---
---


Correct: \(4-40=-36\).

Now the third entry of row 3:

\[
6-4(6)=\;?
\]

---
---


Let’s check that one in two steps:

\[
6-4(6)
\]

First, what is \(4\times6\)?

---
---


That’s right: \(6-24=-18\).

The right-hand side is \(0-4(0)=0\), so after \(R_3\leftarrow R_3-4R_1\), we have:

\[
\left(
\begin{array}{ccc|c}
1&10&6&0\\
0&12&6&0\\
0&-36&-18&0
\end{array}
\right).
\]

Next we want a **1 in the second row, second column**. What could we divide the whole second row by to turn \(12\) into \(1\)?

---
---


Yes: divide **every entry in row 2 by 12**.

The row is currently:

\[
(0,\;12,\;6\mid 0).
\]

The first two entries become \(0\) and \(1\). What does \(6\div12\) give?

---
---


Correct: \(6\div12=0.5\).

After \(R_2\div12\), the table is:

\[
\left(
\begin{array}{ccc|c}
1&10&6&0\\
0&1&0.5&0\\
0&-36&-18&0
\end{array}
\right).
\]

Now we use that \(1\) to make the \(-36\) beneath it zero.

How many copies of row 2 could we **add** to row 3?

---
---


Yes. I checked **[[05 Gauss-Jordan elimination]]**:

- At **00:11:16–00:12:33**, the lecturer says to **divide** the row by its pivot to make the pivot \(1\).
- At **00:13:26–00:14:41**, he uses **subtraction** in an example: \(R_2\leftarrow R_2-2R_1\).

Subtraction is also adding a *negative* multiple of a row, one of the lecture’s three row operations.

Our current table is:

\[
\left(
\begin{array}{ccc|c}
1&10&6&0\\
0&1&0.5&0\\
0&-36&-18&0
\end{array}
\right).
\]

How many copies of row 2 could we **add** to row 3 to turn \(-36\) into \(0\)?

---
---


The entry we want to change is **\(-36\)**, yes. To bring it to zero, we need to add something to it:

\[
-36+\;?=0
\]

What number goes in the gap?

---
---


Correct: \(-36+36=0\). So we add **36 copies of row 2** to row 3:

\[
R_3\leftarrow R_3+36R_2.
\]

For the third entry, that gives:

\[
-18+36(0.5)=\;?
\]

---
---


Correct: \(-18+18=0\). The whole third row becomes zero:

\[
\left(
\begin{array}{ccc|c}
1&10&6&0\\
0&1&0.5&0\\
0&0&0&0
\end{array}
\right).
\]

For Gauss–Jordan, we also need a zero **above** the \(1\) in column 2. The entry above it is \(10\).

How many copies of row 2 could we **subtract** from row 1 to turn that \(10\) into zero?

---
---


Correct: subtract **10 copies of row 2** from row 1:

\[
R_1\leftarrow R_1-10R_2.
\]

For the third entry of row 1, what is

\[
6-10(0.5)\;?
\]

---
---


Correct: \(6-5=1\).

After \(R_1\leftarrow R_1-10R_2\), we have:

\[
\left(
\begin{array}{ccc|c}
1&0&1&0\\
0&1&0.5&0\\
0&0&0&0
\end{array}
\right).
\]

I’ve updated the worksheet with the annotated steps.

The lecture now translates the rows back into equations. The three columns represent \(x_1\), \(x_2\), and \(x_3\).

What equation does the **first row** represent?

---
---


No problem. Let’s take the first row one entry at a time:

\[
\begin{array}{ccc|c}
1&0&1&0\\
x_1&x_2&x_3&\text{right-hand side}
\end{array}
\]

The first \(1\) means **\(1\times x_1\)**. The \(0\) means **\(0\times x_2\)**.

What does the third entry, \(1\), mean?

---
---


Exactly: \(1\times x_3\).

Putting the first row together:

\[
1x_1+0x_2+1x_3=0.
\]

The middle term is zero. What does that leave us with?

---
---


Yes: written as an equation,

\[
x_1+x_3=0.
\]

That’s **one equation**: the two values add up to zero; they don’t each have to be zero.

For example, if \(x_3=2\), what could \(x_1\) be so that \(x_1+x_3=0\)?

---
---


Correct: \(-2+2=0\). So \(x_1=-2\) when \(x_3=2\).

Now let’s read the second row:

\[
\begin{array}{ccc|c}
0&1&0.5&0\\
x_1&x_2&x_3&\text{right-hand side}
\end{array}
\]

The \(0\) means there’s no \(x_1\) term. What equation do the remaining entries give?

---
---


You’re right to ask. The \(x_3=2\) was **my example**, not a value taken from the lecture or the paper. I should have labelled it and explained why I chose it: I wanted to show that \(x_1+x_3=0\) doesn’t force both values to be zero. We haven’t chosen a value for the paper yet.

The lecture’s method is to read the equations from the rows, then identify a **free variable** and call it \(t\) before choosing a convenient value.

We’ll return to the actual second row:

\[
\begin{array}{ccc|c}
0&1&0.5&0\\
x_1&x_2&x_3&\text{right-hand side}
\end{array}
\]

What does the \(1\) in the second column represent?

---
---


Exactly: \(1x_2\), or just \(x_2\).

The \(0.5\) is in the \(x_3\) column. What does that entry represent?

---
---


Yes, **half of \(x_3\)**, written \(0.5x_3\).

The second row therefore gives:

\[
x_2+0.5x_3=0.
\]

We now have the two equations from the non-zero rows:

\[
\begin{aligned}
x_1+x_3&=0\\
x_2+0.5x_3&=0
\end{aligned}
\]

The lecture next identifies a **free variable**: one we can choose, with the other values following from it. Here that variable is \(x_3\).

If we subtract \(x_3\) from both sides of the first equation, what does \(x_1\) equal?

---
---


Exactly:

\[
x_1=0-x_3=-x_3.
\]

For the second equation,

\[
x_2+0.5x_3=0,
\]

what do we get for \(x_2\) if we subtract \(0.5x_3\) from both sides?

---
---


Correct:

\[
x_1=-x_3,\qquad x_2=-0.5x_3.
\]

Following the lecture, we call the free variable \(x_3=t\). Substituting \(t\) for \(x_3\), what does \(x_1\) become?

---
---


That’s okay. Think of \(t\) as a **new name** for \(x_3\):

\[
x_1=-x_3
\qquad\text{and}\qquad
x_3=t.
\]

If we replace \(x_3\) with its new name \(t\), what does \(x_1=-x_3\) become?

---
---


Exactly: \(x_1=-t\).

We also had:

\[
x_2=-0.5x_3,\qquad x_3=t.
\]

Replace \(x_3\) with \(t\). What does \(x_2\) become?

---
---


Correct—both mean the same thing:

\[
x_2=-0.5t=-\frac12t.
\]

So our three entries are:

\[
x_1=-t,\qquad x_2=-0.5t,\qquad x_3=t.
\]

Putting them into a column gives:

\[
\mathbf v=\begin{pmatrix}-t\\-0.5t\\t\end{pmatrix}.
\]

The lecture then picks a convenient value for \(t\) to get **one concrete eigenvector**. We must avoid \(t=0\), because the zero vector is not an eigenvector.

What would the three entries be if we chose \(t=2\)?

---
---


Correct! For \(t=2\), we get the concrete eigenvector

\[
\mathbf v=\begin{pmatrix}-2\\-1\\2\end{pmatrix}
\]

for eigenvalue \(2\).

For the **set**, we keep \(t\) as a variable:

\[
\left\{
\begin{pmatrix}-t\\-0.5t\\t\end{pmatrix}
: t\ne0
\right\}.
\]

We exclude \(t=0\) because it gives the zero vector.

The lecture checks an eigenvector by applying \(A\) and seeing whether the result equals the eigenvalue times the vector. Before doing that calculation, what should \(2\mathbf v\) be for our vector \(\begin{pmatrix}-2\\-1\\2\end{pmatrix}\)?

---
---


\(2\mathbf v\) means **multiply every entry of the vector \(\mathbf v\) by 2**.

Here,

\[
\mathbf v=\begin{pmatrix}-2\\-1\\2\end{pmatrix}.
\]

Starting with the first entry: what is \(2\times(-2)\)?

---
---


Correct: the first entry of \(2\mathbf v\) is \(-4\).

\[
2\begin{pmatrix}-2\\-1\\2\end{pmatrix}
=
\begin{pmatrix}-4\\?\\?\end{pmatrix}
\]

What is \(2\times(-1)\)?

---
---


Yes. So far:

\[
2\begin{pmatrix}-2\\-1\\2\end{pmatrix}
=
\begin{pmatrix}-4\\-2\\?\end{pmatrix}
\]

What is \(2\times2\)?

---
---


Correct. So the result we’re checking for is:

\[
2\mathbf v=\begin{pmatrix}-4\\-2\\4\end{pmatrix}.
\]

**This next calculation is a check:** the lecture multiplies \(A\) by the eigenvector and checks that it gives the same result.

Using the lecture’s **columns** approach, the first column of \(A\) is \(\begin{pmatrix}0\\-2\\4\end{pmatrix}\), and the first entry of our eigenvector is \(-2\).

What do we get if we multiply that column by \(-2\)?

---
---


We’re still on **part 2(a)**, and only the **first eigenvalue, \(2\)**.

For this eigenvalue, we’ve found:

- **The set:** \(\begin{pmatrix}-t\\-0.5t\\t\end{pmatrix}\), where \(t\ne0\).
- **One concrete eigenvector:** \(\begin{pmatrix}-2\\-1\\2\end{pmatrix}\), by choosing \(t=2\).

The multiplication I just started is **only a check** that our concrete vector works. It isn’t a new part of the question. After that, we repeat the same method for eigenvalues **4** and **\(-4\)**.

Would you like to do the check now, or move straight to eigenvalue \(4\)?

---
---


Yes, exactly. We first worked out that every vector in this form works for eigenvalue \(2\):

\[
\mathbf v=\begin{pmatrix}-t\\-0.5t\\t\end{pmatrix},
\qquad t\ne0.
\]

Then we **choose** a non-zero value for \(t\) and plug it into that form. We chose \(t=2\):

\[
\mathbf v=\begin{pmatrix}
-2\\
-0.5(2)\\
2
\end{pmatrix}
=
\begin{pmatrix}-2\\-1\\2\end{pmatrix}.
\]

That gives **one concrete eigenvector**, as the question asks. A different non-zero choice for \(t\) gives another eigenvector for the same eigenvalue.

If we chose \(t=1\) instead, what would the three entries be?

---
---


Exactly. With \(t=1\), another eigenvector for eigenvalue \(2\) is:

\[
\begin{pmatrix}-1\\-0.5\\1\end{pmatrix}.
\]

Both vectors come from the **same set**; we chose \(t=2\) for our concrete answer because it gave us whole numbers. I’ve updated the worksheet with this working.

Ready to check our chosen vector \(\begin{pmatrix}-2\\-1\\2\end{pmatrix}\) against \(A\mathbf v=2\mathbf v\)?

---
---


Yes. **Computing an eigenvector for eigenvalue \(2\)** means finding a non-zero vector \(\mathbf v\) for which:

\[
A\mathbf v=2\mathbf v.
\]

We solved that equation and found the set

\[
\mathbf v=\begin{pmatrix}-t\\-0.5t\\t\end{pmatrix},\qquad t\ne0.
\]

Then we chose \(t=2\) to get **one concrete eigenvector**:

\[
\begin{pmatrix}-2\\-1\\2\end{pmatrix}.
\]

That addresses both things part (a) asks for **for eigenvalue \(2\)**. We still need to check it and repeat the process for \(4\) and \(-4\).

---
---


We want to check that:

\[
A\mathbf v=2\mathbf v
\quad\text{for}\quad
\mathbf v=\begin{pmatrix}-2\\-1\\2\end{pmatrix}.
\]

We already calculated the right-hand side:

\[
2\mathbf v=\begin{pmatrix}-4\\-2\\4\end{pmatrix}.
\]

Now we’ll calculate \(A\mathbf v\) using the lecture’s **columns method**. Start with the first column of \(A\), multiplied by the first entry of \(\mathbf v\):

\[
-2\begin{pmatrix}0\\-2\\4\end{pmatrix}.
\]

What does that give?

---
---


It isn’t a new eigenvector—sorry, I should have made that clear.

Our chosen eigenvector is still:

\[
\mathbf v=\begin{pmatrix}-2\\-1\\2\end{pmatrix}.
\]

The other column comes from the **first column of \(A\)**:

\[
A=\begin{pmatrix}
\boxed{0}&-20&-12\\
\boxed{-2}&-6&-6\\
\boxed{4}&4&8
\end{pmatrix}.
\]

In the lecture’s columns method, the first entry of \(\mathbf v\), which is \(-2\), tells us to multiply this first column of \(A\) by \(-2\). We’ll then do the same for the other columns and add the results.

Can you see where \(\begin{pmatrix}0\\-2\\4\end{pmatrix}\) comes from now?

---
---


Good! So the first piece of our **check** is:

\[
-2\begin{pmatrix}0\\-2\\4\end{pmatrix}.
\]

What do we get when we multiply each entry by \(-2\)?

---
---


The first entry of **\(\mathbf v\)** tells us how much of the first column of **\(A\)** to use. The second entry tells us how much of the second column, and so on.

Why? Matrix multiplication pairs entries in that order. For example, the **top entry** of \(A\mathbf v\) is:

\[
0(-2)+(-20)(-1)+(-12)(2).
\]

The first term, \(0(-2)\), pairs the top of \(A\)’s **first column** with the **first entry of \(\mathbf v\)**. The columns method groups all three entries from that same column together.

Does that help explain where the pairing comes from?

---
---


Yes—I checked the lecture transcript just now. In the **eigenvectors lecture at 00:16:10–00:16:40**, the lecturer checks an eigenvector by multiplying each column of the matrix by the corresponding entry of the vector, then adding them.

But I introduced it too quickly, and my explanation didn’t answer your “why”. Sorry.

The earlier **matrices lecture at 00:13:26–00:14:29** introduces this as a way to calculate a matrix–vector product:

\[
A\mathbf v
=
\underbrace{v_1\begin{pmatrix}\text{column 1 of }A\end{pmatrix}}_{\text{first pair}}
+
\underbrace{v_2\begin{pmatrix}\text{column 2 of }A\end{pmatrix}}_{\text{second pair}}
+
\underbrace{v_3\begin{pmatrix}\text{column 3 of }A\end{pmatrix}}_{\text{third pair}}.
\]

We’ve hit confusion twice, so we can **pause here** and save our place, or step back to the matrices lecture’s example before returning to the check. Which would you prefer?

---
---


Let’s keep the pace up. The **check** gives:

\[
A\begin{pmatrix}-2\\-1\\2\end{pmatrix}
=
\begin{pmatrix}-4\\-2\\4\end{pmatrix}
=
2\begin{pmatrix}-2\\-1\\2\end{pmatrix}.
\]

So our concrete vector works for eigenvalue \(2\).

Next, eigenvalue **\(4\)**. As before, subtract \(4\) from the diagonal of \(A\):

\[
A=\begin{pmatrix}
\boxed{0}&-20&-12\\
-2&\boxed{-6}&-6\\
4&4&\boxed{8}
\end{pmatrix}.
\]

What are the **three new diagonal entries**?

---
---


Yes. We chose \(t=2\), giving the eigenvector:

\[
\mathbf v=\begin{pmatrix}-2\\-1\\2\end{pmatrix}.
\]

**The check asks:** does applying \(A\) to this vector give the same result as multiplying it by the eigenvalue \(2\)?

\[
A\mathbf v\stackrel{?}{=}2\mathbf v
\]

First, the easier side: multiply every entry of \(\mathbf v\) by \(2\).

\[
2\begin{pmatrix}-2\\-1\\2\end{pmatrix}
=
\begin{pmatrix}?\\?\\?\end{pmatrix}
\]

What do you get?

---
---


\(A\) is the **original matrix given in the paper**:

\[
A=\begin{pmatrix}
0&-20&-12\\
-2&-6&-6\\
4&4&8
\end{pmatrix}.
\]

For the check, we use this original \(A\), **not** the \(A-2I\) table we reduced.

We’re checking whether:

\[
\underbrace{\begin{pmatrix}
0&-20&-12\\
-2&-6&-6\\
4&4&8
\end{pmatrix}
\begin{pmatrix}-2\\-1\\2\end{pmatrix}}_{A\mathbf v}
\quad=\quad
\underbrace{2\begin{pmatrix}-2\\-1\\2\end{pmatrix}}_{2\mathbf v}.
\]

Does that clear up which matrix we use?

---
---


The key difference is **what we’re doing**:

- We used **\(A-2I\)** to **find** the eigenvector.
- We use the original **\(A\)** to **check** it, because the definition says \(A\mathbf v=2\mathbf v\).

We found \(\mathbf v=\begin{pmatrix}-2\\-1\\2\end{pmatrix}\). Let’s calculate the right-hand side first:

\[
2\mathbf v=2\begin{pmatrix}-2\\-1\\2\end{pmatrix}
=\begin{pmatrix}?\\?\\?\end{pmatrix}.
\]

What are the three entries after multiplying each by \(2\)?

---
---


Yes: \(\begin{pmatrix}-4\\-2\\4\end{pmatrix}\) is the result of **\(2\mathbf v\)**.

Now we check whether **\(A\mathbf v\)** gives the same result. The lecture’s columns method starts by pairing the first entry of \(\mathbf v\), **\(-2\)**, with the first column of \(A\):

\[
-2\begin{pmatrix}0\\-2\\4\end{pmatrix}.
\]

Multiply each entry in that column by \(-2\). What do you get?

---
---


Almost: the first and third entries are right. For the middle entry, both numbers are negative:

\[
(-2)\times(-2)=\;?
\]

---
---


Correct. So the first piece is:

\[
-2\begin{pmatrix}0\\-2\\4\end{pmatrix}
=
\begin{pmatrix}0\\4\\-8\end{pmatrix}.
\]

Next, the **second entry** of \(\mathbf v\) is \(-1\), and the **second column** of \(A\) is \(\begin{pmatrix}-20\\-6\\4\end{pmatrix}\).

What is:

\[
-1\begin{pmatrix}-20\\-6\\4\end{pmatrix}\;?
\]

---
---


Correct:

\[
-1\begin{pmatrix}-20\\-6\\4\end{pmatrix}
=
\begin{pmatrix}20\\6\\-4\end{pmatrix}.
\]

Last piece: the third entry of \(\mathbf v\) is \(2\), and the third column of \(A\) is \(\begin{pmatrix}-12\\-6\\8\end{pmatrix}\).

What is:

\[
2\begin{pmatrix}-12\\-6\\8\end{pmatrix}\;?
\]

---
---


Correct. Now we add the three pieces **entry by entry**:

\[
A\mathbf v=
\begin{pmatrix}0\\4\\-8\end{pmatrix}
+
\begin{pmatrix}20\\6\\-4\end{pmatrix}
+
\begin{pmatrix}-24\\-12\\16\end{pmatrix}.
\]

Starting at the top: what is \(0+20-24\)?

---
---


Correct: the first entry is \(-4\).

For the second entry:

\[
4+6-12=\;?
\]

---
---


Correct: the second entry is \(-2\).

For the third entry:

\[
-8-4+16=\;?
\]

---
---


Correct! Putting the entries together:

\[
A\mathbf v=\begin{pmatrix}-4\\-2\\4\end{pmatrix}
=2\mathbf v.
\]

**The check passes:** \(\begin{pmatrix}-2\\-1\\2\end{pmatrix}\) is an eigenvector for eigenvalue \(2\). I’ve added the check to the worksheet.

Next is eigenvalue **\(4\)**. We start again with the original matrix and subtract \(4\) from its diagonal:

\[
A=\begin{pmatrix}
\boxed{0}&-20&-12\\
-2&\boxed{-6}&-6\\
4&4&\boxed{8}
\end{pmatrix}.
\]

What are the three diagonal entries after subtracting \(4\)?

---
---


Correct: \(-4,\,-10,\,4\).

So, with a zero right-hand side, our starting table for eigenvalue \(4\) is:

\[
\left(
\begin{array}{ccc|c}
-4&-20&-12&0\\
-2&-10&-6&0\\
4&4&4&0
\end{array}
\right).
\]

First, we want a \(1\) in the top-left corner. What could we divide the **whole first row** by?

---
---


Correct: divide row 1 by \(-4\), annotated \(R_1\div(-4)\).

The first row is currently:

\[
(-4,\;-20,\;-12\mid0).
\]

What are its four entries after dividing each by \(-4\)?

---
---


Correct. After \(R_1\div(-4)\):

\[
\left(
\begin{array}{ccc|c}
1&5&3&0\\
-2&-10&-6&0\\
4&4&4&0
\end{array}
\right).
\]

To make the \(-2\) below the first \(1\) into zero, how many copies of row 1 should we **add** to row 2?

---
---


Yes: \(R_2\leftarrow R_2+2R_1\).

Apply that to the whole row:

\[
(-2,\,-10,\,-6\mid0)+2(1,\,5,\,3\mid0).
\]

What is the resulting second row?

---
---


The last three entries are correct. Check the first entry once more:

\[
-2+2(1)=\;?
\]

---
---


Yes, \(0\). The entire second row becomes zero:

\[
\left(
\begin{array}{ccc|c}
1&5&3&0\\
0&0&0&0\\
4&4&4&0
\end{array}
\right).
\]

Next, we want to turn the \(4\) at the start of row 3 into zero. How many copies of row 1 should we **subtract** from row 3?

---
---


Correct: \(R_3\leftarrow R_3-4R_1\).

Apply it to the whole third row:

\[
(4,\;4,\;4\mid0)-4(1,\;5,\;3\mid0).
\]

What is the resulting third row?

---
---


Correct. After \(R_3\leftarrow R_3-4R_1\):

\[
\left(
\begin{array}{ccc|c}
1&5&3&0\\
0&0&0&0\\
0&-16&-8&0
\end{array}
\right).
\]

The lecture’s method moves the **all-zero row to the bottom**. After swapping rows 2 and 3, we have:

\[
\left(
\begin{array}{ccc|c}
1&5&3&0\\
0&-16&-8&0\\
0&0&0&0
\end{array}
\right).
\]

What should we divide the whole second row by to make its leading entry \(1\)?

---
---


Correct: \(R_2\div(-16)\).

The second row is \((0,\,-16,\,-8\mid0)\). What does it become after dividing every entry by \(-16\)?

---
---


The third entry, \(0.5\), is right. Check the second entry:

\[
-16\div(-16)=\;?
\]

---
---


Yes, \(1\). So after \(R_2\div(-16)\):

\[
\left(
\begin{array}{ccc|c}
1&5&3&0\\
0&1&0.5&0\\
0&0&0&0
\end{array}
\right).
\]

Now we need to make the \(5\) above the second \(1\) into zero.

How many copies of row 2 should we **subtract** from row 1?

---
---


Correct: \(R_1\leftarrow R_1-5R_2\).

For the third entry of row 1:

\[
3-5(0.5)=\;?
\]

---
---


Correct: \(3-2.5=0.5\).

After \(R_1\leftarrow R_1-5R_2\), we have:

\[
\left(
\begin{array}{ccc|c}
1&0&0.5&0\\
0&1&0.5&0\\
0&0&0&0
\end{array}
\right).
\]

I’ve updated the worksheet with the annotated steps.

As before, we read the non-zero rows as equations. What equation does the **first row** give?

---
---


Correct! The first row gives \(x_1+0.5x_3=0\), so:

\[
x_1=-0.5x_3.
\]

What does the **second row** give for \(x_2\)?

\[
\begin{array}{ccc|c}
0&1&0.5&0
\end{array}
\]

---
---


Exactly. So:

\[
x_1=-0.5x_3,\qquad x_2=-0.5x_3.
\]

Following the lecture, let the free variable \(x_3=t\). What are the three entries of the eigenvector in terms of \(t\)?

---
---


Good question. **No—\(x_3\) isn’t necessarily zero.** The last row is all zeros, but that row represents \(0=0\); it doesn’t set \(x_3\) to zero.

We have:

\[
x_1=-0.5x_3,\qquad x_2=-0.5x_3.
\]

Those equations tell us \(x_1\) and \(x_2\) **once we choose \(x_3\)**. There’s no separate equation fixing \(x_3\), so it’s free. We give it the name \(t\).

If \(x_3=t\), what does \(x_1=-0.5x_3\) become?

---
---


Correct. Since \(x_2=-0.5x_3\) as well, both \(x_1\) and \(x_2\) become \(-0.5t\).

So the eigenvectors for eigenvalue \(4\) have the form:

\[
\begin{pmatrix}
-0.5t\\
-0.5t\\
t
\end{pmatrix},
\qquad t\ne0.
\]

To get **one concrete eigenvector with whole-number entries**, what convenient non-zero value could we choose for \(t\)?

---
---


Yes! We can choose \(t=2\) again. The choice is separate for each eigenvalue.

Substitute \(t=2\) into:

\[
\begin{pmatrix}
-0.5t\\
-0.5t\\
t
\end{pmatrix}.
\]

What concrete eigenvector do you get?

---
---


Correct! One concrete eigenvector for eigenvalue \(4\) is:

\[
\mathbf v=\begin{pmatrix}-1\\-1\\2\end{pmatrix}.
\]

I’ve added the set and your working to the worksheet.

Now for the **check**, we compare \(A\mathbf v\) with \(4\mathbf v\). Starting with the easier side:

\[
4\begin{pmatrix}-1\\-1\\2\end{pmatrix}
=
\begin{pmatrix}?\\?\\?\end{pmatrix}.
\]

What are the three entries?

---
---


Because **4 is the eigenvalue we’re checking**.

The definition says that for an eigenvector \(\mathbf v\), applying \(A\) must give the same result as multiplying \(\mathbf v\) by its eigenvalue:

\[
A\mathbf v=\text{eigenvalue}\times\mathbf v.
\]

Last time the eigenvalue was **2**, so we checked \(A\mathbf v=2\mathbf v\). This time it’s **4**, so we check:

\[
A\mathbf v=4\mathbf v.
\]

For \(\mathbf v=\begin{pmatrix}-1\\-1\\2\end{pmatrix}\), what is \(4\mathbf v\)?

---
---


Yes—**4 times the vector**. That means multiply each of its entries by 4:

\[
4\mathbf v
=
4\begin{pmatrix}-1\\-1\\2\end{pmatrix}
=
\begin{pmatrix}
4(-1)\\
4(-1)\\
4(2)
\end{pmatrix}.
\]

What are the three results?

---
---


Correct:

\[
4\mathbf v=\begin{pmatrix}-4\\-4\\8\end{pmatrix}.
\]

Now we calculate \(A\mathbf v\) using the lecture’s columns method and see whether it matches. The first entry of \(\mathbf v\) is \(-1\), so the first piece is:

\[
-1\begin{pmatrix}0\\-2\\4\end{pmatrix}.
\]

What are its three entries?

---
---


Correct:

\[
-1\begin{pmatrix}0\\-2\\4\end{pmatrix}
=
\begin{pmatrix}0\\2\\-4\end{pmatrix}.
\]

The second entry of \(\mathbf v\) is also \(-1\). Multiply it by the second column of \(A\):

\[
-1\begin{pmatrix}-20\\-6\\4\end{pmatrix}
=
\begin{pmatrix}?\\?\\?\end{pmatrix}.
\]

What do you get?

---
---


Correct. The second piece is:

\[
\begin{pmatrix}20\\6\\-4\end{pmatrix}.
\]

The third entry of \(\mathbf v\) is \(2\). Multiply it by the third column of \(A\):

\[
2\begin{pmatrix}-12\\-6\\8\end{pmatrix}
=
\begin{pmatrix}?\\?\\?\end{pmatrix}.
\]

What do you get?

---
---


Correct. Now add the three pieces entry by entry:

\[
A\mathbf v=
\begin{pmatrix}0\\2\\-4\end{pmatrix}
+
\begin{pmatrix}20\\6\\-4\end{pmatrix}
+
\begin{pmatrix}-24\\-12\\16\end{pmatrix}.
\]

What vector do you get?

---
---


Exactly! We found:

\[
A\mathbf v=\begin{pmatrix}-4\\-4\\8\end{pmatrix}=4\mathbf v.
\]

So the check passes for our eigenvector with eigenvalue \(4\). I’ve recorded it in the worksheet.

Now for the last eigenvalue, **\(-4\)**. The lecture says to subtract the eigenvalue from each diagonal entry. This time that means subtracting **\(-4\)**:

\[
0-(-4),\qquad -6-(-4),\qquad 8-(-4).
\]

What are the three new diagonal entries?

---
---


The last two are correct: \(-2\) and \(12\).

For the first, remember that subtracting a negative means adding:

\[
0-(-4)=0+4=\;?
\]

---
---


Correct: \(4\). So the starting table for eigenvalue \(-4\) is:

\[
\left(
\begin{array}{ccc|c}
4&-20&-12&0\\
-2&-2&-6&0\\
4&4&12&0
\end{array}
\right).
\]

What should we divide the whole first row by to get a \(1\) in the top-left corner?

---
---


Correct: \(R_1\div4\).

The first row is:

\[
(4,\;-20,\;-12\mid0).
\]

What does the whole row become after dividing each entry by \(4\)?

---
---


Correct. After \(R_1\div4\):

\[
\left(
\begin{array}{ccc|c}
1&-5&-3&0\\
-2&-2&-6&0\\
4&4&12&0
\end{array}
\right).
\]

To turn the \(-2\) below the first \(1\) into zero, how many copies of row 1 should we **add** to row 2?

---
---


Correct: \(R_2\leftarrow R_2+2R_1\).

Apply it to the whole row:

\[
(-2,\,-2,\,-6\mid0)+2(1,\,-5,\,-3\mid0).
\]

What is the resulting second row?

---
---


Correct. After \(R_2\leftarrow R_2+2R_1\):

\[
\left(
\begin{array}{ccc|c}
1&-5&-3&0\\
0&-12&-12&0\\
4&4&12&0
\end{array}
\right).
\]

Next, to turn the \(4\) at the start of row 3 into zero, how many copies of row 1 should we **subtract** from row 3?

---
---


Correct: \(R_3\leftarrow R_3-4R_1\).

Apply it to the whole row:

\[
(4,\;4,\;12\mid0)-4(1,\;-5,\;-3\mid0).
\]

What is the resulting third row?

---
---


The first and last entries are \(0\), yes. Let’s check the second entry carefully:

\[
4-4(-5)=4-(-20).
\]

What is \(4-(-20)\)?

---
---


Correct: \(4-(-20)=24\).

Now the third entry:

\[
12-4(-3)=12-(-12).
\]

What does that give?

---
---


Correct. So after \(R_3\leftarrow R_3-4R_1\), we have:

\[
\left(
\begin{array}{ccc|c}
1&-5&-3&0\\
0&-12&-12&0\\
0&24&24&0
\end{array}
\right).
\]

Next we want a \(1\) in row 2, column 2. What should we divide the whole second row by?

---
---


Correct: \(R_2\div(-12)\).

The second row is \((0,\,-12,\,-12\mid0)\). What does it become after dividing every entry by \(-12\)?

---
---


Let’s check the entries separately. The first entry is indeed \(0\div(-12)=0\).

For the second entry:

\[
-12\div(-12)=\;?
\]

---
---


Correct. After \(R_2\div(-12)\):

\[
\left(
\begin{array}{ccc|c}
1&-5&-3&0\\
0&1&1&0\\
0&24&24&0
\end{array}
\right).
\]

Now we want to turn the \(24\) below the second \(1\) into zero. How many copies of row 2 should we **subtract** from row 3?

---
---


Correct: \(R_3\leftarrow R_3-24R_2\).

\[
(0,\;24,\;24\mid0)-24(0,\;1,\;1\mid0).
\]

What does the whole third row become?

---
---


Yes—the whole third row becomes \((0,0,0\mid0)\).

\[
\left(
\begin{array}{ccc|c}
1&-5&-3&0\\
0&1&1&0\\
0&0&0&0
\end{array}
\right).
\]

We also need a zero **above** the second \(1\). How many copies of row 2 should we **add** to row 1 to turn \(-5\) into zero?

---
---


Correct: \(R_1\leftarrow R_1+5R_2\).

For the third entry of row 1:

\[
-3+5(1)=\;?
\]

---
---


Correct: \(-3+5=2\).

After \(R_1\leftarrow R_1+5R_2\), we have:

\[
\left(
\begin{array}{ccc|c}
1&0&2&0\\
0&1&1&0\\
0&0&0&0
\end{array}
\right).
\]

I’ve recorded the annotated steps in the worksheet.

Reading the first row as an equation, what is \(x_1\) in terms of \(x_3\)?

---
---


Correct: \(x_1=-2x_3\).

The second row is:

\[
\begin{array}{ccc|c}
0&1&1&0
\end{array}
\]

What is \(x_2\) in terms of \(x_3\)?

---
---


Almost. The second row gives:

\[
x_2+x_3=0.
\]

If we subtract \(x_3\) from both sides, what is \(x_2\)?

---
---


Correct:

\[
x_1=-2x_3,\qquad x_2=-x_3.
\]

Let the free variable \(x_3=t\). What are the three entries of the eigenvector in terms of \(t\)?

---
---


We’re giving \(x_3\) the shorter name **\(t\)**, just as we did for the other eigenvalues.

Start with:

\[
x_1=-2x_3.
\]

If \(x_3=t\), replace \(x_3\) with \(t\). What does \(x_1\) become?

---
---


Correct: \(x_1=-2t\).

Now we have:

\[
x_2=-x_3,\qquad x_3=t.
\]

What does \(x_2\) become when we replace \(x_3\) with \(t\)?

---
---


If you meant **\(x_2=-t\)**, that’s correct: we replace \(x_3\) with \(t\).

So the three entries are:

\[
x_1=-2t,\qquad x_2=-t,\qquad x_3=t.
\]

What column vector do those three entries make?

---
---


Exactly. The eigenvectors for eigenvalue \(-4\) have the form:

\[
\begin{pmatrix}-2t\\-t\\t\end{pmatrix},
\qquad t\ne0.
\]

For one concrete eigenvector, this time we can choose \(t=1\) and still get whole numbers. What vector does that give?

---
---


We can choose **any non-zero value** for \(t\), including \(2\). There’s no rule that it must be the same for each eigenvalue.

Earlier, we chose \(2\) because it turned the \(-0.5t\) entries into whole numbers. This time, \(t=1\) already gives whole numbers, but **\(t=2\) works just as well**.

Using your choice, \(t=2\), what does

\[
\begin{pmatrix}-2t\\-t\\t\end{pmatrix}
\]

become?

---
---


Sure. Substituting \(t=1\):

\[
\begin{pmatrix}-2t\\-t\\t\end{pmatrix}
=
\begin{pmatrix}-2(1)\\-1\\1\end{pmatrix}.
\]

What is the resulting eigenvector?

---
---


Correct. One concrete eigenvector for eigenvalue \(-4\) is:

\[
\mathbf v=\begin{pmatrix}-2\\-1\\1\end{pmatrix}.
\]

I’ve added it and the full set to the worksheet.

For the **check**, we compare \(A\mathbf v\) with \(-4\mathbf v\). First:

\[
-4\begin{pmatrix}-2\\-1\\1\end{pmatrix}
=
\begin{pmatrix}?\\?\\?\end{pmatrix}.
\]

What are the three entries?

---
---


Correct:

\[
-4\mathbf v=\begin{pmatrix}8\\4\\-4\end{pmatrix}.
\]

Now calculate \(A\mathbf v\) using the lecture’s columns method. The first piece is:

\[
-2\begin{pmatrix}0\\-2\\4\end{pmatrix}.
\]

What does that give?

---
---


Correct: \(\begin{pmatrix}0\\4\\-8\end{pmatrix}\).

The second piece uses the second entry of \(\mathbf v\), which is \(-1\):

\[
-1\begin{pmatrix}-20\\-6\\4\end{pmatrix}.
\]

What does that give?

---
---


Correct: \(\begin{pmatrix}20\\6\\-4\end{pmatrix}\).

The third entry of \(\mathbf v\) is \(1\), so the last piece is:

\[
1\begin{pmatrix}-12\\-6\\8\end{pmatrix}.
\]

What does that give?

---
---


Correct. Now add the three pieces:

\[
A\mathbf v=
\begin{pmatrix}0\\4\\-8\end{pmatrix}
+
\begin{pmatrix}20\\6\\-4\end{pmatrix}
+
\begin{pmatrix}-12\\-6\\8\end{pmatrix}.
\]

What vector do you get?

---
---


Correct! That matches \(-4\mathbf v\), so the check passes.

That completes **part (a)**: we’ve found and checked a concrete eigenvector for each of the three eigenvalues. I’ve added the final check to the worksheet.

Next is **part (b)**: construct \(P\), \(D\), and \(P^{-1}\).

---
---


It’s **one main calculation, but several steps**:

1. Build \(P\) from the three eigenvectors we already found.
2. Build \(D\) from their eigenvalues.
3. Find \(P^{-1}\) using Gauss–Jordan—the longest part.

So we **don’t have to find the eigenvectors again**. The inverse will involve another annotated row-reduction table, but we can move faster and do whole rows at a time.

Would you like to continue, or take a break here?

---
---


We’ll pause here. I’ve saved your progress and noted your preference to **go a bit quicker**, using whole-row calculations where comfortable.

Next time: **Task 2(b)**—build \(P\) and \(D\), then find \(P^{-1}\) using the lecture’s method.

The notes are saved locally but not committed or synced; the existing working-tree changes are still untouched.

---
---


I’ve checked the lecture notes. **Part (b) asks us to rewrite the original matrix \(A\) as three matrices multiplied together:**

\[
A=PDP^{-1}
\]

This is called an **eigendecomposition**. The lecture says the three matrices are:

- **\(P\):** our eigenvectors from part (a), placed as **columns**.
- **\(D\):** their eigenvalues on the **diagonal**, with zeros elsewhere. Each eigenvalue must match its eigenvector’s position in \(P\).
- **\(P^{-1}\):** the **inverse** of \(P\). We’ll find it using the Session 3.1 method: put the identity matrix alongside \(P\), then use annotated Gauss–Jordan operations to turn the left side into the identity. The right side then gives \(P^{-1}\).

The eigendecomposition is explained in **lecture 3.2 at 00:07:32–00:09:08**; the inverse method is in **lecture 3.1 at 00:31:54–00:34:54**.

We already have the three eigenvector–eigenvalue pairs, so we won’t repeat part (a). Does the overall task make sense before we build \(P\)?

---
---


Our three pairs from **part (a)** are:

| Eigenvalue | Corresponding eigenvector |
|---|---|
| \(2\) | \(\begin{pmatrix}-2\\-1\\2\end{pmatrix}\) |
| \(4\) | \(\begin{pmatrix}-1\\-1\\2\end{pmatrix}\) |
| \(-4\) | \(\begin{pmatrix}-2\\-1\\1\end{pmatrix}\) |

They’re paired because, for example, applying \(A\) to the first vector gives **2 times** that vector.

### What \(PDP^{-1}\) means

The lecture describes applying the three matrices **from right to left**:

1. **\(P^{-1}\)** changes a vector into coordinates based on the eigenvectors.
2. **\(D\)** scales each of those coordinates by its matching eigenvalue.
3. **\(P\)** changes the result back to the usual coordinates.

Together, those three steps do the same job as applying \(A\) directly. That’s why we write \(A=PDP^{-1}\).

For constructing them, the important rule is: **if an eigenvector goes in column 1 of \(P\), its eigenvalue goes in position 1 on the diagonal of \(D\)**—and the same for columns 2 and 3.

If we put \(\begin{pmatrix}-2\\-1\\2\end{pmatrix}\) in the first column of \(P\), which eigenvalue must go first on the diagonal of \(D\)?

---
---


Correct: **2** goes first on the diagonal of \(D\), because it belongs to the first eigenvector.

Keeping the pairs in the order we found them, the columns of \(P\) will be:

\[
\underbrace{\begin{pmatrix}-2\\-1\\2\end{pmatrix}}_{\lambda=2}
\qquad
\underbrace{\begin{pmatrix}-1\\-1\\2\end{pmatrix}}_{\lambda=4}
\qquad
\underbrace{\begin{pmatrix}-2\\-1\\1\end{pmatrix}}_{\lambda=-4}.
\]

What would the **first row** of \(P\) be when we put these three columns side by side?

---
---


Correct. The first row takes the **top entry** from each eigenvector:

\[
P=\begin{pmatrix}
-2&-1&-2\\
?&?&?\\
?&?&?
\end{pmatrix}.
\]

What is the **second row**, using the middle entry of each eigenvector?

\[
\begin{pmatrix}-2\\\boxed{-1}\\2\end{pmatrix}
\quad
\begin{pmatrix}-1\\\boxed{-1}\\2\end{pmatrix}
\quad
\begin{pmatrix}-2\\\boxed{-1}\\1\end{pmatrix}
\]

---
---


Yes, the first entry is \(-1\). Each boxed entry is \(-1\), so the **whole second row** is:

\[
(-1,\;-1,\;-1).
\]

For the third row, take the bottom entry of each vector:

\[
\begin{pmatrix}-2\\-1\\\boxed{2}\end{pmatrix}
\quad
\begin{pmatrix}-1\\-1\\\boxed{2}\end{pmatrix}
\quad
\begin{pmatrix}-2\\-1\\\boxed{1}\end{pmatrix}
\]

What is the third row?

---
---


Correct! That gives us:

\[
P=\begin{pmatrix}
-2&-1&-2\\
-1&-1&-1\\
2&2&1
\end{pmatrix}.
\]

I’ve added \(P\) to the worksheet.

Next is \(D\). The lecture says to put the **matching eigenvalues on the diagonal** and zeros everywhere else. Our columns of \(P\) correspond, in order, to \(2\), \(4\), and \(-4\).

What does the diagonal of \(D\) look like?

---
---


Those are entries from the eigenvectors. For \(D\), we need the **eigenvalues** instead:

\[
\begin{array}{c|ccc}
\text{Column of }P & 1 & 2 & 3\\
\text{Matching eigenvalue} & 2 & 4 & -4
\end{array}
\]

The first diagonal entry is \(2\). What should the other two diagonal entries be?

---
---


Correct. So the diagonal is \(2,\,4,\,-4\), and all other entries are zero:

\[
D=\begin{pmatrix}
2&0&0\\
0&4&0\\
0&0&-4
\end{pmatrix}.
\]

We now have \(P\) and \(D\). The remaining part is finding **\(P^{-1}\)**.

The lecture’s method starts by placing the identity matrix \(I\) beside \(P\):

\[
\left(
\begin{array}{ccc|ccc}
-2&-1&-2&1&0&0\\
-1&-1&-1&0&1&0\\
2&2&1&0&0&1
\end{array}
\right).
\]

We use Gauss–Jordan to turn the **left side** into \(I\). Every row operation applies to the **whole row**, including the right side. When the left side is \(I\), the right side is \(P^{-1}\).

What could we divide the first row by to make its top-left entry \(1\)?

---
---


Yes—I checked the **Session 3.1 video transcript**.

At **00:32:58–00:33:13**, the lecturer puts the identity matrix on the right-hand side. Then, at **00:33:57–00:34:54**, he explains that when Gauss–Jordan turns the left side into the identity, the right side is the inverse.

The lecturer uses \(A\) for the matrix he’s inverting; here we use **\(P\)** because the question asks for \(P^{-1}\):

\[
(P\mid I)\quad\longrightarrow\quad(I\mid P^{-1}).
\]

Our starting table is:

\[
\left(
\begin{array}{ccc|ccc}
-2&-1&-2&1&0&0\\
-1&-1&-1&0&1&0\\
2&2&1&0&0&1
\end{array}
\right).
\]

To make the top-left \(-2\) into \(1\), what could we divide the whole first row by?

---
---


Correct: \(R_1\div(-2)\). The operation applies to all six entries, on both sides of the line.

The first row is:

\[
(-2,\;-1,\;-2\mid1,\;0,\;0).
\]

What does the whole row become after dividing each entry by \(-2\)?

---
---


Correct! After \(R_1\div(-2)\):

\[
\left(
\begin{array}{ccc|ccc}
1&0.5&1&-0.5&0&0\\
-1&-1&-1&0&1&0\\
2&2&1&0&0&1
\end{array}
\right).
\]

Next, we want a zero beneath the first \(1\). What should we **add to row 2** to turn its first entry, \(-1\), into zero?

---
---


Yes: we need to add \(1\) to that first entry. To do that, we add **one whole copy of row 1** to row 2:

\[
R_2\leftarrow R_2+R_1.
\]

\[
(-1,-1,-1\mid0,1,0)
+
(1,0.5,1\mid-0.5,0,0).
\]

What is the new row 2?

---
---


The first three entries and the last two are correct. Check the first entry **after the line**:

\[
0+(-0.5)=\;?
\]

---
---


Correct. So the table is:

\[
\left(
\begin{array}{ccc|ccc}
1&0.5&1&-0.5&0&0\\
0&-0.5&0&-0.5&1&0\\
2&2&1&0&0&1
\end{array}
\right).
\]

Next, make the \(2\) at the start of row 3 into zero. How many copies of row 1 should we **subtract** from row 3?

---
---


Correct: \(R_3\leftarrow R_3-2R_1\).

\[
(2,2,1\mid0,0,1)
-
2(1,0.5,1\mid-0.5,0,0).
\]

What is the new row 3?

---
---


Correct! After \(R_3\leftarrow R_3-2R_1\):

\[
\left(
\begin{array}{ccc|ccc}
1&0.5&1&-0.5&0&0\\
0&-0.5&0&-0.5&1&0\\
0&1&-1&1&0&1
\end{array}
\right).
\]

I’ve added the steps to the worksheet.

Next we want a **1 in row 2, column 2**. What could we divide the whole second row by?

---
---


Correct: \(R_2\div(-0.5)\).

Divide all six entries of row 2:

\[
(0,\;-0.5,\;0\mid-0.5,\;1,\;0)\div(-0.5).
\]

What is the new row?

---
---


Correct. After \(R_2\div(-0.5)\):

\[
\left(
\begin{array}{ccc|ccc}
1&0.5&1&-0.5&0&0\\
0&1&0&1&-2&0\\
0&1&-1&1&0&1
\end{array}
\right).
\]

We need to clear the entries above and below the second \(1\). Starting **below**: what should we subtract from row 3 to turn its second entry into zero?

---
---


Yes: subtract **one copy of row 2** from row 3:

\[
R_3\leftarrow R_3-R_2.
\]

\[
(0,1,-1\mid1,0,1)-(0,1,0\mid1,-2,0).
\]

What is the new row 3?

---
---


Correct. After \(R_3\leftarrow R_3-R_2\):

\[
\left(
\begin{array}{ccc|ccc}
1&0.5&1&-0.5&0&0\\
0&1&0&1&-2&0\\
0&0&-1&0&2&1
\end{array}
\right).
\]

Now clear the \(0.5\) **above** the second pivot. How many copies of row 2 should we subtract from row 1?

---
---


Correct: subtract **half of row 2** from row 1.

\[
R_1\leftarrow R_1-0.5R_2
\]

\[
(1,0.5,1\mid-0.5,0,0)
-
0.5(0,1,0\mid1,-2,0).
\]

What is the new row 1?

---
---


Correct! After \(R_1\leftarrow R_1-0.5R_2\):

\[
\left(
\begin{array}{ccc|ccc}
1&0&1&-1&1&0\\
0&1&0&1&-2&0\\
0&0&-1&0&2&1
\end{array}
\right).
\]

Next, make the third pivot—the \(-1\) in row 3—into \(1\). What should we divide the whole third row by?

---
---


Correct: \(R_3\div(-1)\).

\[
(0,\;0,\;-1\mid0,\;2,\;1)\div(-1)
\]

What is the new row 3?

---
---


Correct. After \(R_3\div(-1)\):

\[
\left(
\begin{array}{ccc|ccc}
1&0&1&-1&1&0\\
0&1&0&1&-2&0\\
0&0&1&0&-2&-1
\end{array}
\right).
\]

We’re nearly there: the left side needs one more zero, above the third pivot.

What should we subtract from row 1 to turn its third entry into zero?

---
---


Yes: subtract **one copy of row 3** from row 1:

\[
R_1\leftarrow R_1-R_3.
\]

\[
(1,0,1\mid-1,1,0)-(0,0,1\mid0,-2,-1).
\]

What is the new row 1?

---
---


The left side is correct: \((1,0,0)\). The first entry on the right is also \(-1\).

Let’s check the next right-side entry:

\[
1-(-2)=\;?
\]

---
---


Correct: \(1-(-2)=3\).

For the last entry:

\[
0-(-1)=\;?
\]

---
---


Correct. The final table is:

\[
\left(
\begin{array}{ccc|ccc}
1&0&0&-1&3&1\\
0&1&0&1&-2&0\\
0&0&1&0&-2&-1
\end{array}
\right).
\]

The left side is now the identity, so the right side is:

\[
P^{-1}=
\begin{pmatrix}
-1&3&1\\
1&-2&0\\
0&-2&-1
\end{pmatrix}.
\]

I’ve added all the annotated operations to the worksheet.

The lecturer’s suggested **check** is to multiply \(P\) by \(P^{-1}\) and see whether the result is the identity. Ready to check it?

---
---


We’ll use the lecture’s **row-by-column** method:

\[
PP^{-1}=
\begin{pmatrix}
-2&-1&-2\\
-1&-1&-1\\
2&2&1
\end{pmatrix}
\begin{pmatrix}
-1&3&1\\
1&-2&0\\
0&-2&-1
\end{pmatrix}.
\]

For the **top-left entry**, multiply the first row by the first column and add:

\[
(-2)(-1)+(-1)(1)+(-2)(0).
\]

What do you get?

---
---


Yes—you’re right. The lecturer recommends putting the **second matrix above and to the right** of the first when multiplying matrices (Session 3.1, **00:08:38–00:12:05**). I should have used that layout.

For our check, it looks like this:

```text
                 P⁻¹
              -1   3   1
               1  -2   0
               0  -2  -1

P   -2 -1 -2   [ ?   ?   ? ]
    -1 -1 -1   [ ?   ?   ? ]
     2  2  1   [ ?   ?   ? ]
```

The answer goes in the gap. For the **top-left answer**, use the first row of \(P\) and first column of \(P^{-1}\):

\[
(-2)(-1)+(-1)(1)+(-2)(0).
\]

What does that give?

---
---


Correct: \(2-1+0=1\).

```text
                 P⁻¹
              -1   3   1
               1  -2   0
               0  -2  -1

P   -2 -1 -2   [ 1   ?   ? ]
    -1 -1 -1   [ ?   ?   ? ]
     2  2  1   [ ?   ?   ? ]
```

Next, use the **same row of \(P\)** with the **second column of \(P^{-1}\)**:

\[
(-2)(3)+(-1)(-2)+(-2)(-2).
\]

What does that give?

---
---


Correct: \(-6+2+4=0\).

```text
                 P⁻¹
              -1   3   1
               1  -2   0
               0  -2  -1

P   -2 -1 -2   [ 1   0   ? ]
    -1 -1 -1   [ ?   ?   ? ]
     2  2  1   [ ?   ?   ? ]
```

For the last entry in the first row, use the **third column of \(P^{-1}\)**:

\[
(-2)(1)+(-1)(0)+(-2)(-1).
\]

What do you get?

---
---


Correct: \(-2+0+2=0\). The first row of the answer is \((1,0,0)\), as expected for the identity.

```text
                 P⁻¹
              -1   3   1
               1  -2   0
               0  -2  -1

P   -2 -1 -2   [ 1   0   0 ]
    -1 -1 -1   [ ?   ?   ? ]
     2  2  1   [ ?   ?   ? ]
```

Now use the **second row of \(P\)** with the **first column of \(P^{-1}\)**:

\[
(-1)(-1)+(-1)(1)+(-1)(0)=\;?
\]

---
---


Correct: \(1-1+0=0\).

```text
                 P⁻¹
              -1   3   1
               1  -2   0
               0  -2  -1

P   -2 -1 -2   [ 1   0   0 ]
    -1 -1 -1   [ 0   ?   ? ]
     2  2  1   [ ?   ?   ? ]
```

Same row of \(P\), **second column** of \(P^{-1}\):

\[
(-1)(3)+(-1)(-2)+(-1)(-2)=\;?
\]

---
---


Correct: \(-3+2+2=1\).

```text
                 P⁻¹
              -1   3   1
               1  -2   0
               0  -2  -1

P   -2 -1 -2   [ 1   0   0 ]
    -1 -1 -1   [ 0   1   ? ]
     2  2  1   [ ?   ?   ? ]
```

Same row of \(P\), **third column** of \(P^{-1}\):

\[
(-1)(1)+(-1)(0)+(-1)(-1)=\;?
\]

---
---


Yes—the result should be the **identity matrix**, so we expect 1s on the diagonal and 0s elsewhere.

That expectation tells us what to look for, but it doesn’t prove the inverse is right: we still need to calculate the remaining entries as a check.

```text
                 P⁻¹
              -1   3   1
               1  -2   0
               0  -2  -1

P   -2 -1 -2   [ 1   0   0 ]
    -1 -1 -1   [ 0   1   ? ]
     2  2  1   [ ?   ?   ? ]
```

To speed up, could you calculate the **four remaining entries** and give me the completed second and third rows?

---
---


Correct. The completed check is:

```text
                 P⁻¹
              -1   3   1
               1  -2   0
               0  -2  -1

P   -2 -1 -2   [ 1   0   0 ]
    -1 -1 -1   [ 0   1   0 ]
     2  2  1   [ 0   0   1 ]
```

That is the identity matrix, so **\(PP^{-1}=I\)**. I’ve recorded the check in the worksheet.

We now have all three matrices for part (b). The answer is written in the lecture’s order, \(A=PDP^{-1}\). Which matrix goes **in the middle**?

---
---


The middle matrix is **\(D\)**, the one containing the eigenvalues. The first two you gave are right: \(2\) and \(4\).

Our third eigenvalue was **\(-4\)**, so:

\[
D=\begin{pmatrix}
2&0&0\\
0&4&0\\
0&0&-4
\end{pmatrix}.
\]

The complete eigendecomposition is:

\[
A=
\underbrace{\begin{pmatrix}-2&-1&-2\\-1&-1&-1\\2&2&1\end{pmatrix}}_{P}
\underbrace{\begin{pmatrix}2&0&0\\0&4&0\\0&0&-4\end{pmatrix}}_{D}
\underbrace{\begin{pmatrix}-1&3&1\\1&-2&0\\0&-2&-1\end{pmatrix}}_{P^{-1}}.
\]

That completes **part (b)**. Ready to look at what part (c) is asking?

---
---


Right—**part (c) should be shorter**. It’s worth 5 marks, compared with 15 each for (a) and (b).

We’ll use the lecture’s rule for powers of an eigendecomposition: \(A^k=PD^kP^{-1}\). Since \(D\) is diagonal, its powers are quick to calculate. We then have matrix multiplication to do, but **no more Gauss–Jordan**.

We haven’t worked through the arithmetic yet, so I can’t promise an exact time.

---
---


No more Gauss–Jordan! We’ll use the lecture’s shortcut for powers:

\[
A^k=PD^kP^{-1}.
\]

Part (c) asks for \(A^5+3A^3\), so we can write:

\[
A^5+3A^3=P(D^5+3D^3)P^{-1}.
\]

The useful part is that \(D\) is diagonal:

\[
D=\begin{pmatrix}
2&0&0\\
0&4&0\\
0&0&-4
\end{pmatrix}.
\]

To calculate \(D^5+3D^3\), we do the calculation on each diagonal entry. Starting with **2**:

\[
2^5+3(2^3)=\;?
\]

---
---


Correct: \(32+3(8)=56\).

Now the second diagonal entry, **4**:

\[
4^5+3(4^3)=\;?
\]

---
---


Correct: \(1024+3(64)=1216\).

Last, the third diagonal entry is **\(-4\)**:

\[
(-4)^5+3((-4)^3)=\;?
\]

---
---


Correct. Both powers are odd, so both terms are negative:

\[
(-4)^5+3((-4)^3)=-1024-192=-1216.
\]

That gives:

\[
D^5+3D^3=
\begin{pmatrix}
56&0&0\\
0&1216&0\\
0&0&-1216
\end{pmatrix}.
\]

Now we need \(P(D^5+3D^3)P^{-1}\). We’ll multiply the first two matrices, then multiply that result by \(P^{-1}\), using the lecture’s layout.

Ready for the first multiplication?

---
---


Here’s the lecture’s layout for \(P(D^5+3D^3)\):

```text
                    D⁵ + 3D³
                  56     0      0
                   0  1216      0
                   0     0  -1216

P   -2  -1  -2   [ ?     ?      ? ]
    -1  -1  -1   [ ?     ?      ? ]
     2   2   1   [ ?     ?      ? ]
```

Calculate the **first row** of the answer using the first row of \(P\) against each column above. What three entries do you get?

---
---


The first entry, \(-112\), is correct. The zeros in the diagonal matrix don’t make the other two answers zero: each of those columns has one non-zero entry.

For the **second entry**, use the first row of \(P\) and the second column:

\[
(-2)(0)+(-1)(1216)+(-2)(0)=\;?
\]

---
---


Correct. For the **third entry**, use the same row and the third column:

\[
(-2)(0)+(-1)(0)+(-2)(-1216)=\;?
\]

---
---


Correct: \(-2\times(-1216)=2432\). The first row of \(P(D^5+3D^3)\) is:

\[
(-112,\;-1216,\;2432).
\]

Now use the **second row of \(P\)**, which is \((-1,-1,-1)\). With the second column:

\[
(-1)(0)+(-1)(1216)+(-1)(0)=\;?
\]

---
---


Correct.

For the second row, you can give me all three entries—or notice that this row of \(P\) is \((-1,-1,-1)\), so each entry is just the **negative** of the corresponding non-zero diagonal value.

---
---


The first two are right: \(-56\) and \(-1216\).

Check the third one. Column 3 has \(-1216\) in its bottom row, and the bottom entry of \(P\)'s second row is \(-1\):

\[
(-1)(-1216)=\;?
\]

---
---


Correct. The second row is \((-56,\;-1216,\;1216)\).

Now the **third row of \(P\)**, which is \((2,2,1)\). For each entry, you only need to multiply the matching diagonal value, because every other entry in the column is zero.

Give me all three entries.

---
---


The first two are right: \(112\) and \(2432\).

For the third, the bottom diagonal entry is **\(-1216\)**, and the matching entry of \(P\)'s third row is \(1\):

\[
1\times(-1216)=\;?
\]

---
---


Correct. The first multiplication gives:

\[
P(D^5+3D^3)=
\begin{pmatrix}
-112&-1216&2432\\
-56&-1216&1216\\
112&2432&-1216
\end{pmatrix}.
\]

Now we multiply by \(P^{-1}\) on the right, again with the lecture’s layout:

```text
                 P⁻¹
              -1   3   1
               1  -2   0
               0  -2  -1

M -112 -1216  2432   [ ?   ?   ? ]
   -56 -1216  1216   [ ?   ?   ? ]
   112  2432 -1216   [ ?   ?   ? ]
```

To speed up, give me the **whole answer matrix**: calculate each entry as one row of \(M\) against one column of \(P^{-1}\).

---
---


It is only arithmetic now—27 small multiplications, with no new maths. So we can split it.

Do you want to do **one row at a time** (three short rounds), or shall I give the final matrix while you check any two of its entries?

---
---


Row 1 of \(M\) is \((-112,\;-1216,\;2432)\). Use it with the first column of \(P^{-1}\):

\[
(-112)(-1)+(-1216)(1)+(2432)(0).
\]

The third product vanishes. What does that give?

---
---


Correct: \(112-1216=-1104\).

Now the second column of \(P^{-1}\), which is \((3,-2,-2)\):

\[
(-112)(3)+(-1216)(-2)+(2432)(-2).
\]

What does that give?

---
---


Correct: \(-336+2432-4864=-2768\).

Third column of \(P^{-1}\) is \((1,\;0,\;-1)\):

\[
(-112)(1)+(-1216)(0)+(2432)(-1).
\]

What do you get?

---
---


Correct. The first row of the answer is \((-1104,\;-2768,\;-2544)\).

Now row 2 of \(M\) is \((-56,\;-1216,\;1216)\). With the first column of \(P^{-1}=(-1,1,0)\):

\[
(-56)(-1)+(-1216)(1)+(1216)(0).
\]

What does that give?

---
---


Correct: \(56-1216=-1160\).

Second column, \((3,-2,-2)\):

\[
(-56)(3)+(-1216)(-2)+(1216)(-2).
\]

Work out the three products, then add them. What do you get?

---
---


Correct: the last two products cancel: \(-168+2432-2432=-168\).

Third column, \((1,0,-1)\):

\[
(-56)(1)+(-1216)(0)+(1216)(-1).
\]

What do you get?

---
---


Correct. The second row of the answer is \((-1160,\;-168,\;-1272)\).

Last row: \(M\)'s third row is \((112,\;2432,\;-1216)\). With the first column \((-1,1,0)\):

\[
(112)(-1)+(2432)(1)+(-1216)(0).
\]

What does that give?

---
---


Correct: \(-112+2432=2320\).

Second column, \((3,-2,-2)\):

\[
(112)(3)+(2432)(-2)+(-1216)(-2).
\]

What do you get?

---
---


Correct: \(336-4864+2432=-2096\).

Third column, \((1,0,-1)\):

\[
(112)(1)+(2432)(0)+(-1216)(-1).
\]

What do you get?

---
---


Here is the complete answer for part (c):

\[
A^5+3A^3=
\begin{pmatrix}
-1104&-2768&-2544\\
-1160&-168&-1272\\
2320&-2096&1328
\end{pmatrix}
\]

**How we got there:**

1. From part (b), \(A=PDP^{-1}\), so \(A^k=PD^kP^{-1}\).
2. That makes \(A^5+3A^3=P(D^5+3D^3)P^{-1}\), and the powers of \(D\) are just the powers of its diagonal entries: \(56\), \(1216\), \(-1216\).
3. Multiply by \(P\), then by \(P^{-1}\).

I checked all of this in Python, and it matches a direct calculation of \(A^5+3A^3\).

The worksheet now records Task 2(a)–(c), including every annotated row operation.

Two things are still open:
- Write your own explanation of the **approach** for (a) and (c), since the paper asks for it.
- The paper still has **Task 3 (SVD)** and **Task 4 (Boolean logic)**.

The notes are committed locally (`484eb70`) but not pushed. The unrelated changes in your working tree are untouched.

---
---


Saved and pushed (`484eb70`, then `f634068` for the session rating).

**Where we stopped:**
- Task 1 ✅ (last session)
- Task 2(a), (b), (c) ✅ today
- Task 3 (SVD) and Task 4 (Boolean logic) still to do
- Your own written explanations for (a) and (c) are still owed

Next session picks up at Task 3, starting from the SVD lecture.

I added a session rating table to the module's progress file; that's a new section there, so delete it if you'd rather not track ratings for maths.

Nothing else in your working tree was touched: `config/course.md`, the Battleships worksheet, `.obsidian/`, the `Sec 2_*` transcripts and the untracked probability notes remain uncommitted.

---
---


Noted and pushed (`4fba14b`). The progress file now says: for Tasks 3 and 4, skip the difficult parts; do only the straightforward ones.

Next session starts at Task 3 (SVD), with that rule in place.

---
---
