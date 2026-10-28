---
topic: Analytical Foundations of Data Science (BUCI091H7), Logic 4.2, Boolean algebra and DNF
lecture: "~/Projects/ai-tutor/lectures/BUCI091H7/42-Boolean-Audio_default.txt"
---
# Boolean algebra

**The question:** lecture [[11 Logic]] answered "find a satisfying assignment" with a truth table. Can you get there by *manipulating symbols* instead — the way you solve a system of linear equations?
**The answer:** yes. Boolean formulas obey laws (annulment, identity, idempotent, commutative, associative, complement, double negation, distributive, absorption, De Morgan), so you can simplify any formula algebraically. Push all negations inward and distribute \(\wedge\) over \(\lor\) and you land in **DNF** — a big OR of AND-clauses — where each clause *is* one satisfying assignment.

> [!tip] The one idea
> \(\wedge\) and \(\lor\) are **symmetric** in a way arithmetic's \(+\) and \(\cdot\) are not: each distributes over the other, so the *shape* of a formula can be rewritten freely in both directions.
> The target shape is DNF: \((x_1 \wedge \neg x_2 \wedge x_3) \lor (\neg x_1 \wedge x_2 \wedge x_3) \lor \dots\) — one clause per true row of the truth table. Simplify that and the answer to "what makes this true?" reads straight off.

---

## Part 1 — Why bother: the same logic in three places (00:00:46–00:02:27)

Learning goals (00:00:26): recall the simplification rules, simplify using double negation, De Morgan and the distributive law, and transform a proposition into **DNF**.

The lecturer shows three pieces of code — Python branching that assigns a variable under some conditions, a SQL `SELECT` whose `WHERE` clause tests several fields, and pandas boolean indexing — and points out they all reduce to the same formula (00:02:07):

\[
(X \wedge Y) \lor Z
\]

> [!tip] What abstraction buys you (00:00:52)
> Logic is the part of the problem that does not change when the language changes. Write the logic once as a Boolean formula, and then all the algebra below applies — to code, to queries, to circuits.

---

## Part 2 — The laws (00:02:42–00:07:41)

Conventions: uppercase letters are variables; \(1\) = true, \(0\) = false. **Every law works in both directions** — usually one direction is the useful one (00:02:58). And \(A\), \(B\), \(C\) may stand for **whole sub-formulas**, not just variables (00:07:41) — that is what makes these laws a tool rather than a curiosity.

| Group | Law | Why it reads as it does |
|---|---|---|
| **Annulment** (00:03:03) | \(A \lor 1 = 1\) | an OR with a guaranteed-true side is already true |
| | \(A \wedge 0 = 0\) | an AND with a guaranteed-false side is already false |
| **Identity** (00:03:43) | \(A \lor 0 = A\) | the constant changes nothing |
| | \(A \wedge 1 = A\) | |
| **Idempotent** (00:04:33) | \(A \lor A = A\) | saying it twice adds nothing |
| | \(A \wedge A = A\) | |
| **Commutative** (00:05:18) | \(A \lor B = B \lor A\) | order of the two operands is irrelevant |
| | \(A \wedge B = B \wedge A\) | |
| **Associative** (00:05:40) | \((A \lor B) \lor C = A \lor (B \lor C)\) | a chain of the *same* connective brackets freely |
| | \((A \wedge B) \wedge C = A \wedge (B \wedge C)\) | mixing \(\wedge\) and \(\lor\) breaks this |
| **Complement** (00:06:36) | \(A \lor \neg A = 1\) | one of the pair is always true |
| | \(A \wedge \neg A = 0\) | one of the pair is always false |
| **Double negation** (00:07:20) | \(\neg\neg A = A\) | two flips cancel; rare on its own, common mid-derivation |
| **Distributive** (00:11:44) | \(A \vee (B \wedge C) = (A \vee B) \wedge (A \vee C)\) | \(\lor\) distributes over \(\wedge\) |
| | \(A \wedge (B \vee C) = (A \wedge B) \vee (A \wedge C)\) | **and** \(\wedge\) distributes over \(\lor\) |
| **Absorption** (00:13:00) | \(A \vee (A \wedge B) = A\) | \(B\) can never change the outcome |
| | \(A \wedge (A \vee B) = A\) | |
| **De Morgan** (00:14:29) | \(\neg(A \vee B) = \neg A \wedge \neg B\) | push the negation in, **flip the operator** |
| | \(\neg(A \wedge B) = \neg A \vee \neg B\) | |

