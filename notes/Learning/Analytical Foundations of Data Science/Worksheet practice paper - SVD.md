---
topic: Practice paper — singular value decomposition
lecture: "3.1, 3.3"
---
# Worksheet practice paper — SVD

## Task 3

$$A=\begin{pmatrix}0&-1\\1&0\\0&3\end{pmatrix}$$

$$\mathbf u_1=\begin{pmatrix}0\\1\\0\end{pmatrix},\quad \mathbf v_1=\begin{pmatrix}1\\0\end{pmatrix},\quad \mathbf u_2=\begin{pmatrix}-1/\sqrt{10}\\0\\3/\sqrt{10}\end{pmatrix},\quad \mathbf v_2=\begin{pmatrix}0\\1\end{pmatrix}$$

**(a)** Compute the singular values $\sigma_1$ for $\mathbf u_1,\mathbf v_1$ and $\sigma_2$ for $\mathbf u_2,\mathbf v_2$. Do not round these values! (6 marks)

**(b)** Write down the compact singular value decomposition (SVD) for $A$ and explain how you constructed it. (9 marks)

**(c)** Not attempting, as requested.

## Part (a) — lecture method

Definition (3.3, 00:02:11–00:03:46): $A\mathbf v=\sigma\mathbf u$. The paper gives $\mathbf u$ and $\mathbf v$, so we find $\sigma$ directly.

**Pair 1** (done by hand, checked):

$$A\mathbf v_1=\begin{pmatrix}0&-1\\1&0\\0&3\end{pmatrix}\begin{pmatrix}1\\0\end{pmatrix}=\begin{pmatrix}0\\1\\0\end{pmatrix}=1\cdot\mathbf u_1\quad\Rightarrow\quad \sigma_1=1$$

**Pair 2** ($A\mathbf v_2$ done by hand, checked):

$$A\mathbf v_2=\begin{pmatrix}0&-1\\1&0\\0&3\end{pmatrix}\begin{pmatrix}0\\1\end{pmatrix}=\begin{pmatrix}-1\\0\\3\end{pmatrix}=\sigma_2\begin{pmatrix}-1/\sqrt{10}\\0\\3/\sqrt{10}\end{pmatrix}\quad\Rightarrow\quad \sigma_2=\sqrt{10}$$

(Side check, not needed for the answer: $A^TA=\begin{pmatrix}1&0\\0&10\end{pmatrix}$.)

## Part (b) — compact SVD

**$U$:** columns are $\mathbf u_1$ and $\mathbf u_2$, left to right.

$$U=\begin{pmatrix}0&-1/\sqrt{10}\\1&0\\0&3/\sqrt{10}\end{pmatrix}$$

**$\Sigma$:** singular values on the diagonal, zeros elsewhere (3.3, 00:09:33–00:09:39; compact form 00:13:43).

$$\Sigma=\begin{pmatrix}1&0\\0&\sqrt{10}\end{pmatrix}$$

## Next

Same check for $\mathbf v_2$, then square-root the eigenvalues for $\sigma_1,\sigma_2$.


There were two causes. Only the first is a rendering problem.

1. **The file itself.** I never replaced the LaTeX `array` table after saying I would. That was my miss.
2. **The linked note.** `link_md` appends my chat replies to the worksheet, so every message I sent was pasted into the file, including the `array` blocks. Those blocks are what looked garbled in your view. Why the `array` blocks look garbled in Obsidian, I haven't checked.

I've fixed both. The worksheet now has the plain table, and I trimmed the pasted chat replies off the end of the file. The note will keep collecting my replies, so I'll stay with plain Markdown tables from here on.

Current state, as in the worksheet:

| | column 1 of A: (0, 1, 0) | column 2 of A: (-1, 0, 3) |
|---|---|---|
| **row 1 of Aᵀ: (0, 1, 0)** | ? | ? |
| **row 2 of Aᵀ: (-1, 0, 3)** | ? | ? |

The route question from earlier is still open: do you want the Gram matrix route (lecture 3.3, 00:05:22, where the recording skips the eigenvalue step) or the Aᵥᵢ = σᵢuᵢ route (00:11:10)?

---
---


It depends on the route.

- **Gram matrix route** (lecture 3.3, 00:05:22): yes. You need \(A^T\) to build \(A^TA\).
- **\(A\mathbf v_i=\sigma_i\mathbf u_i\) route** (00:11:10): no. Part (a) only needs \(A\) times each \(\mathbf v\), which we've already done.

