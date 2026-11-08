---
topic: Analytical Foundations of Data Science (BUCI091H7), Linear algebra 2.1, systems of linear equations
lecture: "~/ai-tutor/lectures/BUCI091H7/21-SLEs_default.txt"
---
# Systems of linear equations

**The question:** how do you find numbers that satisfy several linear equations at once, and how many answers can there be?
**The answer:** use **elimination** to reach a **triangular form**, then **back-substitute**. A system has **no** solution, **exactly one**, or **infinitely many**. Never exactly two.

> [!tip] The one idea
> Three moves never change the solutions: **swap** two equations, **multiply** one by a non-zero number, **add a multiple** of one equation to another. Use them to make variables vanish from the equations below, until the system is **triangular**. Then solve from the bottom up.
> - You reach a **contradiction** (e.g. $0 = 4$) → **no solution**.
> - You reach a **true** statement (e.g. $0 = 0$) and have **leftover variables** → **infinitely many**, described with parameters.

*Timestamps are `hh:mm:ss`. Builds on [[01 Vectors]]–[[03 Matrices]]. Before this lecture, the prerequisite algebra (brackets, minus signs, solving one equation, substitution) is worked through in your SLEs notes: [[SLEs/00 Progress]], [[01 Minus in front of a bracket]], [[02 Solving for y and substitution]]. Examples were checked in Python.*

---

## Part 1 — The motivation: baking (00:00:43–00:03:05)

A bakery makes three kinds of cookie: **shortbread**, **custard creams** and **chocolate chip**. Each needs **sugar**, **flour** and **butter** in different amounts (units per batch):

| | Sugar | Flour | Butter |
|---|---|---|---|
| shortbread | 5 | 4 | 10 |
| custard creams | 5 | 6 | 4 |
| chocolate chip | 10 | 4 | 8 |

You have a set stock of each. **Can you use them up exactly** by baking some number of batches of each? (00:01:28–00:01:47.)

Let $s$, $c$, $k$ be the batches of shortbread, custard creams and chocolate chip. Then the sugar must add up to the stock (100 units), and likewise the flour (90):

$$5s + 5c + 10k = 100 \qquad 4s + 6c + 4k = 90 \qquad 10s + 4c + 8k = \text{(butter stock)}$$

The butter stock isn't in the transcript (it's on the slide), but the shape is the point: "this is what's called a **system of linear equations**" (00:02:44–00:02:52). Is it solvable? Or impossible? "That's what we're going to discuss today" (00:03:00).

---

## Part 2 — One linear equation (00:03:05–00:07:41)

A **linear equation** has coefficients $a_1, \dots, a_n$, variables $x_1, \dots, x_n$ and a constant $b$:

$$a_1 x_1 + a_2 x_2 + \dots + a_n x_n = b$$

- **Linear** because the variables only have coefficients in front of them. "They don't have exponents. Then this would be some kind of polynomial equation" (00:03:40–00:03:52). So $x^2 + y = 1$ and $xy = 2$ are not linear.
- A **solution** is numbers $s_1, \dots, s_n$ that make the equation true when you plug in $x_i = s_i$ (00:03:52–00:04:24).

### As a dot product (00:04:29–00:05:18)
Put the coefficients in a vector $\mathbf{a}$ and the variables in $\mathbf{x}$. The left side is exactly $\mathbf{a}\cdot\mathbf{x}$ ([[01 Vectors]]):

$$\mathbf{a}\cdot\mathbf{x} = b$$

"Keep this in the back of your mind for the next sessions."

### Geometry (00:05:18–00:07:41)
From [[02 Vectors and geometry]]: the vector $\mathbf{v} = (-1, 3)$ and the equation $\mathbf{v}\cdot\mathbf{x} = 0$, i.e. $-x_1 + 3x_2 = 0$, describe exactly the line through the origin at $90^\circ$ to $\mathbf{v}$. A point lies on the line **if and only if** it satisfies the equation.