### Why the distributive law is the odd one (00:12:02–00:12:34)

In ordinary arithmetic \(a \cdot (b + c) = ab + ac\), but \(a + (b \cdot c) \neq (a + b)(a + c)\) — multiplication distributes one way only. In Boolean algebra **both** laws hold. That single extra law is what lets you convert between "and of ors" and "or of ands", and therefore what makes DNF always reachable.

### Why absorption works (00:13:38–00:14:13)

\(A \vee (A \wedge B)\). If \(B\) is true the bracket collapses by idempotence: \(A \vee (A \wedge 1) = A \vee A = A\). If \(B\) is false the bracket is annihilated: \(A \vee 0 = A\). Either way \(A\). The lecture leaves the mirrored law as homework — do it in practice 6.

---

## Part 3 — Convincing yourself with the truth tables (00:08:16–00:11:22)

The lecture justifies each group by pointing at the \(\lor\) / \(\wedge\) truth table:

- \(A \lor 1\): the second operand is 1, so you are in the "at least one is 1" region on every row → the column is all 1s.
- \(A \lor 0\): you land only on the rows where the answer equals \(A\) → the column **is** the \(A\) column.
- \(A \lor A\): you land only on \((0,0)\) and \((1,1)\) → again the \(A\) column.
- \(A \lor \neg A\): \(A\) and \(\neg A\) always differ, so you are always in a mixed pair → all 1s.
- The same four readings for \(\wedge\), with \(0\)/\(1\) swapped.

> [!tip] Habit worth copying
> "Whenever you have to prove an equivalence of two Boolean expressions, check the truth table." Small effort, no doubt left. Do it for De Morgan yourself (practice 3).

---

## Part 4 — De Morgan (00:14:29–00:15:28)

\[
\neg(A \vee B) = \neg A \wedge \neg B \qquad \neg(A \wedge B) = \neg A \vee \neg B
\]

> [!warning] Two things change, not one
> The negation is **distributed onto the variables** *and* the **operator flips**. Forgetting the flip is the classic error: \(\neg(A \wedge B)\) is *not* \(\neg A \wedge \neg B\) (that is the negation of \(A \vee B\)).

> [!note] Not from the lecture — you already use this
> \(A \wedge (B \vee C) = (A \wedge B) \vee (A \wedge C)\) and De Morgan are how you rewrite `if` conditions:
> ```python
> if not (a and b):     # == if (not a) or (not b)
> ```
> and how a query `WHERE (honey AND baking_powder) = false` becomes `WHERE NOT honey OR NOT baking_powder`.

---

## Part 5 — Simplifying a formula directly (00:15:28–00:18:43)

Target: a formula whose outermost operation is a negation:

\[
\neg\big(\,\neg(X \vee \neg Y) \;\vee\; \neg(Y \vee X)\,\big)
\]

> [!warning] Transcript rebuilt
> The audio at 00:15:28–00:17:12 is garbled around the symbols; the starting formula above is reconstructed so that the lecturer's steps (outer De Morgan → inner negations → double negation → factor \(X\) → \(X\)) come out in order. Checked by brute force: the expression equals \(X\) on all four assignments of \((X, Y)\).