Part (b) needs one transpose either way. The compact SVD is \(A=U\Sigma V^T\) (00:09:01–00:09:39), so you transpose \(V\). Here \(V=(\mathbf v_1\ \mathbf v_2)\) is the identity matrix, so that step is trivial.

We skip (c), which is where \(A^T\mathbf x\) comes in.

I'd suggest the \(A\mathbf v_i=\sigma_i\mathbf u_i\) route, since it needs no transposing and no eigenvalues, which the recording skips. Do you want that route?

---
---


Partly. The recording gives the idea but no worked example of this exact task.

- **Taught:** the definition \(A\mathbf v=\sigma\mathbf u\) (00:02:11–00:03:46). He also derives \(AV=U\Sigma\), column by column: "the i-th column of V is equal to the i-th column of U times some scaling factor, which is the singular value" (00:11:10–00:11:36).
- **Not taught:** a step-by-step example that takes a given \(\mathbf u\) and \(\mathbf v\) and finds \(\sigma\) from them. Applying the definition that way is my inference. It follows directly from what he says, but he never works it through.
- **The only computing method he states** is the Gram matrix route: square roots of the eigenvalues of \(A^TA\) (00:05:22–00:05:57). He skips the eigenvalue step (00:05:40).

So if you want only what's demonstrated, use the Gram matrix route and take the eigenvalues from the eigenvectors lecture. If you want the shortest route, use the definition route, knowing that is my inference.

Which do you want?

---
---


Worksheet updated with the plan. Step 1, the top-left cell of the table:

| | column 1 of A: (0, 1, 0) | column 2 of A: (-1, 0, 3) |
|---|---|---|
| **row 1 of Aᵀ: (0, 1, 0)** | ? | ? |
| **row 2 of Aᵀ: (-1, 0, 3)** | ? | ? |

What is \(0(0)+1(1)+0(0)\)?

---
---


In lecture 3.1 (00:08:38–00:12:05) he says to do it on pen and paper. The first matrix goes on the **left**, the second matrix goes **above and to the right**, and the answer goes in the gap between them. Here the first matrix is \(A^T\) and the second is \(A\):

```
                 A
              col1  col2
               0    -1
               1     0
               0     3
         ┌──────────────
    0  1  0 │  ?     ?
A^T          │
   -1  0  3 │  ?     ?
```

**To fill a cell** (00:09:55–00:12:02): take the row of \(A^T\) on that line and the column of \(A\) above that cell. Multiply the pairs and add them up. He moves along a row first, then down to the next row.

The answer is 2×2 because it takes the height of \(A^T\) (2 rows) and the width of \(A\) (2 columns), the "inherits" point at 00:09:14–00:09:35.

Top-left cell: row \((0,1,0)\) against column \((0,1,0)\):

\[
0(0)+1(1)+0(0)=\ ?
\]

What does that give?

---
---


Noted in `AGENTS.md` as part of the standing orders. For matrix products, I'll use the lecture's pen-and-paper layout as a code block, with the first matrix on the left, the second above, and the answer in the gap. The same layout is now in the worksheet. The `AGENTS.md` change isn't committed yet.

Go ahead with the hand calculation. Send me the four entries of \(A^TA\) when you're done, with `/sd` or typed here. I'll check them before we go on to step 2.

---
---


I've widened the standing order in `AGENTS.md`. It now covers any pencil-and-paper method the lectures show, not just matrix products. Examples are the matrix-product layout, Gauss-Jordan row operations, the \((A\mid I)\) inverse setup and truth tables. I'll reproduce each in the lecture's layout, as a code block where a table won't work, and leave the working to you.

That change isn't committed yet either.

Whenever you're ready, send me your four entries of \(A^TA\).

---
---


Committed and pushed as `2a727da`, with only `AGENTS.md` in it. I committed and pushed together because you asked for that earlier. If you only wanted the commit, say so.

Send me your four entries of \(A^TA\) when you've done them by hand.

---
---


Yes, all four entries are right:

\[
A^TA=\begin{pmatrix}1&0\\0&10\end{pmatrix}
\]

I checked this against a Python calculation earlier.

Step 2 is next. Lecture 2.3 and 3.3 (00:00:45–00:01:08) say \(\mathbf x\) is an eigenvector of \(M\) if multiplying \(M\) by \(\mathbf x\) gives \(\mathbf x\) scaled by a number \(\lambda\), the eigenvalue. Take \(M=A^TA\) and the paper's \(\mathbf v_1\):