- In 2D a linear equation is a **line**. In higher dimensions it's a **hyperplane**.
- The coefficient vector is the **normal vector**, at $90^\circ$ to the line (00:06:46–00:06:59).
- A right-hand side of $0$ gives a line through the origin. A **non-zero** right-hand side **shifts the line away from the origin** (00:07:05–00:07:35).

---

## Part 3 — A system of equations (00:07:41–00:10:35)

A system of $m$ linear equations in $n$ variables has $m$ equations, each with its own coefficients and right-hand side $b_1, \dots, b_m$, but **the same $n$ variables** in all of them. It's also called an $m \times n$ system (00:07:46–00:08:16).

A **solution** must satisfy **every single equation at once** (00:08:16–00:08:32).

### Three possibilities (00:08:37–00:09:23)
| Case | Name |
|---|---|
| no solution (a contradiction between equations) | **inconsistent** |
| exactly one solution | **consistent** |
| infinitely many solutions | **consistent** |

"It's not possible ... that one of these systems of linear equations has say exactly two solutions. As soon as we find two solutions, there's a simple proof that we can find infinitely many" (00:08:56–00:09:11). The proof is the bonus at the end of [[05 Gauss-Jordan elimination]].

### Writing solutions (00:09:23–00:10:35)
- **One solution:** write it as a tuple, $(s_1, s_2, \dots, s_n)$ (00:09:23–00:09:39).
- **Infinitely many:** you can't list them all, so write them as a **parametrised set**: a tuple containing parameters. The lecturer's point: "you can generate all solutions by choosing any two numbers $s$ and $t$ and plugging them into this tuple" (00:09:39–00:10:29). Each choice of $s$ and $t$ gives one solution. Part 4 has a one-parameter example, $(2 - 2t,\ t)$.

---

## Part 4 — A system in two variables, three outcomes (00:10:35–00:21:39)

Two variables can still be drawn. **A solution of the system is a point on *both* lines**: an intersection problem (00:11:25–00:11:57).

### Case A: one solution (00:10:45–00:15:24)
$$x_1 + 2x_2 = 2 \qquad\qquad x_1 - 3x_2 = 6$$

One strategy is to solve one equation for $x_1$ and substitute, but "that's a little bit messy". The lecturer shows a method that works in general:

1. **Subtract equation 1 from equation 2** and replace equation 2 with the result. Keep equation 1: $x_1 + 2x_2 = 2$. Now $x_1$ vanishes ("that's exactly why we did that"): $-5x_2 = 4$ (00:12:17–00:13:18).
2. **Divide equation 2 by $-5$**: $x_2 = -\tfrac45$ (00:13:18–00:13:46).
3. **Substitute** into equation 1: $x_1 + 2\left(-\tfrac45\right) = 2$, so $x_1 = 2 + \tfrac85 = \tfrac{18}{5}$ (00:13:51–00:15:01).

$$\text{Solution: } \left(\tfrac{18}{5},\ -\tfrac45\right) \qquad\text{Check: } \tfrac{18}{5} - \tfrac85 = 2,\ \ \tfrac{18}{5} + \tfrac{12}{5} = 6.$$

### Case B: no solution (00:15:26–00:17:37)
Change the second equation. Using the same trick: **add equation 1 twice** to equation 2 (equation 2 has $-2x_1$, so $2 \times$ equation 1 cancels it) (00:15:37–00:16:06).

$$x_1 + 2x_2 = 2 \qquad -2x_1 - 4x_2 = 0 \quad\longrightarrow\quad 0 = 4$$

> [!warning] A contradiction: "just blatantly untrue" (00:16:36–00:16:57)
> $0 = 4$ means the system has **no solution**. Geometrically the two lines are **parallel but not the same line**, so they never meet (00:17:06–00:17:32).

> [!note] Not from the lecture
> The second equation, $-2x_1 - 4x_2 = 0$, is reconstructed from the lecture's result $0 = 4$ (adding twice the first equation gives right-hand side $0 + 4 = 4$). I checked that the reduction gives a contradiction.