| Step | Rule | Result |
|---|---|---|
| 0 | given | \(\neg\big(\neg(X \vee \neg Y) \vee \neg(Y \vee X)\big)\) |
| 1 | De Morgan (outer \(\vee\) becomes \(\wedge\)) | \(\neg\neg(X \vee \neg Y) \;\wedge\; \neg\neg(Y \vee X)\) |
| 2 | double negation, twice | \((X \vee \neg Y) \wedge (Y \vee X)\) |
| 3 | factor out \(X\) (distributive, right-to-left) | \(X \vee (\neg Y \wedge Y)\) |
| 4 | complement | \(X \vee 0\) |
| 5 | identity | \(X\) |

**Why this is worth doing** (00:18:45–00:19:26): the bigger formula contained a variable that vanished. That means the logic around it was **redundant** — a branch in your `if`, a clause in your `WHERE`, that cannot change the result. Simplification is how you find dead logic.

---

## Part 6 — Systems of propositions (00:19:34–00:21:40)

> [!tip] Definition: a system of propositions
> Several formulas that must hold **at the same time**. Vocabulary borrowed from linear algebra: **consistent** if some assignment satisfies all of them, **inconsistent** otherwise (00:19:54).

The key move (00:20:08): join them all with \(\wedge\) into **one** formula,

\[
\bigwedge_i \varphi_i
\]

(big-AND notation, the counterpart of \(\sum\), 00:20:34). Satisfying the single formula satisfies every conjunct, which is the whole system.

> [!tip] Why there is no separate theory of systems (00:21:06)
> If all you want is *consistency*, a method for one formula already solves every system. That is why you meet "systems of Boolean propositions" far less often than systems of linear equations.

---

## Part 7 — The pancake system, solved algebraically (00:21:40–00:27:28)

Back to [[11 Logic]] Part 9. Same three formulas, now as one conjunct:

\[
(PF \to BP) \;\wedge\; \neg(H \wedge BP) \;\wedge\; (\neg PF \to \neg H)
\]

| Step | Rule | Result |
|---|---|---|
| 1 | remove implications (\(A \to B = \neg A \vee B\)) | \((\neg PF \vee BP) \wedge \neg(H \wedge BP) \wedge (PF \vee \neg H)\) |
| 2 | De Morgan on the middle and last conjuncts | \((\neg PF \vee BP) \wedge (\neg H \vee \neg BP) \wedge (\neg H \vee PF)\) |
| 3 | factor out \(\neg H\) of the last two (distributive, reversed) | \((\neg PF \vee BP) \wedge \big(\neg H \vee (\neg BP \wedge PF)\big)\) |
| 4 | De Morgan inside: \(\neg BP \wedge PF = \neg(BP \vee \neg PF) = \neg(\neg PF \vee BP)\) | \((\neg PF \vee BP) \wedge \big(\neg H \vee \neg(\neg PF \vee BP)\big)\) |
| 5 | let \(X = \neg PF \vee BP\) | \(X \wedge (\neg H \vee \neg X)\) |
| 6 | distribute, then complement | \((X \wedge \neg H) \vee \underbrace{(X \wedge \neg X)}_{0} = X \wedge \neg H\) |
| 7 | substitute back and distribute \(\neg H\) | \(\mathbf{(\neg PF \wedge \neg H) \vee (BP \wedge \neg H)}\) |

> [!warning] Transcript rebuilt again
> 00:23:30–00:27:12 mixes up which literal is factored and which side of the substitution is negated. The final formula is the lecture's own; the intermediate steps above are reconstructed to reach it and checked by brute force against the three original formulas.

### Reading the answer off the shape (00:27:28–00:29:14)

The result is an **OR of two ANDs**, so satisfying it means satisfying **either clause**:

| Clause | Forces | Truth-table rows it covers |
|---|---|---|
| \(\neg PF \wedge \neg H\) | self-raising flour, sugar (no condition on \(BP\)) | 2 and 4 |
| \(BP \wedge \neg H\) | baking powder, sugar (no condition on \(PF\)) | 4 and 8 |

