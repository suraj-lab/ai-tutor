---
topic: Analytical Foundations of Data Science (BUCI091H7), Logic 4.1, propositions and Boolean connectives
lecture: "~/ai-tutor/lectures/BUCI091H7/41-Logic-audio_default.txt"
---
# Logic

**The question:** friends give you advice in plain English ("if you use plain flour you need baking powder"). How do you work out whether *all* of it can be satisfied at once?
**The answer:** turn each sentence into a **logical proposition** with variables for the simple statements and **connectives** for the glue. Every connective is defined by a **truth table**, so "does an assignment exist that makes all of this true?" becomes mechanical: write a truth table with one row per assignment and look for the row that is all 1s.

> [!tip] The one idea
> A **simple proposition** is true or false; nothing else. A **compound proposition**'s truth value follows *only* from its parts and the connectives between them — which means the meaning of the English sentence drops out and only the **shape** matters. Get the shape into symbols and you can compute.
> The one connective people get wrong: **implication is false only when the first part is true and the second is false.** \(X \to Y \equiv \neg X \lor Y\).

---

## Part 1 — What counts as a proposition (00:00:00–00:04:16)

Learning goals stated at the start (00:00:16): decompose a proposition into simple propositions and connectives, recall how the operators are defined, and use a truth table to find a **satisfying assignment**.

> [!tip] Definition: logical proposition (00:02:11)
> A **logical proposition** is a statement that can only be **true or false**.

| Statement | Proposition? | Why |
|---|---|---|
| Octopuses have three hearts and their blood is blue | ✅ | either true or false, whether or not we know which |
| I cannot stand jellied eel | ✅ | needs a "who is I", but is still true-or-false |
| It either rains or snows tomorrow | ✅ | unknown today, but not both-true-and-false |
| There exists extraterrestrial life in the Milky Way | ✅ | we have no clue, and it is still one or the other |
| If my alarm sounds, then I will be on time | ✅ | a prediction, so it has a truth value |
| Take the next turn right | ❌ | **imperative** — tells you to do something, no truth value |
| Do we have milk in the fridge? | ❌ | **question** — asks for information, doesn't provide it |
| This sentence is false | ❌ | **self-referential paradox** |

> [!warning] The liar paradox (00:03:33–00:04:16)
> "This sentence is false" has the *form* of a proposition but no consistent truth value: assume it is true and it says it is false; assume it is false and what it says is true. Both branches contradict. The lecture excludes anything self-referential.

---

## Part 2 — Simple and compound propositions (00:04:22–00:06:14)

> [!tip] Definition
> - **Compound proposition:** contains smaller propositions inside it, and it does so *because* of a **logical connective** (`and`, `or`, `if … then`).
> - **Simple proposition:** no connectives.

Example (00:05:00): *"Octopuses have three hearts **and** their blood is blue"* is compound —

| Simple proposition | Connective |
|---|---|
| \(P\): octopuses have three hearts | \(\wedge\) |
| \(Q\): octopuses have blue blood | |

> [!tip] Where a compound proposition's truth value comes from (00:05:48)
> Two things only: the truth values of the simple propositions inside it, and the connectives joining them. Nothing else.

---

## Part 3 — The connectives in words (00:06:14–00:08:23)

**AND** (00:06:14): the whole statement is true only if **both** parts are true.

**OR** (00:06:27): true if **either** part is true.

> [!warning] Logical OR is **inclusive** (00:06:38–00:07:02)
> Everyday "or" usually means *one or the other, not both*. In logic \(X \lor Y\) is also true when **both** are true ("it rains and snows tomorrow" still satisfies "it rains or it snows"). The exclusive reading has its own operator, XOR, in Part 8. **This is a real slip generator:** in a program `if a == 1 or a == 2` never means anything different, but when you *read* a formula back into English you must not add "but not both".

**IMPLICATION** (00:07:02–00:08:23), \(X \to Y\), "if the alarm sounds then I will be on time":

| Alarm sounds (X) | I'm on time (Y) | \(X \to Y\) | Reading |
|---|---|---|---|
| true | true | **true** | prediction kept |
| true | false | **false** | prediction broken |
| false | false | **true** | no promise was made |
| false | true | **true** | no promise was made |