### Case C: infinitely many solutions (00:17:37–00:21:39)
Now the two lines are **parallel and the same line**. The equations can look different, but "one of these equations is just a multiple of the other": the first times $-2$ gives the second (00:17:44–00:17:58).

$$x_1 + 2x_2 = 2 \qquad -2x_1 - 4x_2 = -4 \quad\longrightarrow\quad 0 = 0$$

- $0 = 0$ is "just a true statement", **not** a contradiction (00:19:14–00:19:29).
- "You need as many equations as you have variables in order to get a unique solution." After reducing, one equation is left for two variables (00:19:29–00:19:48).
- Every point on the line is a solution (00:18:02–00:18:10).
- Why never exactly two solutions: two different solutions are two points on both lines, so the lines are the same line, and a line has infinitely many points (00:18:13–00:18:36).

**Describe all solutions:** solve for $x_1$: $x_1 = 2 - 2x_2$. Choose $x_2$ freely (a **free variable**) and rename it $t$ (00:19:49–00:21:27):

$$(x_1, x_2) = (2 - 2t,\ t) \qquad t \in \mathbb{R}$$

"Two variables, one equation. That means we'll have one parameter, or one free variable." For $t = 1$ you get $(0, 1)$: $0 + 2 = 2$ ✓.

---

## Part 5 — A method that always works: triangular form (00:21:39–00:26:58)

"We don't want to always be creative in our solution approaches ... system of linear equations, luckily, you can just kind of solve mechanically, which is great because that means computers can do it" (00:21:44–00:22:02).

### Triangular form (00:22:02–00:23:16)
A system is in **triangular form** if every coefficient **below the diagonal is zero**: $a_{ij} = 0$ whenever $i > j$ (the first index bigger than the second). If $m > n$ the diagonal stops and the extra equations have zero left-hand sides (00:23:03–00:23:16).

### Why it's good: back substitution (00:23:16–00:25:08)
Start from the **last** equation (it has the fewest variables) and work **up**:

> [!example] The lecture's example (00:23:48–00:24:55)
> $$x_1 - 2x_2 + x_3 = -1 \qquad x_2 - 3x_3 = 5 \qquad x_3 = 3$$
> - Last equation: $x_3 = 3$.
> - Second: $x_2 - 3 \cdot 3 = 5$, so $x_2 = 14$.
> - First: $x_1 - 2 \cdot 14 + 3 = -1$, so $x_1 = 24$.
>
> The solution is **unique**: $(24,\ 14,\ 3)$.

### Equivalent systems: the three allowed operations (00:25:14–00:26:58)
Two systems are **equivalent** if they have the **same solutions**. These three operations always give an equivalent system:

| Operation | Why it's safe |
|---|---|
| **Interchange** two equations | "The order of the equations really doesn't matter" |
| **Multiply** an equation by a **non-zero** number | doesn't change the solutions |
| **Add a multiple** of one equation to another | "not very intuitive. You'll have to take this on good faith for now because we can't prove it here" |

With these you can turn **any** system into triangular form, and then you're done.

### The algorithm in outline (00:26:58–00:28:43)
For the $i$-th equation, choose suitable multiples and subtract them from the equations **below** to make $x_i$ disappear there. Repeat for $i = 1, 2, \dots$ until the system is triangular (the coefficients and right-hand sides change along the way). Then back-substitute.

---

## Part 6 — A case with a free variable (00:28:43–00:33:35)

The lecture's final example ends up in **triangular form with leftover variables**. Steps shown: swap and divide by 2 to get a coefficient of 1 (00:29:02–00:29:17), subtract multiples to remove $x_1$ below (00:29:22–00:29:45), and it turned out $x_2$ vanished from the third equation by chance (00:29:45–00:29:54).