Row 4 is covered twice — the two clauses overlap. Union of rows: \(\{2, 4, 8\}\), exactly the three all-true rows found in [[11 Logic]]. **No table was needed:** the shape of the formula states the answer.

---

## Part 8 — Disjunctive normal form (00:29:55–00:33:27)

> [!tip] Definition: DNF
> A formula is in **disjunctive normal form** if it is
> - an **OR** of **clauses**, where
> - each clause is an **AND** of **literals** (a variable or a negated variable),
> - with **no nested parentheses**, and
> - **no negation outside a clause** or around the whole formula.
>
> "Disjunctive" = disjunction = \(\lor\) (00:30:03).

Example: \(x_1 \wedge \neg x_2 \wedge x_3\) is one clause; the whole formula is the OR of such clauses.

> [!tip] Why DNF is so useful (00:31:08–00:32:05)
> There is a **one-to-one correspondence between clauses and the true rows of the truth table.** A clause pins every variable: \(x_1\) un-negated means \(x_1 = 1\), negated means \(x_1 = 0\). So each clause names exactly one assignment, and the DNF names exactly the satisfying ones. Simplifying a DNF = deleting assignments.

### Three rewrite rules get you there (00:32:05–00:33:27)

| Rule | Direction |
|---|---|
| **double negation** | \(\neg\neg A \Rightarrow A\) (delete it) |
| **De Morgan** | always **inward** — pull the negation onto the variables, flip the operator |
| **distributive** | always \(\wedge\) **over** \(\lor\): \(A \wedge (B \vee C) \Rightarrow (A \wedge B) \vee (A \wedge C)\) |

Apply them until none applies, and you are in DNF. Any Boolean formula can be converted this way.

> [!warning] The cost (00:33:27)
> A formula with \(n\) variables has \(2^n\) assignments, so a DNF can have up to \(2^n\) clauses. It stays small only when the formula is true in **few** rows. This is why DNF is a reasoning tool, not always a practical output format.

---

## Part 9 — A DNF conversion that collapses to false (00:34:19–00:38:03)

\[
\neg\big(\,\neg(a \to b) \;\vee\; \neg(a \wedge \neg b)\,\big)
\]

> [!warning] Transcript rebuilt
> The audio loses the symbols here too. The formula above reproduces the lecturer's moves (implication removed → outer De Morgan → the two parts \(a \wedge \neg b\) and \(\neg a \vee b\) appear → distribute → both clauses contradictory) and is verified to be false on all four assignments.

| Step | Rule | Result |
|---|---|---|
| 1 | remove the implication | \(\neg\big(\neg(\neg a \vee b) \vee \neg(a \wedge \neg b)\big)\) |
| 2 | De Morgan, outer \(\vee \to \wedge\); cancel double negations | \((\neg a \vee b) \wedge (a \wedge \neg b)\) |
| 3 | distribute \(a \wedge \neg b\) over the \(\vee\) | \((a \wedge \neg b \wedge \neg a) \vee (a \wedge \neg b \wedge b)\) |
| 4 | complement in each clause: \(a \wedge \neg a = 0\), \(\neg b \wedge b = 0\) | \(0 \vee 0\) |
| 5 | identity | \(\mathbf{0}\) — the formula is **unsatisfiable** |

Step 3 already produced a DNF; steps 4–5 are optional simplification. A formula that simplifies to \(0\) can never be satisfied — its system is **inconsistent**.

---

## Part 10 — The honest summary: easy small, hard in general (00:38:05–00:39:14)

| | Status |
|---|---|
| Small formula, find a satisfying assignment | easy — truth table or DNF (00:38:09) |
| General formula | **NP-hard** (00:38:24) — every known algorithm is exponential in the number of variables |
| Practice | **SAT solvers** handle real problems with ~10 000 variables, using exactly the rewriting tricks above plus much stronger ones (00:39:02) |

---

## The laws on one card