> [!tip] Why false \(\to\) anything is true
> You only made a prediction *in the case that X happens*. If X doesn't happen, you promised nothing, so the sentence cannot have been broken — so it is not false, hence true. The lecturer calls this "a little counterintuitive … but an important thing to understand about implications" (00:08:03).

---

## Part 4 — Formal notation: Boolean algebra (00:08:23–00:13:02)

Motivation for symbols (00:08:23): language is ambiguous. Logic is "the study of propositions and their relations in the abstract" (00:08:42) — what matters is the **shape**, not the words.

The three-step abstraction:

1. Abbreviate each simple proposition, and replace the words by symbols:
   *"if my alarm sounds **and** the underground runs, **then** I will be on time"* \(\;\Rightarrow\;\) (alarm ∧ underground) → on time
2. Add parentheses to fix the order of operations — in English that job is done by grammar, in symbols you have to write it (00:10:13).
3. Replace the sentences by **variables**, because each one is only ever true or false (00:10:21).

> [!tip] Definition: Boolean formula (00:11:02)
> A formula is built from
> - **variables** — uppercase \(A, B, C, \dots\), each taking exactly two values: **1 = true**, **0 = false**;
> - **constants** — 1 and 0 on their own;
> - **logical operators** — to be memorised (Parts 5–8);
> - **parentheses** — to fix the order.
>
> Whole sub-formulas are often written with Greek letters (\(\varphi\), \(\psi\)), so a formula can have formulas inside it. Give an **assignment** (a value for every variable) and you can evaluate the whole thing (00:12:07).

| Connective | Symbol | Read as | Also written as |
|---|---|---|---|
| AND | \(\wedge\) | conjunction | `&`, `·`, `&&` |
| OR | \(\lor\) | disjunction | `\|`, `+`, `\|\|` |
| NOT | \(\neg\) | negation | `~`, `!`, \(\bar{X}\) |
| IMPLIES | \(\to\) | implication | \(\Rightarrow\), \(\supset\) |
| XOR | \(\oplus\) | exclusive or | \(\veebar\) |

> [!warning] Notational anarchy (00:12:31)
> Mathematical logic, philosophy, and electronic engineering all use different symbols for the same connectives. When you read an outside source, check its symbol table first.

**Mnemonics from the lecture:** \(\wedge\) is the A of "and" with the bar across it; \(\lor\) is like **vel**, Latin for "or" (00:14:35–00:14:54).

---

## Part 5 — Truth tables for \(\wedge\), \(\lor\), \(\neg\), and one worked evaluation (00:13:02–00:18:35)

| \(X\) | \(Y\) | \(X \wedge Y\) | \(X \lor Y\) |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 0 | 1 | 0 | 1 |
| 1 | 0 | 0 | 1 |
| 1 | 1 | 1 | 1 |