> [!note] Not from the lecture
> The lecture's equations aren't legible in the transcript. This is **my own system**, built to have the same final answer as the lecture's:
> $$x_1 - x_2 + x_3 - 4x_4 = 2 \qquad x_2 + x_3 - 3x_4 = -2 \qquad x_3 - 2x_4 = 1$$

**Spot the free variable.** The last equation isn't "one variable = a number": it has two variables, $x_3$ and $x_4$. "That's an indication that there's going to be an infinite number of solutions" (00:30:07–00:30:24).

**Solve the last equation for one variable.** The choice doesn't matter. Solving for $x_3$ makes $x_4$ the **free variable** (a parameter) (00:30:24–00:30:42):
$$x_3 = 2x_4 + 1$$

**Why that works:** for any value of $x_4$ you get a unique solution for the rest, and you can do that for every value, hence infinitely many (00:30:42–00:31:26).

**Back substitute** with $x_4$ treated as a number on the right-hand side (00:31:26–00:32:07):
- Second equation: $x_2 = -2 - x_3 + 3x_4 = -2 - (2x_4 + 1) + 3x_4 = x_4 - 3$.
- First equation: $x_1 = 2 + x_2 - x_3 + 4x_4 = 2 + (x_4 - 3) - (2x_4 + 1) + 4x_4 = 3x_4 - 2$.

$$x_1 = 3x_4 - 2 \qquad x_2 = x_4 - 3 \qquad x_3 = 2x_4 + 1$$

**Rename** $x_4 = t$ (it looks awkward to have $x_4$ on both sides) (00:32:17–00:33:04):

$$(x_1, x_2, x_3, x_4) = (3t - 2,\ t - 3,\ 2t + 1,\ t) \qquad t \in \mathbb{R}$$

"This back substitution also works even if there's no unique solution ... in every step we put all of the free variables on the right-hand side. So in the end we have a bunch of fixed variables depending on these free variables" (00:33:04–00:33:35). There may be several free variables.

---

> [!warning] Common slips
> - Treating $0 = 0$ as a problem. It's true and just means a redundant equation.
> - Treating $0 = 4$ as fine. A contradiction means **no solution**.
> - Forgetting the **right-hand side** when you add or multiply equations: do the operation to both sides.
> - Multiplying an equation by $0$. It must be **non-zero**.
> - Finding $x_2$ and stopping before $x_1$. You need **all** variables (or a parametrised set).
> - Thinking a system can have exactly two solutions. It can't.
> - Putting $x_4$ back on the left in the answer. The parametrised set should only use the parameter.

---

## Practice

**1.** Which are linear equations: $2x + 3y = 5$, $x^2 + y = 1$, $xy = 2$, $5x - y + z = 0$?
> [!success]- Answer
> The first and the fourth. $x^2$ and $xy$ aren't "just a coefficient times a variable" (they would make it a polynomial equation).

**2.** Write $3x_1 - 2x_2 + x_3 = 7$ as a dot product.
> [!success]- Answer
> $\mathbf{a}\cdot\mathbf{x} = 7$ with $\mathbf{a} = (3, -2, 1)$ and $\mathbf{x} = (x_1, x_2, x_3)$. The dot product is $3x_1 - 2x_2 + 1x_3$.

**3.** Solve $x_1 + 2x_2 = 2$ and $x_1 - 3x_2 = 6$ with elimination.
> [!success]- Answer
> Subtract equation 1 from equation 2: $-5x_2 = 4$, so $x_2 = -\tfrac45$. Then $x_1 = 2 - 2x_2 = \tfrac{18}{5}$. Solution $\left(\tfrac{18}{5}, -\tfrac45\right)$.

**4.** After adding twice equation 1 to equation 2, you get $0 = 4$. How many solutions? And if you get $0 = 0$?
> [!success]- Answer
> $0 = 4$: **none** (a contradiction; parallel lines). $0 = 0$: **infinitely many** if it leaves a free variable (the same line twice).

