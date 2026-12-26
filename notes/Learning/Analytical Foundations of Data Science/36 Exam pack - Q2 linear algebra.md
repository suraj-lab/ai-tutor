---
topic: Exam pack card — Q2 linear algebra (print, 2 sides)
lecture: "1.1-1.3, 2.1-2.3, 3.1-3.3, Revision Session EVENING"
---
# Q2 — Linear algebra

Always: write every side calculation, use **big minus signs**, keep roots exact (Rev 00:25:10, 00:26:33, 00:49:25).

## Vectors (1.1, 1.2)

| What | How | Example |
|---|---|---|
| Dot product | multiply matching entries, add → one number | $(0,-3,1)\cdot(-1,3,-3)=0-9-3=-12$ |
| Scalar in front | can be pulled out: $c(\mathbf x\cdot\mathbf y)$ (Rev 00:22:47) | $-2(-12)=24$ |
| Length | $\lVert\mathbf x\rVert=\sqrt{x_1^2+\dots+x_d^2}=\sqrt{\mathbf x\cdot\mathbf x}$ (1.2, 00:10:50) | $\lVert(1,-2,5)\rVert=\sqrt{30}$ |
| Distance between points $\mathbf a,\mathbf b$ | $\lVert\mathbf a-\mathbf b\rVert$: subtract, then take the length (1.2, 00:07:35) | $(1,2),(4,6)$: $\lVert(-3,-4)\rVert=5$ |
| Angle | $\cos\theta=\dfrac{\mathbf x\cdot\mathbf y}{\lVert\mathbf x\rVert\,\lVert\mathbf y\rVert}$ (1.2, 00:18:14) | $(1,0),(1,1)$: $\cos\theta=\frac{1}{\sqrt2}$, so $45^\circ$ |
| Sign of the dot product | $+$ means under $90^\circ$; $0$ means exactly $90^\circ$; $-$ means over $90^\circ$ | |

To rank by angle, rank by $\cos\theta$: **largest cos = smallest angle**.

## Products — the layout (3.1, 00:08:38; Rev 00:24:31, 00:27:06)

Left matrix on the left, the next one **above-right**, the answer in the gap. For a chain, put the third above-right of the second:

```
               [  B  ] [  C  ]
     [  A  ]   [ AB  ] [ ABC ]
```

- Entry $(i,j)$ = row $i$ of the left matrix · column $j$ of the matrix above.
- Sizes: $(m\times n)(n\times p)=m\times p$. The inner numbers must match.
- Order matters: $AB\neq BA$.
- Matrix × vector: each entry is row · vector. A $2\times3$ matrix times a 3-vector gives 2 entries.

## Eigenvectors for a given $\lambda$ (2.3, 00:09:38–00:17:12)

1. $(A-\lambda I)\mathbf x=\mathbf 0$: **subtract $\lambda$ from the diagonal only.**
2. Gauss–Jordan on $(A-\lambda I\mid\mathbf 0)$.
3. You get a zero row, so there is a free variable: call it $t$.
4. Write the set, e.g. $\{t(1,1):t\neq0\}$. One concrete vector: $t=1$.
5. Check: $A\mathbf v=\lambda\mathbf v$.

**Gauss–Jordan** (2.2, 00:11:16): make the pivot 1 by dividing its row by it. Then clear the rest of its column, **above and below**, with $R_i-cR_{\text{pivot}}$. Move on to the next pivot. Allowed operations: swap rows, multiply a row by a non-zero number, add a multiple of another row.

**Example (mine):** $A=\begin{pmatrix}2&1\\1&2\end{pmatrix}$.
- $\lambda=3$: $\begin{pmatrix}-1&1\\1&-1\end{pmatrix}$. Divide row 1 by −1, then $R_2-R_1$: $x_1-x_2=0$, so $\mathbf v=(1,1)$.
- $\lambda=1$: $\begin{pmatrix}1&1\\1&1\end{pmatrix}$, so $x_1=-x_2$ and $\mathbf v=(1,-1)$.

## Eigendecomposition $A=PDP^{-1}$ (3.2, 00:07:32–00:09:08)

- $P$ = the eigenvectors **as columns**. $D$ = the eigenvalues **on the diagonal, in the same order**, zeros elsewhere, same size as $A$.
- If only $D$ is asked for, write $D$ and one sentence. It's worth 3 marks (Rev 00:31:01).
- **Inverse by $(P\mid I)$** (3.1, 00:25:45): Gauss–Jordan until the left side is $I$; the right side is then $P^{-1}$. If the left side can't reach $I$, there is no inverse.
- $2\times2$ shortcut: $\begin{pmatrix}a&b\\c&d\end{pmatrix}^{-1}=\dfrac{1}{ad-bc}\begin{pmatrix}d&-b\\-c&a\end{pmatrix}$ (3.1, 00:26:05).
- **Powers** (3.2, 00:19:19): $A^k=PD^kP^{-1}$, where $D^k$ = each diagonal entry to the power $k$. For $A^5+3A^3$: $P(D^5+3D^3)P^{-1}$.
- Check: $PP^{-1}=I$.