\[
\begin{pmatrix}1&0\\0&10\end{pmatrix}
\begin{pmatrix}1\\0\end{pmatrix}=\ ?
\]

Work it out by hand. What vector do you get?

---
---


I've updated the worksheet. It now has:

- the filled-in layout, with the result \(A^TA=\begin{pmatrix}1&0\\0&10\end{pmatrix}\) marked as done by hand and checked
- Step 2, the eigenvector check for \(\mathbf v_1\), with the multiplication left blank for you
- an updated "Next" line

The linked note keeps pasting my chat replies below the real content. Those pasted replies still make the file untidy, and the empty `?` is the only part meant for you to fill in. I can strip them again at the end of the session if you like.

Your turn on the Step 2 multiplication:

\[
\begin{pmatrix}1&0\\0&10\end{pmatrix}
\begin{pmatrix}1\\0\end{pmatrix}=\ ?
\]

---
---


Nearly. Your first product, \(1\times1\), is right. The second one is where it slips: \(\mathbf v_1=\begin{pmatrix}1\\0\end{pmatrix}\), so its second entry is **0**, not 1.

For the first entry, take row 1 of the matrix \((1,\ 0)\) against the vector \((1,\ 0)\):

\[
1(1)+0(0)
\]

Do that, then row 2, \((0,\ 10)\), against \((1,\ 0)\) for the second entry. What vector do you get?

---
---


Yes. Row 1 gives \(1(1)+0(0)=1\), and row 2 gives \(0(1)+10(0)=0\):

\[
\begin{pmatrix}1&0\\0&10\end{pmatrix}\begin{pmatrix}1\\0\end{pmatrix}=\begin{pmatrix}1\\0\end{pmatrix}
\]

The result is \(\mathbf v_1\) multiplied by some number. What number is it? That number is the eigenvalue \(\lambda\).

---
---


No, not strictly. It's my workaround, and I should have said so more plainly.

- **Gram route:** the lecture says to take the eigenvalues of \(A^TA\) (3.3, 00:05:22) but doesn't teach finding them (2.3, 00:17:12–00:18:04). The eigenvector check is my way to get them from the paper's \(\mathbf v\)'s, so it's not in the lecture.
- **Definition route:** \(A\mathbf v_i=\sigma_i\mathbf u_i\) (3.3, 00:02:11–00:03:46) needs no eigenvalues and no \(A^TA\). We did the \(A\mathbf v\) products earlier, and the \(\sigma\) comes from comparing with \(\mathbf u\). Its worked-example gap is that the lecture never does a numeric example this way.

Both routes give \(\sigma_1=1\) and \(\sigma_2=\sqrt{10}\). I haven't checked what the mark scheme expects. Which route do you want to write down in the exam answer?

---
---


I'm sorry. I added the detour, then asked you to choose between routes, when you'd already told me to use only what the question needs. I've added that as standing order 7 in `AGENTS.md` (not committed yet).

The question hands us \(\mathbf u\) and \(\mathbf v\) and asks for \(\sigma\). The lecture's definition covers exactly that: \(A\mathbf v=\sigma\mathbf u\) (3.3, 00:02:11–00:03:46). We're dropping \(A^TA\) and the eigenvector check.

**\(\sigma_1\)** is done: \(A\mathbf v_1=\begin{pmatrix}0\\1\\0\end{pmatrix}=1\cdot\mathbf u_1\), so \(\sigma_1=1\).

**\(\sigma_2\)** is next. You found \(A\mathbf v_2=\begin{pmatrix}-1\\0\\3\end{pmatrix}\), and it must equal \(\sigma_2\mathbf u_2\) with \(\mathbf u_2=\begin{pmatrix}-1/\sqrt{10}\\0\\3/\sqrt{10}\end{pmatrix}\). Look at the first entry only:

\[
\sigma_2\times\left(-\tfrac{1}{\sqrt{10}}\right)=-1
\]

What is \(\left(\tfrac{1}{\sqrt{10}}\right)\times\sqrt{10}\)?

---
---


Yes. Everything you did earlier was correct and we're using it:

- \(A\mathbf v_1=\begin{pmatrix}0\\1\\0\end{pmatrix}\), so \(\sigma_1=1\).
- \(A\mathbf v_2=\begin{pmatrix}-1\\0\\3\end{pmatrix}\), which we need for \(\sigma_2\).

The \(A^TA\) table and the eigenvector check were also correct, but we don't need them to answer (a). Only the extra detour was wasted, none of your maths.