**5.** Describe all solutions of $x_1 + 2x_2 = 2$.
> [!success]- Answer
> Choose $x_2 = t$ freely, then $x_1 = 2 - 2t$: the set $(2 - 2t,\ t)$ for any real $t$. Example: $t = 1$ gives $(0, 1)$.

**6.** Solve by back substitution: $x_1 - 2x_2 + x_3 = -1$, $x_2 - 3x_3 = 5$, $x_3 = 3$.
> [!success]- Answer
> $x_3 = 3$. Then $x_2 = 5 + 3 \cdot 3 = 14$. Then $x_1 = -1 + 2 \cdot 14 - 3 = 24$. Solution $(24, 14, 3)$.

**7.** How many solutions can a system of linear equations have? Why not exactly two?
> [!success]- Answer
> None, one, or infinitely many. Two different solutions means two points on both lines (in 2D), so the lines coincide, and then every point on the line is a solution.

**8.** Which operations keep the solutions the same: swapping two equations, multiplying an equation by 0, multiplying by 5, adding 3 times one equation to another?
> [!success]- Answer
> Swapping, multiplying by 5, and adding a multiple. **Not** multiplying by 0: the multiplier must be non-zero.

**9.** What does it mean for a system to be in triangular form?
> [!success]- Answer
> Every coefficient below the diagonal is zero: $a_{ij} = 0$ whenever $i > j$. Then you can solve from the last equation upwards (back substitution).

**10.** A triangular system with 4 variables has 3 equations and the last one is $x_3 - 2x_4 = 1$. How many free variables are there, and what are the solutions in terms of $t$ if the other two equations give $x_2 = x_4 - 3$ and $x_1 = 3x_4 - 2$?
> [!success]- Answer
> One free variable, $x_4 = t$ (4 variables, 3 equations). The solutions are $(3t - 2,\ t - 3,\ 2t + 1,\ t)$ for any real $t$.

---

## Teaching sessions (live record)

### Session 1 (elimination and the three cases)

### What was probed before teaching
| Concept | Result |
|---|---|
| Linear equation in 2D = line? | Correct ✅ |
| Solution = intersection of lines? | Initially chose "angle between lines" ❌ → corrected to intersection after probing |
| Three geometric configurations of two lines? | Initially said "always one point" ❌ → corrected through parallel/same-line examples |
| Parallel equations (same left side, different right) have no solution? | Correct ✅ |
| Same line = infinitely many solutions? | Correct ✅ |
| Elimination: subtracting to eliminate a variable? | Correct ✅ |
| Arithmetic: solving $-5x_2 = 4$? | Got −1 instead of −4/5 ❌ (division slip) |
| Back substitution for $x_1$? | Got 3.6 correct ✅ |
| Verification by plugging back in? | Correct ✅ |
| Third elementary operation? | Said "substitution" ❌ → corrected to "add a multiple of one equation to another" |
| Elimination with negative multiplier? | Initially chose wrong sign ❌ → corrected after working through the arithmetic |

### Examples worked together
1. **Unique solution:** $x_1 + 2x_2 = 2$, $x_1 - 3x_2 = 6$ → $(\frac{18}{5}, \; -\frac{4}{5})$. Learner got the right answer after one arithmetic correction.
2. **Elimination check:** $x_1 + x_2 = 3$, $2x_1 - x_2 = 0$ → $(1, \; 2)$. Correct on back substitution.

### Key misconceptions identified and repaired
- **"Solution = angle between lines"** — corrected: a solution is a point *on both* lines simultaneously (their intersection).
- **"Two lines always intersect once"** — corrected via concrete parallel example ($x_1 + 2x_2 = 2$ vs $= 5$): same left side, different right → contradiction.
- **"Substitution" as the third elementary operation** — corrected: it's "add a multiple of one equation to another." Substitution is what you *do after* elimination to finish finding values.

### Session 2 (triangular form, removing x1 with a ratio)