> [!tip] \(\wedge\) and \(\lor\) are **binary**; \(\neg\) is **unary** (00:17:35)
> \(\wedge\) and \(\lor\) combine two things (variables *or* whole sub-formulas — the definition doesn't change). \(\neg\) acts on a single thing and simply **swaps** true and false.

### Worked example: evaluate \(\psi = (X \lor Y) \wedge (X \lor Z)\) (00:15:34)

The structure fixes the order: the two \(\lor\)s are inside their brackets, the \(\wedge\) joins the brackets.

**Assignment 1:** \(X = 0, Y = 1, Z = 0\)

\[
(\underbrace{0 \lor 1}_{1}) \wedge (\underbrace{0 \lor 0}_{0}) = 1 \wedge 0 = \mathbf{0}
\]

**Assignment 2:** \(X = 1, Y = 0, Z = 0\)

\[
(\underbrace{1 \lor 0}_{1}) \wedge (\underbrace{1 \lor 0}_{1}) = 1 \wedge 1 = \mathbf{1}
\]

So \(\psi\) is **false** under the first assignment and **true** under the second. One formula, two assignments, two answers — which is exactly why you need the whole table (Part 7).

---

## Part 6 — Implication, and the fact that you only need three connectives (00:19:05–00:21:22)

| \(X\) | \(Y\) | \(X \to Y\) |
|---|---|---|
| 0 | 0 | 1 |
| 0 | 1 | 1 |
| 1 | 0 | **0** |
| 1 | 1 | 1 |

> [!tip] The rewrite rule (00:20:48)
> \[
> X \to Y \;\equiv\; \neg X \lor Y
> \]
> "Either X is false, or Y is true." The two expressions look nothing alike but agree on every assignment — they are **logically equivalent**.

> [!tip] Three connectives are enough (00:21:22)
> Implication is not strictly necessary: anything expressible with \(\to\) (and \(\oplus\), see Part 8) is expressible with \(\{\wedge, \lor, \neg\}\) alone. The lecturer keeps \(\to\) only because it is a convenient shorthand for a shape that comes up constantly.

---

## Part 7 — Truth tables as an equivalence checker (00:21:39–00:25:17)

Because each variable has **two** values, "check every assignment" is a finite job for Boolean formulas — unlike numeric algebra (00:22:02).

> [!tip] How to build the table so you don't miss a row (00:22:50)
> - Rightmost variable: alternate \(0, 1, 0, 1, \dots\)
> - Next one left: two 0s, then two 1s, repeat
> - Next one left: four 0s, then four 1s, repeat
> - Each variable doubles the block length, so \(n\) variables give \(2^n\) rows.
>
> Then add a column for every sub-expression, including **negated variables** (00:23:21) — writing \(\neg X\) once as a column is cheaper than negating \(X\) in your head on every row.

### Checking \(\neg X \lor Y \equiv X \to Y\) (00:23:31–00:25:06)

| \(X\) | \(Y\) | \(\neg X\) | \(\neg X \lor Y\) | \(X \to Y\) |
|---|---|---|---|---|
| 0 | 0 | 1 | 1 | 1 |
| 0 | 1 | 1 | 1 | 1 |
| 1 | 0 | 0 | 0 | 0 |
| 1 | 1 | 0 | 1 | 1 |

The two right-hand columns are identical, so the expressions are logically equivalent. "If you have larger expressions it's often not that obvious" (00:25:07).

---

## Part 8 — XOR, the everyday "or" (00:25:17–00:27:04)

> [!tip] Definition
> \(X \oplus Y\) is true when **exactly one** of \(X, Y\) is true: "do these two take **different** truth values?" (00:26:07)

| \(X\) | \(Y\) | \(X \oplus Y\) |
|---|---|---|
| 0 | 0 | 0 |
| 0 | 1 | 1 |
| 1 | 0 | 1 |
| 1 | 1 | **0** |

> [!tip] Rewriting XOR with the three basics (00:26:26)
> \[
> X \oplus Y \;\equiv\; (X \wedge \neg Y) \lor (\neg X \wedge Y)
> \]
> "X true and Y not true, **or** X not true and Y true." Long, which is precisely why \(\oplus\) is worth having.

---

## Part 9 — The pancake example (00:27:04–00:34:04)

Three ingredients are binary decisions, so three variables:

| Variable | True means | False means |
|---|---|---|
| \(PF\) | plain flour | self-raising flour |
| \(BP\) | baking powder | no baking powder |
| \(H\) | honey | sugar |

The friends' advice, in symbols:

| Friend | Words | Formula |
|---|---|---|
| 1 | if you use plain flour you need baking powder | \(PF \to BP\) |
| 2 | I never use honey and baking powder together | \(\neg (H \wedge BP)\) |
| 3 | if you use self-raising flour, don't use honey | \(\neg PF \to \neg H\) |

**Goal:** an assignment making all three true at once.

### The table (8 rows, following the pattern from Part 7)

| # | \(PF\) | \(BP\) | \(H\) | \(\neg PF\) | \(\neg H\) | \(PF \to BP\) | \(\neg(H \wedge BP)\) | \(\neg PF \to \neg H\) | all three? |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 0 | 1 | 1 | 0 | 1 | 1 | 0 | |
| 2 | 0 | 0 | 0 | 1 | 1 | 1 | 1 | 1 | ✅ |
| 3 | 0 | 1 | 1 | 1 | 0 | 1 | 0 | 0 | |
| 4 | 0 | 1 | 0 | 1 | 1 | 1 | 1 | 1 | ✅ |
| 5 | 1 | 0 | 1 | 0 | 0 | 0 | 1 | 1 | |
| 6 | 1 | 0 | 0 | 0 | 1 | 0 | 1 | 1 | |
| 7 | 1 | 1 | 1 | 0 | 0 | 1 | 0 | 1 | |
| 8 | 1 | 1 | 0 | 0 | 1 | 1 | 1 | 1 | ✅ |

> [!tip] The trick that fills an implication column fast (00:30:20)
> Ask **"where is the left-hand side false?"** Those rows are 1 with no further thought. Only the remaining rows need the right-hand side checked.

**Three recipes satisfy all three friends** (00:33:02):

| # | Flour | Baking powder | Sweetener |
|---|---|---|---|
| 2 | self-raising | no | sugar |
| 4 | self-raising | yes | "extra fluffy" |
| 8 | plain | yes | sugar |

> [!warning] Column 8 is easy to get wrong by hand
> \(\neg PF \to \neg H\) with \(PF = 0, H = 1\) (rows 1 and 3): the premise \(\neg PF\) is true and the conclusion \(\neg H\) is false, so the implication is **0**. Rows 1 and 3 are the only places friend 3 is broken — the other 6 rows are all 1.

> [!note] Checked in Python
> ```python
> from itertools import product
> f1 = lambda pf, bp, h: (not pf) or bp
> f2 = lambda pf, bp, h: not (h and bp)
> f3 = lambda pf, bp, h: pf or (not h)        # notPF -> notH
> [r for r in product([0,1], repeat=3) if all(f(*r) for f in (f1, f2, f3))]
> # [(0, 0, 0), (0, 1, 0), (1, 1, 0)]
> ```

---

## The connectives on one card

| | true when | false when | rewrite |
|---|---|---|---|
| \(X \wedge Y\) | both true | either false | — |
| \(X \lor Y\) | at least one true | both false | — |
| \(\neg X\) | \(X\) false | \(X\) true | \(\neg\neg X = X\) |
| \(X \to Y\) | \(X\) false **or** \(Y\) true | \(X\) true, \(Y\) false | \(\neg X \lor Y\) |
| \(X \oplus Y\) | they differ | they agree | \((X \wedge \neg Y) \lor (\neg X \wedge Y)\) |

---

> [!warning] Common slips
> - **Reading \(\lor\) as exclusive.** In logic both-true still counts. Only \(\oplus\) excludes it.
> - **Marking \(0 \to 0\) as false.** An implication is false in exactly one row: true premise, false conclusion.
> - **Reading "if \(A\) then \(B\)" as "\(A\) and \(B\)".** The sentence constrains only what happens when \(A\) holds; it never requires \(A\). Read as a conjunction, "if you break the vase you pay" would demand that you break the vase.
> - **Negating an implication by negating its parts.** \(\neg(A \to B)\) is \(A \wedge \neg B\) — the premise happened and the conclusion didn't. \(\neg A \wedge B\) breaks the *reversed* implication, not this one.
> - **Treating "this sentence is false" as a proposition.** Self-reference is out of scope; it has no truth value.
> - **Calling an order a proposition.** Imperatives and questions have no truth values.
> - **Dropping the parentheses.** \((X \lor Y) \wedge Z\) and \(X \lor (Y \wedge Z)\) are different formulas. Write them.
> - **Forgetting that \(\neg\) binds tighter than \(\wedge\), which binds tighter than \(\lor\).** The lecture parenthesises everything, so do the same until it's automatic.
> - **Missing combinations in a truth table.** Three variables need 8 rows; use the 1-2-4 block pattern instead of inventing an order.
> - **Forgetting the negated-variable columns.** Then you negate in your head on every row and make errors.
> - **Confusing the variable with its English meaning.** \(PF = 0\) means *self-raising flour*, not "no flour".

> [!note] Not from the lecture — this is the same thing you already met in Python (BUCI063H7)
> - `and` \(\leftrightarrow \wedge\), `or` \(\leftrightarrow \lor\), `not` \(\leftrightarrow \neg\). Python's `or` is the **inclusive** one, exactly like \(\lor\).
> - Python has a precedence order — `not` > `and` > `or` — which is the source of your recorded weak spot ("`and` binds tighter than `or`"). In a truth table there is no precedence: parenthesise, then evaluate inside-out.
> - `X != Y` is exactly \(X \oplus Y\) for Booleans.
> - `if A and B or C` means `(A and B) or C`, i.e. the shape \((X \wedge Y) \lor Z\) that opens lecture 4.2.

---

## Practice

**1.** Which of these are logical propositions? (a) *The bus leaves at 8.* (b) *Please close the door.* (c) *7 is prime.* (d) *Is it raining?* (e) *This statement cannot be proved.*
> [!success]- Answer
> (a) ✅ (b) ❌ imperative (c) ✅ (d) ❌ question (e) ❌ self-referential (the truth-teller's cousin of the liar paradox).

**2.** Decompose *"either the file exists or it can be created"* into simple propositions and a connective. Is the whole thing true when both parts are true?
> [!success]- Answer
> \(A\): the file exists. \(B\): the file can be created. Formula \(A \lor B\). Yes — \(\lor\) is inclusive, so both-true satisfies it.

**3.** Evaluate \((A \lor B) \wedge \neg C\) with \(A = 0, B = 1, C = 1\).
> [!success]- Answer
> \((0 \lor 1) \wedge \neg 1 = 1 \wedge 0 = \mathbf{0}\).

**4.** Evaluate \(A \to (B \wedge C)\) with \(A = 1, B = 1, C = 0\).
> [!success]- Answer
> \(B \wedge C = 0\), so \(1 \to 0 = \mathbf{0}\).

**5.** Evaluate \(A \to (B \wedge C)\) with \(A = 0, B = 0, C = 0\). Did the second half matter?
> [!success]- Answer
> \(\mathbf{1}\). The right-hand side never mattered: a false premise makes the implication true.

**6.** Rewrite \(A \to \neg B\) using only \(\wedge, \lor, \neg\).
> [!success]- Answer
> \(\neg A \lor \neg B\). Then note by De Morgan that this is also \(\neg (A \wedge B)\) — but De Morgan is lecture 4.2.

**7.** Fill the column \(A \oplus (A \wedge B)\) for all four assignments. What simpler expression is it?
> [!success]- Answer
> \(A{=}0,B{=}0\): \(0 \oplus 0 = 0\). \(0,1\): \(0\). \(1,0\): \(1 \oplus 0 = 1\). \(1,1\): \(1 \oplus 1 = 0\). The column is \(0,0,1,0\), which is \(A \wedge \neg B\).

**8.** Write the truth table for \(\neg (A \lor B)\) and for \(\neg A \wedge \neg B\). What do you notice?
> [!success]- Answer
> Both give \(1,0,0,0\). They are identical — that is one of De Morgan's laws, proved in [[12 Boolean algebra]].

**9.** A tool says: *"if the queue is empty, the job fails"*. Model it, then state in words when the tool's statement is false.
> [!success]- Answer
> \(E \to F\). False only when \(E = 1\) and \(F = 0\): the queue **was** empty and the job did **not** fail. Every run where the queue was non-empty counts as the statement being true, whether or not the job failed.

**10.** Model the three friends' advice from the lecture and say, without a table, why *plain flour + no baking powder + honey* is rejected.
> [!success]- Answer
> \(PF \to BP\) is false there (friend 1 broken), and friend 3's \(\neg PF \to \neg H\) is irrelevant (its premise is false). \(0\) in any conjunct kills the conjunction.

**11.** You have 4 variables. How many rows does the truth table need, and what are the first six rows of the leftmost variable's column?
> [!success]- Answer
> \(2^4 = 16\) rows. The leftmost variable runs in blocks of \(2^{4-1} = 8\): eight 0s, then eight 1s — so the first six entries are all \(0\).

**12.** Spot the error: *"\(X \to Y\) is false when \(X\) is false, because the conclusion was never reached."*
> [!success]- Answer
> Backwards. A false premise makes the implication **true**: nothing was promised. The only false case is \(X = 1, Y = 0\).