Back to \(\sigma_2\): what is \(\left(\tfrac{1}{\sqrt{10}}\right)\times\sqrt{10}\)?

---
---


I'm sorry, that was my detour wiping out your work. You don't need it back, because it isn't part of the answer.

I've put everything you did that we do need into the worksheet, so it's all in one place:

- \(A\mathbf v_1=\begin{pmatrix}0\\1\\0\end{pmatrix}\), so \(\sigma_1=1\)
- \(A\mathbf v_2=\begin{pmatrix}-1\\0\\3\end{pmatrix}\), with \(\sigma_2\) left as `?`

You can copy those back onto paper. The \(A^TA\) result is there too, as a side note.

Whenever you're ready: what is \(\left(\tfrac{1}{\sqrt{10}}\right)\times\sqrt{10}\)?

---
---


That's recoverable, because you'd already done the maths. Here is the working for \(\sigma_1\), as it's saved in the worksheet. Copy it back, or redo it by hand if you'd rather:

\[
A\mathbf v_1=
\begin{pmatrix}0&-1\\1&0\\0&3\end{pmatrix}
\begin{pmatrix}1\\0\end{pmatrix}
=
\begin{pmatrix}0(1)+(-1)(0)\\1(1)+0(0)\\0(1)+3(0)\end{pmatrix}
=
\begin{pmatrix}0\\1\\0\end{pmatrix}
\]

\[
A\mathbf v_1=\sigma_1\mathbf u_1
\;\Rightarrow\;
\begin{pmatrix}0\\1\\0\end{pmatrix}=\sigma_1\begin{pmatrix}0\\1\\0\end{pmatrix}
\;\Rightarrow\;
\sigma_1=1
\]

The reason to write \(A\mathbf v=\sigma\mathbf u\) first is that it's the lecture's definition (3.3, 00:02:11–00:03:46), so the marker can see where the method comes from.

Tell me when you've got it back on paper, and then we'll do \(\sigma_2\).

---
---


Good. Here's \(\sigma_2\). From earlier you have:

\[
A\mathbf v_2=\begin{pmatrix}-1\\0\\3\end{pmatrix}
\qquad
\mathbf u_2=\begin{pmatrix}-1/\sqrt{10}\\0\\3/\sqrt{10}\end{pmatrix}
\]

The definition says \(A\mathbf v_2=\sigma_2\mathbf u_2\). Looking at the first entry only:

\[
-1=\sigma_2\times\left(-\tfrac{1}{\sqrt{10}}\right)
\]

First, a smaller question: what is \(\tfrac{1}{\sqrt{10}}\times\sqrt{10}\)?

---
---


Not quite. Check the sign: \(\tfrac{1}{\sqrt{10}}\) is positive, so \(\tfrac{1}{\sqrt{10}}\times\sqrt{10}\) is positive.

I think the minus sign from \(-\tfrac{1}{\sqrt{10}}\) slipped in. The \(\sqrt{10}\) cancels with the \(\tfrac{1}{\sqrt{10}}\), leaving a single number. What is it?

---
---


Correct, \(\tfrac{1}{\sqrt{10}}\times\sqrt{10}=1\).

So the \(\sqrt{10}\) cancels the \(\tfrac{1}{\sqrt{10}}\). Now back to the first entry:

\[
-1=\sigma_2\times\left(-\tfrac{1}{\sqrt{10}}\right)
\]

What number do you multiply \(-\tfrac{1}{\sqrt{10}}\) by to get \(-1\)?

---
---


Yes, \(\sigma_2=\sqrt{10}\). Check it on the last entry: \(\sqrt{10}\times\tfrac{3}{\sqrt{10}}=3\), which matches \(A\mathbf v_2\).

So part (a) is done: \(\sigma_1=1\) and \(\sigma_2=\sqrt{10}\), both from \(A\mathbf v=\sigma\mathbf u\) (3.3, 00:02:11–00:03:46).

Part (b) is next: the compact SVD \(A=U\Sigma V^T\). Before you start, can you tell me what the paper's \(\mathbf u\)s and \(\mathbf v\)s make \(U\) and \(V\), and what goes on the diagonal of \(\Sigma\)?

---
---


The step was basic algebra on the definition, and the lectures don't show this exact step.

1. The definition (3.3, 00:02:11–00:03:46) says \(A\mathbf v_2=\sigma_2\mathbf u_2\).
2. We found \(A\mathbf v_2=\begin{pmatrix}-1\\0\\3\end{pmatrix}\) (the same multiplication as \(A\mathbf v_1\)).
3. Comparing the first entries gives \(-1=\sigma_2\times\left(-\tfrac{1}{\sqrt{10}}\right)\).
4. To get \(\sigma_2\) alone, divide both sides by \(-\tfrac{1}{\sqrt{10}}\):