**Taught:** triangular form as a shape (zeros where $i > j$, lower-left corner). Back substitution from the lecture's example $(24, 14, 3)$. Removing $x_1$ from equation 2 with the multiplier $m = \frac{\text{coef}_2}{\text{coef}_1}$, then subtracting $m$ times equation 1. Worked example: $2x_1 + x_2 = 5$, $x_1 + 3x_2 = 5$ with $m = \frac12$, giving $\frac52 x_2 = \frac52$ and $(2, 1)$. Sign case: $-x_1 + x_2 = 2$ needs adding $\frac12$ times equation 1.

**Probe results (quiz and answers):**
| Item | Result |
|---|---|
| Which system is triangular (3 equations) | Missed first (chose the diagonal-zero idea); later correct |
| Which entry must be zero in triangular form | Correct, after guessing; reason explained |
| Triangular check on $x_1 + 2x_2 = 5$, $3x_2 = 6$ | Correct, self-checked against the rule |
| Which operation removes $x_1$ from eq. 2 ($2x_1 + x_2$, $x_1 + 3x_2$) | Missed twice (picked the coefficient 2 as the multiplier) |
| Multiplier as ratio of $x_1$ coefficients | Correct, "not too sure" |
| Sign case $-x_1 + x_2$ | Missed (picked factor 2 again) |
| $3x_1$ / $6x_1$ ratio | Correct, "a little more sure" |
| $4x_1$ / $2x_1$ ratio | Correct |

**Misconceptions to watch:**
- Taking the multiplier from equation 1's $x_1$ coefficient (the 2 in $2x_1$) instead of the ratio. Three misses this session.
- "Triangular means the diagonal is zero." The zeros are below the diagonal; the diagonal itself is nonzero in a usable system.
- "Not triangular means the coefficient is 0." It means a coefficient below the diagonal is nonzero.

**Not yet covered:** a full $3 \times 3$ reduction (remove $x_1$ from equations 2 and 3, then $x_2$ from equation 3); the case where the $x_1$ coefficient of equation 1 is zero (needs a row swap); free variables in triangular form beyond the worked example in Part 6.

### Session 3 (full 3×3 reduction, three cases again)

**Taught:** the full $3\times3$ reduction on $2x_1 + x_2 - x_3 = 4$, $x_1 + 2x_2 + x_3 = 5$, $3x_1 - x_2 + 2x_3 = 7$, in a table per step (multiplier, what gets multiplied, result). Back-substitution to $(2, 1, 1)$, checked against all three original equations. Then the three cases again with two-variable systems, and the parametrised answer $(3 - t, t)$ for $x_1 + x_2 = 3$.

**Results:**
| Item | Result |
|---|---|
| Multiplier for eq. 2 (coefficients 1 and 2) | $0.5$, correct first time |
| Multiplier for eq. 3 (coefficients 3 and 2) | $1/3$, then corrected to $3/2$ after a hint |
| Multiplier $-5/3$ for $-2.5$ and $1.5$ | Needed the full worked table; then computed $6x_3 = 6$ |
| Back-substitution to $x_2$, then $x_1$ | Correct, after moving the constant across first |
| $x_1 + x_2 = 3$, $2x_1 + 2x_2 = 7$ | Said infinite, then $0 = 1$ (no solution) after the contradiction was explained |
| $x_1 + x_2 = 3$, $2x_1 + 2x_2 = 6$ | $0 = 0$, correct |
| Why the parameter $t$ | Asked; answered as a label for the one free variable |

**Misconceptions to watch:**
- Taking the multiplier from the coefficient 2 instead of the ratio of the $x_1$ coefficients (again, after session 2).
- $0 = 1$ read as infinitely many solutions at first. The rule to use: $0 = \text{non-zero}$ means no solution, $0 = 0$ means infinitely many.
- Division slip from session 1 ($-5x_2 = 4$) not re-tested yet.

**Open:** $x_1 - x_2 = 4$, $2x_1 - 2x_2 = 8$ gives $0 = 0$ (correct). The parametrised answer is still to write: expected $x_1 = 4 + x_2$, so $(4 + t, t)$.