**Example (mine):** $P=\begin{pmatrix}1&1\\1&-1\end{pmatrix}$, $D=\operatorname{diag}(3,1)$.

$(P\mid I)$: $R_2-R_1$, then $R_2\div(-2)$, then $R_1-R_2$ gives $P^{-1}=\begin{pmatrix}\tfrac12&\tfrac12\\\tfrac12&-\tfrac12\end{pmatrix}$.

$A^3=P\operatorname{diag}(27,1)P^{-1}=\begin{pmatrix}14&13\\13&14\end{pmatrix}$.

## SVD $M=U\Sigma V^T$ (3.3; Rev 00:34:10–01:07:52)

**"Describe the properties" — copy this paragraph, describing the general $m\times n$ case:**

> $U$ is a square $m\times m$ orthogonal matrix ($U^TU=UU^T=I$; even orthonormal). Its columns are the left singular vectors of $M$. $\Sigma$ is an $m\times n$ rectangular diagonal matrix (the same size as $M$): it is zero except on the diagonal, which holds the singular values $\sigma_1\ge\sigma_2\ge\dots\ge0$. $V$ is a square $n\times n$ orthogonal matrix whose columns are the right singular vectors, so they are the rows of $V^T$. The singular values are in the order that matches their singular vectors: $(\mathbf u_i,\mathbf v_i,\sigma_i)$ belong together, with $M\mathbf v_i=\sigma_i\mathbf u_i$.

Add the picture:

```
 U:  [u1 u2 ..]    Σ: [σ1        ]    Vᵀ: [ — v1ᵀ — ]
     [ |  |   ]       [   σ2     ]        [ — v2ᵀ — ]
```

**Compute $M$ (Rev 00:45:00):** use $M=\sigma_1\mathbf u_1\mathbf v_1^T+\sigma_2\mathbf u_2\mathbf v_2^T+\dots$, not the full triple product.
1. Columns of $U$ with no $\sigma$ drop out.
2. Factor a scalar out of each vector, so what is left is whole numbers.
3. Use $\frac{\sqrt6}{3}=\frac{6}{3\sqrt6}=\frac{2}{\sqrt6}$ and $\sqrt6=\sqrt2\sqrt3$.
4. Each $\mathbf u\mathbf v^T$ is column × row: entry $(i,j)=u_i v_j$.

**Find $\sigma$ when $\mathbf u,\mathbf v$ are given** (3.3, 00:11:01): compute $A\mathbf v_i$ and read off the number $\sigma_i$ with $A\mathbf v_i=\sigma_i\mathbf u_i$.
- E.g. $\begin{pmatrix}0&-1\\1&0\\0&3\end{pmatrix}\begin{pmatrix}0\\1\end{pmatrix}=\begin{pmatrix}-1\\0\\3\end{pmatrix}=\sqrt{10}\begin{pmatrix}-1/\sqrt{10}\\0\\3/\sqrt{10}\end{pmatrix}$, so $\sigma=\sqrt{10}$.
- The other way (00:05:22): $\sigma_i=\sqrt{\text{eigenvalues of }A^TA}$.
- **Compact SVD:** keep only the paired columns (3.3, 00:13:43). $U$ holds the $\mathbf u_i$ as columns, $\Sigma=\operatorname{diag}(\sigma_i)$, and $V^T$ holds the $\mathbf v_i^T$ as rows.

**Zero a singular value $\sigma_k$:** that term vanishes, so $M_1$ = the terms you kept, and $M-M_1=\sigma_k\mathbf u_k\mathbf v_k^T$. "Largest absolute value" means ignore the signs.

**"Why is this interesting?" — copy:**

> Setting small singular values to zero gives a matrix $M_1$ that approximates $M$. The singular values are ordered $\sigma_1\ge\sigma_2\ge\dots$, and each $\mathbf u_i\mathbf v_i^T$ has entries of at most 1 in size, so $\sigma_i$ decides how much each term contributes. Dropping the small ones keeps the large-scale structure and removes something like noise; this is used for compression. The largest absolute entry of $M-M_1$ measures how similar $M_1$ is to $M$: it is the biggest error you make by using $M_1$ instead of $M$, so it tells you whether cutting off at that singular value was a good idea.