\[
\sigma_2=\frac{-1}{-1/\sqrt{10}}=\sqrt{10}
\]

Dividing both sides by the same number keeps the equation balanced. That is the rule you already use for equations. The lecture does use "multiply both sides" for matrix equations (3.1, 00:18:55–00:19:57), but I can't point to a lecture example of dividing this way. Mark it as your own algebra in the paper.

The other entries confirm it. The third entry gives \(\sqrt{10}\times\tfrac{3}{\sqrt{10}}=3\), which matches.

---
---


Yes, the image matches what we've been using:

- \(\mathbf u_2=\begin{pmatrix}-1/\sqrt{10}\\0\\3/\sqrt{10}\end{pmatrix}\)
- \(\mathbf v_2=\begin{pmatrix}0\\1\end{pmatrix}\)

So \(\sigma_2=\sqrt{10}\) still stands, and part (a) is complete.

For part (b), the paper's pairs are \((\mathbf u_1,\mathbf v_1)\) and \((\mathbf u_2,\mathbf v_2)\). The first building block is \(U\), which has the left singular vectors as its columns, in the same order as \(\sigma_1\) and \(\sigma_2\). Using \(\mathbf u_1\) and \(\mathbf u_2\), what does the \(3\times2\) matrix \(U\) look like?

---
---


I can't read the signs reliably from the image at this size, so I'll go by the numbers. Your statement that the whole vector is negative doesn't fit with \(A\mathbf v_2=\begin{pmatrix}-1\\0\\3\end{pmatrix}\):

- Entry 1: \(\sigma_2\times\left(\text{entry 1 of }\mathbf u_2\right)=-1\)
- Entry 3: \(\sigma_2\times\left(\text{entry 3 of }\mathbf u_2\right)=3\)

If all of \(\mathbf u_2\) were negated, entry 1 would give \(\sigma_2=\sqrt{10}\) and entry 3 would give \(\sigma_2=-\sqrt{10}\). The two can't both hold. The paper's pair works only if the first entry is \(-\tfrac{1}{\sqrt{10}}\) and the third is \(+\tfrac{3}{\sqrt{10}}\), which is what we used.

Could you check the third entry of \(\mathbf u_2\) on the paper and tell me its sign?

---
---


I'll stop trying to read the sign from the image. The numbers settle it.

- \(A\mathbf v_2=\begin{pmatrix}-1\\0\\3\end{pmatrix}\) is fixed, because \(\mathbf v_2=\begin{pmatrix}0\\1\end{pmatrix}\) is given.
- The lecture defines singular values as square roots (3.3, 00:05:22–00:05:57), so \(\sigma_2\) is positive.

With \(\sigma_2>0\), the first entry of \(\mathbf u_2\) must be negative and the third positive: \(\sigma_2\times\left(-\tfrac{1}{\sqrt{10}}\right)=-1\) and \(\sigma_2\times\tfrac{3}{\sqrt{10}}=3\). So \(\mathbf u_2=\begin{pmatrix}-1/\sqrt{10}\\0\\3/\sqrt{10}\end{pmatrix}\), which is what we've been using. If your copy shows something else, the paper's \(\mathbf u_2\) and the \(A\mathbf v_2\) check can't both be right, so tell me which entry you think is different.

---
---


That matches what we've been using: \(\mathbf u_2=\begin{pmatrix}-1/\sqrt{10}\\0\\3/\sqrt{10}\end{pmatrix}\), with the minus on the top entry only. So \(\sigma_2=\sqrt{10}\) stands and part (a) is complete.

Part (b) starts with \(U\). Its columns are the left singular vectors \(\mathbf u_1\) and \(\mathbf u_2\), in that order. Write \(U\) as a \(3\times2\) matrix. What is its first column, and what is its second?

---
---


We do need it. \(\mathbf u_2\) is a whole column of \(U\), so both its entries go in, including \(3/\sqrt{10}\).

For \(\sigma_2\), we only needed the first entry to find the number. The full vector is still used in \(U\). In the worksheet, that's the part (b) step.

So, what are the two columns of \(U\)? Start with \(\mathbf u_1\), then \(\mathbf u_2\).

---
---


No, for part (a) we don't need the \(3/\sqrt{10}\) entry. We used only the first entry to get \(\sigma_2=\sqrt{10}\). The third entry was just a check that the answer is consistent.