### Session 4 (unannounced checks)

**Taught:** nothing new. Three quiz items, used as unannounced retrieval.

**Results:**
| Item | Result |
|---|---|
| Parametrised answer for $x_1 - x_2 = 4$ | $(4+t, t)$, correct first time |
| Remove $x_1$ from $6x_1 + x_2 - x_3 = 7$ using $4x_1 + 2x_2 + x_3 = 11$ | $\tfrac23$ chosen, correct $\tfrac32$ (inverted the ratio) |
| Remove $x_1$ from $2x_1 + 3x_2 + 2x_3 = 11$ using the same Eq1 | $\tfrac12$, correct with target ÷ pivot |

**Completed reduction** (system $4x_1 + 2x_2 + x_3 = 11$, $6x_1 + x_2 - x_3 = 7$, $2x_1 + 3x_2 + 2x_3 = 11$): after the two row operations, $-2x_2 - 2.5x_3 = -9.5$ and $2x_2 + 1.5x_3 = 5.5$. The learner added the rows to eliminate $x_2$, got $-x_3 = -4$, then $x_3 = 4$, $x_2 = -0.25$, $x_1 = 1.875$. Checked in $6x_1 + x_2 - x_3 = 7$: correct.

**Scaffolding needed:** the learner did not understand "multiply the pivot row by the multiplier, then subtract" until it was broken into three steps. Once split, every step was correct.

**Misconceptions seen:**
- Using the target coefficient (−2) as the multiplier instead of the ratio (−1).
- Subtracting the multiplier from the coefficient without multiplying the pivot coefficient ($-2 - (-1)$ instead of $-2 - (-1)\cdot 2$).
- Sign slip: $-x_3 = -4$ read as $x_3 = -3$, fixed with "multiply both sides by $-1$".
- Inverting the ratio (target ÷ pivot becomes pivot ÷ target) in the unannounced check.

### Session 5 (paused, unannounced $3\times3$)

System: $3x_1 + x_2 + 2x_3 = 3$, $6x_1 - x_2 + x_3 = 3$, $2x_1 + 3x_2 + x_3 = 7$. Expected solution $(1, 2, -1)$ (not shown to the learner).

| Step | Result |
|---|---|
| Eq2 multiplier | $0.5$ (inverted, $3 \div 6$), corrected to $2$ after a prompt |
| Eq2 $-\,2\times$Eq1 | $x_2$: $-x_2 - 2x_2$ read as $2x_2$, then $-3x_2$; $x_3$ and RHS correct, giving $-3x_2 - 3x_3 = -3$ |
| Eq3 multiplier | $2 \div 3$ correct, given as $0.6666$; the fraction was later given as $\tfrac23$ |
| Eq3 $-\,\tfrac23\times$Eq1, $x_2$ column | Not finished. $3 - \tfrac23 = \tfrac73$ was explained but not confirmed |

**Why paused:** the learner found the fraction step confusing and asked to stop. Two of my prompts were unclear ("target coefficient", "x1 with coefficient 2"). Use plain labels ("the number in front of $x_1$") and avoid the word "target".

**Misconceptions seen:** the ratio inverted again ($3 \div 6$); the sign of the subtracted term ($-x_2 - 2x_2$ treated as $+2x_2$), fixed by a number check.

### Next session
- Resume in [[Worksheet 3x3 elimination]] (link it with `/link-md`). Step 2 there uses whole numbers, 3×E3 − 2×E1, instead of $\tfrac23$.
- Then finish the 3×3 (labelled answer, check against all three equations), and compare with the expected $(1, 2, -1)$.
- Then [[03 Matrices]] (matrix-times-vector) before [[05 Gauss-Jordan elimination]].
- Then [[03 Matrices]] (matrix-times-vector) before [[05 Gauss-Jordan elimination]].
- Then [[05 Gauss-Jordan elimination]]: triangular form formalised with matrix notation, row operations on augmented matrices.