\[
\begin{aligned}
&A \vee 1 = 1, \quad A \wedge 0 = 0 &&\text{annulment}\\
&A \vee 0 = A, \quad A \wedge 1 = A &&\text{identity}\\
&A \vee A = A, \quad A \wedge A = A &&\text{idempotent}\\
&A \vee B = B \vee A, \quad A \wedge B = B \wedge A &&\text{commutative}\\
&(A \vee B) \vee C = A \vee (B \vee C) &&\text{associative}\\
&A \vee \neg A = 1, \quad A \wedge \neg A = 0 &&\text{complement}\\
&\neg\neg A = A &&\text{double negation}\\
&A \vee (B \wedge C) = (A \vee B) \wedge (A \vee C) &&\text{distributive (both ways)}\\
&A \wedge (B \vee C) = (A \wedge B) \vee (A \wedge C) &&\\
&A \vee (A \wedge B) = A, \quad A \wedge (A \vee B) = A &&\text{absorption}\\
&\neg(A \vee B) = \neg A \wedge \neg B &&\text{De Morgan}\\
&\neg(A \wedge B) = \neg A \vee \neg B &&
\end{aligned}
\]

---

> [!warning] Common slips
> - **De Morgan without the flip.** \(\neg(A \vee B) = \neg A \wedge \neg B\). The operator must change.
> - **Pushing a negation in but stopping halfway.** \(\neg(A \vee \neg B)\) becomes \(\neg A \wedge B\), not \(\neg A \wedge \neg B\).
> - **Distributing the wrong way.** In Boolean algebra both directions are legal, but for DNF you only ever need \(\wedge\) over \(\lor\). Distributing \(\vee\) over \(\wedge\) moves you *away* from DNF.
> - **Forgetting the outer brackets.** A negation applies to the whole bracketed group; without brackets it applies to one variable only.
> - **Cancelling a triple negation.** \(\neg\neg\neg A = \neg A\). Only **pairs** cancel.
> - **Nesting inside a clause.** A DNF clause is a flat AND of literals — no inner brackets, no \(\vee\) inside a clause.
> - **Negating a whole clause.** \(\neg(x_1 \wedge x_2) \vee x_3\) is not DNF; De Morgan first.
> - **Reading DNF as "all solutions of the original formula including negated ones".** It lists only the satisfying assignments.
> - **Forgetting to join a system with \(\wedge\).** One formula, all conjuncts.
> - **Expecting a small DNF.** Up to \(2^n\) clauses; a formula true in 15 of 16 rows gives a huge expression that simplifies to something like \(x_4\).

> [!note] Not from the lecture — where this pays off in your Python work
> - This is the formal version of your recorded weak spot "`and` binds tighter than `or`". The laws tell you how to rewrite safely instead of guessing precedence: \(X \wedge (Y \vee Z) = (X \wedge Y) \vee (X \wedge Z)\), with brackets on every step.
> - `if not (a or b):` \(\equiv\) `if not a and not b:` — De Morgan, and it is usually the readable form.
> - A `WHERE` clause that "does nothing" is a formula that absorbs: if you can show a condition equals \(X\) whatever another one is, delete it.

---

## Practice

**1.** Name the law used: (a) \(\neg(P \wedge Q) = \neg P \vee \neg Q\) (b) \(R \vee 0 = R\) (c) \(S \wedge (T \vee U) = (S \wedge T) \vee (S \wedge U)\) (d) \(V \vee (V \wedge W) = V\) (e) \(\neg\neg W = W\)
> [!success]- Answer
> (a) De Morgan (b) identity (c) distributive (d) absorption (e) double negation.

**2.** Simplify \(A \wedge (A \vee B) \wedge 1\).
> [!success]- Answer
> \(A \wedge (A \vee B)\) after identity, then absorption \(\to A\).