---
---


Here is the working, step by step:

**Step 1: the definition** (3.3, 00:02:11–00:03:46)

\[
A\mathbf v_2=\sigma_2\mathbf u_2
\]

**Step 2: multiply \(A\) by \(\mathbf v_2\)** (the same row-times-column method as for \(A\mathbf v_1\))

\[
A\mathbf v_2=\begin{pmatrix}0&-1\\1&0\\0&3\end{pmatrix}\begin{pmatrix}0\\1\end{pmatrix}=\begin{pmatrix}-1\\0\\3\end{pmatrix}
\]

**Step 3: compare the first entries**

\[
-1=\sigma_2\times\left(-\tfrac{1}{\sqrt{10}}\right)
\]

**Step 4: divide both sides by \(-\tfrac{1}{\sqrt{10}}\)** (my algebra, not a worked lecture example)

\[
\sigma_2=\frac{-1}{-1/\sqrt{10}}
\]

Dividing by \(-\tfrac{1}{\sqrt{10}}\) is the same as multiplying by \(-\sqrt{10}\):

\[
\sigma_2=(-1)\times(-\sqrt{10})=\sqrt{10}
\]

**Step 5: check** (optional, not needed for the answer): the third entry gives \(\sqrt{10}\times\tfrac{3}{\sqrt{10}}=3\), which matches \(A\mathbf v_2\).

So \(\sigma_2=\sqrt{10}\).

Next is part (b): what are the two columns of \(U\)?

---
---


Yes, the columns are \(\mathbf u_1\) and \(\mathbf u_2\). Now write them out with their entries. Here is the layout:

```
          col 1       col 2
          (u1)        (u2)
  row 1    ?           ?
  row 2    ?           ?
  row 3    ?           ?
```

What goes in row 1 of \(U\)?

---
---


The rows are the entries of the vectors, read top to bottom. \(\mathbf u_1\) and \(\mathbf u_2\) each have three entries, so \(U\) has three rows and two columns.

Row 1 takes the top entry from each column:

- Column 1, \(\mathbf u_1=\begin{pmatrix}0\\1\\0\end{pmatrix}\): its top entry is ?
- Column 2, \(\mathbf u_2=\begin{pmatrix}-1/\sqrt{10}\\0\\3/\sqrt{10}\end{pmatrix}\): its top entry is ?

What is the top entry of \(\mathbf u_1\)?

---
---


No multiplication is needed. You're building \(U\) by writing the two vectors side by side, one per column. The rows are just the positions top to bottom in the vector.

```
              column 1      column 2
              (u1)          (u2)
  row 1          ?             ?      top entry of each vector
  row 2          ?             ?      middle entry of each vector
  row 3          ?             ?      bottom entry of each vector
```

Column 1 is \(\mathbf u_1=\begin{pmatrix}0\\1\\0\end{pmatrix}\). Its top entry is 0, so that goes in row 1, column 1.

What goes in row 2, column 1?

---
---


Column 1 is \(\mathbf u_1=\begin{pmatrix}0\\1\\0\end{pmatrix}\), and column 2 is \(\mathbf u_2=\begin{pmatrix}-1/\sqrt{10}\\0\\3/\sqrt{10}\end{pmatrix}\). Each vector is a list of three numbers, top to bottom.

So row 2 is the middle number of each vector. Column 1's middle number is 1. What is column 2's middle number?

---
---


Row 1 is the top numbers of the two vectors, row 2 is the middle numbers, and row 3 is the bottom numbers. Here is \(U\):

\[
U=\begin{pmatrix}
0 & -1/\sqrt{10}\\
1 & 0\\
0 & 3/\sqrt{10}
\end{pmatrix}
\]

Row 1: \(0\) and \(-1/\sqrt{10}\). Row 2: \(1\) and \(0\). Row 3: \(0\) and \(3/\sqrt{10}\).

I'll put \(U\) in the worksheet. Then the next step is \(\Sigma\), the diagonal matrix of singular values. Its diagonal entries are \(\sigma_1\) and \(\sigma_2\), which we already have.

---
---


I should have said "U is made of u₁ and u₂ as columns" in plain words. Instead I kept asking about rows, which made it harder. I'm sorry.

I've added \(U\) to the worksheet under Part (b):

\[
U=\begin{pmatrix}0&-1/\sqrt{10}\\1&0\\0&3/\sqrt{10}\end{pmatrix}
\]

Next is \(\Sigma\). Its diagonal entries are \(\sigma_1\) and \(\sigma_2\), which we already have, so no new working is needed.

---
---


Starting from the top.

**Question (b):** write down the compact SVD of \(A\) and explain how you built it.

**The formula** (3.3, 00:09:01–00:09:39):

\[
A=U\,\Sigma\,V^T
\]

Three pieces make up the formula:

1. **\(U\)**: the \(\mathbf u\) vectors, placed side by side as columns.
2. **\(\Sigma\)**: a grid of numbers with the singular values \(\sigma_1\) and \(\sigma_2\) on its diagonal, and zeros everywhere else.
3. **\(V^T\)**: the \(\mathbf v\) vectors, placed side by side as rows.

We've already built \(U\). Which of the three pieces are still left to build?

---
---


\(U\) is the two \(\mathbf u\) vectors side by side, which we've already written:

\[
U=\begin{pmatrix}0&-1/\sqrt{10}\\1&0\\0&3/\sqrt{10}\end{pmatrix}
\]

The two pieces left are \(\Sigma\) and \(V^T\). We'll do \(\Sigma\) first. Its diagonal holds the singular values we found in part (a): \(\sigma_1=1\) and \(\sigma_2=\sqrt{10}\).

What goes in the top-left corner of \(\Sigma\), where the diagonal starts?

---
---


Correct: \(\sigma_1=1\) goes in the top-left corner.

The next diagonal position is the second row, second column, so what goes there?

---
---


Correct: \(\sigma_2=\sqrt{10}\) goes in the second diagonal spot.

The rest of \(\Sigma\) is zeros. The lecture's \(\Sigma\) is the same size as \(A\), which is \(3\times2\) (3.3, 00:09:33). The compact form drops the zero rows, because the paper only gives two singular values (3.3, 00:13:43). So the compact \(\Sigma\) is \(2\times2\).

Write \(\Sigma\) with \(\sigma_1\) and \(\sigma_2\) on its diagonal and zeros elsewhere. What is the full \(\Sigma\)?

---
---


Added to the worksheet.

Last piece: \(V^T\). Its rows are the \(\mathbf v\) vectors, in order. We have \(\mathbf v_1=\begin{pmatrix}1\\0\end{pmatrix}\) and \(\mathbf v_2=\begin{pmatrix}0\\1\end{pmatrix}\).

What is row 1 of \(V^T\)?

---
---


No, we didn't calculate \(\Sigma\) with a separate method. We placed the singular values from part (a) on the diagonal. The lecture defines \(\Sigma\) that way: its diagonal holds the singular values (3.3, 00:09:33–00:09:39). The zeros come from the definition of a rectangular diagonal matrix (00:10:09–00:10:19).

The step that does need care is part (a) itself. We found \(\sigma\) from \(A\mathbf v=\sigma\mathbf u\), which the lecture states (00:02:11–00:03:46). The lecture doesn't show that step with numbers, so that part is an application, not a worked example.

Next is \(V^T\). What is row 1?

---
---


The lecture's rule is: "the first column becomes the first row and the first row becomes the first column" (3.1, 00:03:35). Each entry \(a_{ij}\) moves to position \(a_{ji}\) (00:03:54).

For \(V^T\) it's simpler. Start with \(V=(\mathbf v_1\ \mathbf v_2)\), where \(\mathbf v_1\) is column 1 and \(\mathbf v_2\) is column 2. Transposing turns column 1 into row 1, so \(V^T\)'s rows are \(\mathbf v_1\) and \(\mathbf v_2\) written across.

Write \(\mathbf v_1=\begin{pmatrix}1\\0\end{pmatrix}\) as a row. What is it?

---
---


Yes, I checked the lecture transcript for the transpose method (3.1, 00:03:35–00:04:47). It's the visual one he uses: the first column becomes the first row, the second column becomes the second row, and so on. He draws it with a 4×3 matrix and its 3×4 transpose.

So \(V\) has \(\mathbf v_1\) and \(\mathbf v_2\) as its columns, and \(V^T\) has them as its rows. Row 1 of \(V^T\) is \(\mathbf v_1\) written across: \((1,\ 0)\). Row 2 is \(\mathbf v_2\), written across.

Write \(V^T\) yourself from those two rows. What is it?

---
---


Here's the picture, using the lecture's method with our \(V\):