**3.** Verify \(\neg(A \wedge B) = \neg A \vee \neg B\) with a 4-row truth table.
> [!success]- Answer
> \(00\): \(\neg0 = 1\), and \(\neg A \vee \neg B = 1 \vee 1 = 1\). \(01\): \(\neg0 = 1\); \(1 \vee 0 = 1\). \(10\): \(1\); \(0 \vee 1 = 1\). \(11\): \(\neg1 = 0\); \(0 \vee 0 = 0\). Columns identical.

**4.** Simplify \(\neg(A \vee \neg B) \vee \neg(\neg A \vee B)\).
> [!success]- Answer
> De Morgan twice: \((\neg A \wedge B) \vee (A \wedge \neg B)\) — which is \(A \oplus B\), already in DNF.

**5.** Put \(A \to (B \wedge C)\) into DNF.
> [!success]- Answer
> One rule and you are done: \(\neg A \vee (B \wedge C)\). Each half is a clause (a single literal, and an AND of two literals), the outer operator is \(\vee\), nothing is nested and no negation sits outside a clause — so it is **already DNF**.
> The truth-table version of the same answer is longer: the true rows are the four with \(A = 0\) plus \((1,1,1)\), i.e. five clauses. Both are correct; DNF is not unique, and the algebra gives the short one. **Moral:** the mechanical route works but is not always the smallest.

**6.** Prove the absorption law the lecture left as homework: \(A \wedge (A \vee B) = A\).
> [!success]- Answer
> \(A \wedge (A \vee B) = (A \wedge A) \vee (A \wedge B) = A \vee (A \wedge B) = A\). (Distributive, idempotent, then the first absorption law.) Alternatively argue by cases on \(B\), as in Part 2.

**7.** Show that \((A \vee B) \wedge (\neg A \vee B) = B\).
> [!success]- Answer
> Distribute: \((A \wedge \neg A) \vee (A \wedge B) \vee (B \wedge \neg A) \vee (B \wedge B)\). The first term is 0; the rest is \(B \wedge (A \vee \neg A \vee 1) = B\). Shorter: it is \((B \vee A) \wedge (B \vee \neg A) = B \vee (A \wedge \neg A) = B \vee 0 = B\).

**8.** Two formulas: \(\varphi_1 = A \to B\), \(\varphi_2 = \neg B\). Are they consistent? Give a satisfying assignment.
> [!success]- Answer
> \(\varphi_1 \wedge \varphi_2 = (\neg A \vee B) \wedge \neg B = \neg A \wedge \neg B\) (distribute and use \(B \wedge \neg B = 0\)). Consistent: \(A = 0, B = 0\).

**9.** The system \(\{A \to B,\ B \to C,\ C \wedge \neg A,\ \neg C\}\) — consistent?
> [!success]- Answer
> No. Conjunct 4 forces \(C = 0\), conjunct 3 forces \(C \wedge \neg A = 1\), which needs \(C = 1\). Contradiction, so the system is **inconsistent**.

**10.** Is \(A \wedge \neg A \wedge B\) in DNF? Satisfiable?
> [!success]- Answer
> Formally yes — it is an OR of one clause of literals. It is unsatisfiable: the clause contains a variable and its negation, so it is \(0\).

**11.** Convert \((P \vee Q) \wedge R\) to DNF.
> [!success]- Answer
> Distribute \(R\): \((P \wedge R) \vee (Q \wedge R)\). Two clauses, which is exactly rows \((1,\cdot,1)\) and \((\cdot,1,1)\).

**12.** A formula in 20 variables is true in exactly 3 assignments. What does its DNF look like, and why is the "up to \(2^{20}\)" warning not the whole story?
> [!success]- Answer
> Three clauses, each pinning all 20 variables (a handful with \(\neg\)). The worst case is \(2^{20}\) clauses, but that only happens for formulas true almost everywhere — and those are exactly the ones that simplify to something tiny, like a single literal.

**13.** Spot the error: *"\(\neg(A \vee B) = \neg A \vee \neg B\), by De Morgan."*
> [!success]- Answer
> The operator did not flip. It is \(\neg A \wedge \neg B\).