```
        V (columns = v1, v2)           V^T (rows = v1, v2)

        col 1   col 2
 row 1    1       0        ──┐        row 1:   1    0
 row 2    0       1        ──┼──>     row 2:   0    1
                             │
     column 1  ──────────────┘        column 1 becomes row 1
     column 2  ─────────────────────  column 2 becomes row 2
```

Column 1 of \(V\) is \(\mathbf v_1=\begin{pmatrix}1\\0\end{pmatrix}\), so it becomes row 1 of \(V^T\). Column 2 is \(\mathbf v_2=\begin{pmatrix}0\\1\end{pmatrix}\), so it becomes row 2.

Using the picture, fill in \(V^T\) from its rows. What is it?

---
---


Yes. Here \(V=\begin{pmatrix}1&0\\0&1\end{pmatrix}\), the identity matrix, so transposing it changes nothing: \(V^T=V\). That's why the picture looked the same.

All three pieces for part (b) are now built:

\[
U=\begin{pmatrix}0&-1/\sqrt{10}\\1&0\\0&3/\sqrt{10}\end{pmatrix},\qquad
\Sigma=\begin{pmatrix}1&0\\0&\sqrt{10}\end{pmatrix},\qquad
V^T=\begin{pmatrix}1&0\\0&1\end{pmatrix}
\]

Put them together as \(A=U\Sigma V^T\). Write the compact SVD for \(A\), then explain in one or two lines how you built each piece.

---
---


Send me the compact SVD you wrote, \(A=U\Sigma V^T\) with the matrices filled in, and the one or two lines explaining how you built them. I'll check it against the three pieces above.

---
---


That's the right form. Part (b) also asks you to explain how you built it, and that's where marks go. Write two or three sentences in your own words covering:

1. Where the columns of \(U\) come from.
2. Where the diagonal of \(\Sigma\) comes from.
3. Why \(V^T\) is what it is.

Send that and I'll check it against the lecture.

---
---


That's correct but too thin for 9 marks. It says what each piece is, not how it was built. Add the source of each piece:

1. **\(U\):** the left singular vectors \(\mathbf u_1,\mathbf u_2\) from the paper, written as columns in that order (3.3, 00:02:11).
2. **\(\Sigma\):** the singular values from part (a), \(\sigma_1=1\) and \(\sigma_2=\sqrt{10}\), found from \(A\mathbf v=\sigma\mathbf u\) (3.3, 00:02:11–00:03:46). They sit on the diagonal, zeros elsewhere (00:09:33).
3. **\(V^T\):** the right singular vectors \(\mathbf v_1,\mathbf v_2\), written as rows, so \(V\) is their columns and \(V^T\) is \(V\) transposed (3.1, 00:03:35).
4. **Compact:** we keep only the two singular values, so \(\Sigma\) is \(2\times2\) and the zero row is dropped (00:13:43).

Rewrite your explanation in your own words with those four points. Send it and I'll check it.

---
---


Here is the compact SVD:

\[
A=U\Sigma V^T=
\begin{pmatrix}0&-1/\sqrt{10}\\1&0\\0&3/\sqrt{10}\end{pmatrix}
\begin{pmatrix}1&0\\0&\sqrt{10}\end{pmatrix}
\begin{pmatrix}1&0\\0&1\end{pmatrix}
\]

As a check, \(U\Sigma\) gives \(\begin{pmatrix}0&-1\\1&0\\0&3\end{pmatrix}\), and multiplying by \(V^T=I\) leaves that unchanged, which is \(A\).

---
---

## Status

- Part (a): done. $\sigma_1=1$ and $\sigma_2=\sqrt{10}$ from $A\mathbf v=\sigma\mathbf u$. Learner did the working by hand. Division step for $\sigma_2$ is own algebra, not a lecture example.
- Part (b): done. Compact SVD $A=U\Sigma V^T$, with $U$, $\Sigma$, $V^T$ built as above. Learner's written explanation is not shared here.
- Part (c): not attempted (set by the learner).



Done. I've recorded the status in the worksheet, "Worksheet practice paper - SVD":

- **(a)** complete: \(\sigma_1=1\), \(\sigma_2=\sqrt{10}\).
- **(b)** complete: the compact SVD, built from \(U\), \(\Sigma\) and \(V^T\).
- **(c)** not attempted.

I haven't committed the worksheet or the progress note. The working tree also has the unrelated changes listed above. Say "commit and push" if you want the SVD note in git.

---
---


Committed and pushed as `0a02aea`. The commit has only the SVD worksheet.

The unrelated changes are still uncommitted, as before. The `exit 1` is from `grep -c` finding no matches, which is expected.

---
---
