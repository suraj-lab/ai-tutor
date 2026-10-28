---
topic: Analytical Foundations of Data Science (BUCI091H7), Logic 4.1 to 4.2, teaching session prep
lecture: "~/ai-tutor/lectures/BUCI091H7/ (41-Logic-audio, 42-Boolean-Audio)"
---
# Logic: teaching session prep

> Linked with `/link-md`. Lesson plan for topic 4 — [[11 Logic]] (4.1) and [[12 Boolean algebra]] (4.2). Nothing here has been taught yet.

## 1. Where you stand (from [[Analytical Foundations of Data Science/00 Progress]])

Topic 4 needs almost nothing from weeks 1–3. That is the good news: the only prerequisites are *reading a small table carefully* and the Python conditionals you already met in BUCI063H7. The one real risk is a recorded weak spot, not a missing topic.

| Prerequisite | Needed for | Status |
|---|---|---|
| Python `and` / `or` / `not` and their precedence ([[Principles of Programming/03 Conditions]]) | the whole motivation in 4.2; step 14 | 🟡 recorded weak spot: "`and` binds tighter than `or`" |
| The three cases of a linear system ([[04 Systems of linear equations]]) | the "consistent/inconsistent" vocabulary in 4.2 | 🟡 algebra only; the vocabulary is a one-line recap |
| Careful bookkeeping (filling a table without skipping a row) | every truth table | ✅ you did this on the 25/10 Codio set |
| Arithmetic | truth tables and nothing else | ✅ |

> [!warning] Plan for this
> Do **not** put topic 4 behind the week 3 backlog. Logic is self-contained, every question is decidable by hand, and it repairs the `and`/`or` weakness by making the semantics explicit — which then helps the Python work. The probe below decides only how much of Part 1 of [[11 Logic]] can be skipped.

---

## 2. The plan: a dependency graph

Grey = already learned elsewhere. Everything else is topic 4. Each arrow means "you need this to understand that".

```mermaid
graph TD
    classDef pre fill:#eee,stroke:#999,color:#333;
    PY[Python and/or/not and their precedence]:::pre
    SLE[Linear systems: no solution, one, or many]:::pre

    PROP[Proposition: true or false, nothing else]
    CONN[Connectives: and, or, not, implies, xor]
    IMP[Implication: false only when true goes to false]
    SYM[Symbols: variables, 0 and 1, assignment, brackets]
    TT[Truth table: one row per assignment]
    REW[Rewrites: implies as not-or, xor as and-or]
    SYS[System of propositions as one big and]
    SAT[Find a satisfying assignment]

    LAWS[Laws: annulment, identity, idempotent, commutative, associative]
    COMPL[Complement and double negation]
    DIST[Distributive: and over or, and or over and]
    ABS[Absorption]
    DM[De Morgan: pull the negation in, flip the operator]
    SIMP[Simplify a formula by rewriting]
    DNF[DNF: an or of and-clauses]
    ROW[One clause equals one true row]
    HARD[SAT is NP-hard, solvers work in practice]

    PROP --> CONN
    CONN --> IMP
    CONN --> SYM
    CONN --> TT
    IMP --> REW
    CONN --> REW
    TT --> SAT
    SYM --> TT
    TT --> SYS
    SYS --> SAT

    CONN --> LAWS
    LAWS --> COMPL
    LAWS --> DIST
    LAWS --> ABS
    COMPL --> DM
    DIST --> DM
    COMPL --> SIMP
    DM --> SIMP
    DIST --> SIMP
    ABS --> SIMP
    SIMP --> DNF
    DM --> DNF
    DIST --> DNF
    REW --> DNF
    TT --> ROW
    DNF --> ROW
    ROW --> SAT
    SAT --> HARD

    PY --> SYM
    SLE --> SYS
```

Two things the graph makes obvious:

- **The truth table is the hinge.** Both halves of the topic land on it: 4.1 builds it, 4.2 shows you can often skip it (DNF *is* the table, in formula form).
- **DNF needs three separate laws** (double negation, De Morgan, distributive). If any of them is shaky, step 25 collapses — that is why steps 17–19 come first.

---

## 3. Probe: graded questions (use the `quiz` tool)

Binary-search the edge: each prerequisite has an easy question and a harder one. If the easy one is wrong, don't ask the harder one; mark it for a gap-fill. **Don't correct during probing** — a guessed answer that gets corrected is worthless as a signal.

**P1 · Python precedence (the recorded weak spot).** `a = False`, `b = True`, `c = True`. Does the body of `if a and b or c:` run?
- A. yes, because `c` is true ✅  B. no, because `or` is evaluated first  C. no, because `and` is evaluated first  D. TypeError
> [!success]- Why / what a wrong answer reveals
> `and` binds tighter, so the expression is `(a and b) or c` $= (F \wedge T) \vee T = T$. **B** is the actual confusion worth catching: reading it as `a and (b or c)`, which is `False`. **C** reached the right answer by the wrong reason — ask "then why does it run?" before moving on.

**P2 · What is a proposition.** Which of these is **not** a logical proposition?
- A. Octopuses have three hearts  B. Take the next turn right ✅  C. It rains tomorrow  D. My alarm sounds
> [!success]- Why
> B is an imperative: it has no truth value. The others are all true-or-false even when unknown.

**P3 · OR.** $X = 1$, $Y = 1$. What is $X \vee Y$?
- A. 0, because only one of them may be true  B. 1 ✅  C. undefined  D. depends on the order
> [!success]- Why
> Logical $\vee$ is **inclusive**. **A** is the everyday reading of "or" — expected if this is the first contact with formal logic; it is step 4's whole job.

**P4 · Implication (easy).** "If my alarm sounds, then I will be on time." The alarm does **not** sound, and I am on time. Is the statement true?
- A. true ✅  B. false, the prediction wasn't tested  C. neither  D. depends on the day
> [!success]- Why
> Nothing was promised in the case where the alarm didn't sound, so nothing was broken. A false premise makes an implication true.

**P5 · Implication (harder).** Which assignment is the **only** one that makes $X \to Y$ false?
- A. $X = 0, Y = 0$  B. $X = 0, Y = 1$  C. $X = 1, Y = 0$ ✅  D. $X = 1, Y = 1$
> [!success]- Why
> True premise, false conclusion. If P4 and P5 disagree, the rule is memorised as "one true one false" rather than "true implies false" — that distinction is worth a minute.

**P6 · Truth-table size.** How many rows does a truth table for 4 variables need?
- A. 4  B. 8  C. 16 ✅  D. 24
> [!success]- Why
> $2^n = 16$. **B** is the 3-variable answer — the classic off-by-one when counting variables.

**P7 · Reading a formula.** Evaluate $(X \wedge \neg Y) \vee Z$ with $X = 1$, $Y = 1$, $Z = 0$.
- A. 0 ✅  B. 1  C. 2  D. cannot be evaluated
> [!success]- Why
> $(1 \wedge 0) \vee 0 = 0 \vee 0$. **B** usually means $\neg Y$ was ignored or $Y$ was read as 0.

**P8 · De Morgan (probably unknown).** $\neg(A \wedge B)$ equals…
- A. $\neg A \wedge \neg B$  B. $\neg A \vee \neg B$ ✅  C. $A \vee B$  D. $\neg A \wedge B$
> [!success]- Why
> The negation goes in **and** the operator flips. **A** is the error this topic exists to kill; it is expected here and is step 19's target, not a gap-fill.

**P9 · Absorption (probably unknown).** Which is the simplest expression equal to $A \vee (A \wedge B)$?
- A. $A$ ✅  B. $B$  C. $A \wedge B$  D. $1$
> [!success]- Why
> $B$ can never change the outcome. Guessing C or D just tells me you haven't seen it; step 18 proves it by cases.

**P10 · Vocabulary.** A set of statements where **some** assignment makes every statement true is called…
- A. invertible  B. consistent ✅  C. independent  D. diagonal
> [!success]- Why
> The word is borrowed from linear algebra — that is the whole point of the analogy in 4.2 Part 6. **A** means you're reaching for the linear-algebra word; say "the analogue is invertible, the word here is consistent" and move on.

**P11 · XOR (probably unknown).** $X \oplus Y$ is true when…
- A. at least one is true  B. exactly one is true ✅  C. both are true  D. neither is true
> [!success]- Why
> XOR tests whether the two **differ**. Covered in step 12.

**P12 · Decomposition (the lecture's stated learning goal).** "If you use plain flour you need baking powder." With $PF$ = plain flour, $BP$ = baking powder, which formula says this?
- A. $PF \wedge BP$  B. $PF \to BP$ ✅  C. $BP \to PF$  D. $\neg PF \to \neg BP$
> [!success]- Why
> The sentence only constrains the plain-flour case. **A** loses that ("you must use both"), **C** reverses the direction, **D** is the converse-ish trap — it says self-raising flour forbids baking powder, which the friend never said.

**What to do with the results**

| Result | Action |
|---|---|
| P1 wrong or slow | 5-minute brackets drill **before** step 14: write `(a and b) or c` and `a and (b or c)` with values, twice |
| P2 or P3 wrong | no gap-fill — these **are** steps 2–4; teach them as new, don't rush |
| P4 wrong | teach the implication table slowly (step 5) and re-ask P4 at the end of Session A |
| P5 wrong | the same, plus the "where is the left side false?" trick during step 13 |
| P6 or P7 wrong | it's a bookkeeping issue: teach the 1-2-4 block pattern in step 7 and fill one table together |
| P8 or P9 wrong | expected. Note it and continue; they are steps 19 and 18 |
| P10 wrong | 2-minute recap of the three cases from [[04 Systems of linear equations]] before step 21 |
| P11 wrong | expected; step 12 |
| P12 wrong | decomposition is the goal of the whole lecture — step 6 does it one symbol at a time |

---

## 4. Teach: the arc, one step at a time

Style rules from [[Analytical Foundations of Data Science/00 Progress]] and the learning philosophy (`config/learning-philosophy.md`): **concrete example first**, one step per message, split an expression into its parts, cite the lecture timestamp, mark anything not in the lecture, short chat messages (depth goes in the notes), practise first and check after.

> [!tip] The cycle for every row below
> **Predict → teach → check**, per `skills/teach/SKILL.md`. The *Predict* column is posed as its own turn **before** the teaching, and gets resolved out loud afterwards ("you predicted X, it is Y, here is why"). Then teach the one move. Then *Check* with the `quiz` tool: one question, after the explanation, never during it. Ask how sure you were, in prose. A lucky right answer counts for nothing; a wrong answer on an honest check means repair and re-teach, not move on.
>
> Predictions are deliberately guessable from what you already know — that is what makes them diagnostic. Getting one wrong is the useful outcome.

### Session A: 4.1 propositions and truth tables ([[11 Logic]])

| # | Step | Concrete example first | Predict (own turn, before teaching) | The one move | Check (after teaching) | Source |
|---|---|---|---|---|---|
| 1 | Why formalise at all | the three friends' pancake advice | Three friends gave rules. Guess: can all three be satisfied at once? | a plain-English sentence with a connective is hiding smaller sentences | "In friend 2's sentence, which two statements are joined, and by what word?" | 00:00:43–00:02:05 |
| 2 | What counts as a proposition | "Take the next turn right", "Do we have milk?", "This sentence is false" | Which of these could be false: *take the next turn right*, or *the alarm sounds*? | true or false only; imperatives and questions have no truth value; self-reference is out | "Is *the bus is late* a proposition? Is *wait for the bus*?" (practice 1) | 00:02:05–00:04:16 |
| 3 | Simple vs compound | the octopuses sentence | Guess whether the truth of *A and B* depends on anything besides A and B. | a compound proposition = simple propositions + connectives, and its truth value comes from *only* those two things | "Name the two simple propositions in *it rains or it snows*." | 00:04:22–00:06:14 |
| 4 | $\wedge$ and $\vee$ in words | "it rains or it snows" | It rains **and** snows. Is *it rains or it snows* true? | $\wedge$ needs both; $\vee$ needs at least one — **inclusive** | "Both true: is $X \vee Y$ true?" (re-ask P3) | 00:06:14–00:07:02 |
| 5 | Implication in words | "if my alarm sounds, then I will be on time" | The alarm never went off and I was late. Was the promise broken? | false in exactly one case: premise true, conclusion false | "The alarm never went off and I was late. Broken promise?" (re-ask P4) | 00:07:02–00:08:23 |
| 6 | The abstraction | (alarm $\wedge$ underground) $\to$ on time | Guess how many symbols you need to write *if A and B then C*. | three moves: abbreviate, parenthesise, replace by variables | "Write *if A and B then C* in symbols." | 00:08:23–00:13:02 |
| 7 | Truth tables for $\wedge$, $\vee$, $\neg$ | the 4-row tables | Guess how many rows a table needs for 3 variables. | $2^n$ rows, 1-2-4 block pattern, and a column for **every** sub-expression including negated variables | "How many rows for 3 variables, and what is the first variable's column?" | 00:13:02–00:18:35 |
| 8 | Evaluate one formula | $\psi = (X \vee Y) \wedge (X \vee Z)$ with the lecture's two assignments | Guess: with $X{=}0, Y{=}1, Z{=}0$, is $(X \vee Y) \wedge (X \vee Z)$ true? | work inside-out; the brackets decide the order | learner does $\psi$ with $X = 0, Y = 0, Z = 1$ | 00:15:34–00:17:35 |
| 9 | The implication rewrite | $X \to Y$ beside $\neg X \vee Y$ | Guess: can you write *if A then B* using only $\wedge$, $\vee$, $\neg$? | they agree on every row, so they are the same statement | "Which row of $\neg X \vee Y$ is 0?" | 00:19:05–00:21:22 |
| 10 | Three connectives are enough | $\neg(A \wedge B)$ written with $\wedge \vee \neg$ | Guess the smallest set of connectives that can express all the others. | $\{\wedge, \vee, \neg\}$ expresses everything else | "Rewrite $A \to B$ using only $\neg$ and $\vee$." | 00:21:22–00:21:39 |
| 11 | A truth table as an equivalence proof | $\neg X \vee Y$ beside $X \to Y$ | Guess how you *prove* two formulas mean the same thing, without intuition. | identical columns ⇒ logically equivalent | learner builds the 4-row table (note practice 8) | 00:21:39–00:25:17 |
| 12 | XOR | "one or the other, not both" | Guess what $\neg(X \oplus Y)$ equals: $X = Y$, $X \neq Y$, $X \wedge Y$, or $X \vee Y$? | true iff the two **differ**; $(X \wedge \neg Y) \vee (\neg X \wedge Y)$ | "$X = 1, Y = 1$: what is $X \oplus Y$?" (re-ask P11) | 00:25:17–00:27:04 |
| 13 | The pancake system | $PF, BP, H$ | Three pieces of advice, 8 possible recipes. Guess how many satisfy all three. | 8 rows in the block pattern; the all-true row **is** a recipe | the three recipes, in words, without the table | 00:27:04–00:34:04 |

### Session B: 4.2 Boolean algebra and DNF ([[12 Boolean algebra]])

| # | Step | Concrete example first | Predict (own turn, before teaching) | The one move | Check | Source |
|---|---|---|---|---|---|
| 14 | The same logic in three languages | Python `if`, SQL `WHERE`, a pandas mask | Guess what Python's `if a and b or c` and a SQL `WHERE` clause have in common. | all three reduce to $(X \wedge Y) \vee Z$ | "Which part of `a and b or c` is the $X \wedge Y$?" (re-ask P1) | 00:00:46–00:02:27 |
| 15 | The ordinary laws | annulment, identity, idempotent, commutative, associative | Guess: does $A \vee 1$ depend on $A$ at all? | read each one off the $\vee$ / $\wedge$ truth table | "Why is $A \wedge 0 = 0$, in one line?" | 00:02:42–00:08:16 |
| 16 | Complement and double negation | $A \vee \neg A$, $\neg\neg A$ | Guess: is $\neg\neg\neg A$ equal to $\neg A$ or to $A$? | one of a pair is always true; only **pairs** of negations cancel | "Is $\neg\neg\neg A$ equal to $\neg A$ or to $A$?" | 00:06:36–00:07:41 |
| 17 | Distributive, both ways | $A \wedge (B \vee C)$ beside the arithmetic version | Guess: can you distribute $\wedge$ over $\vee$ **and** $\vee$ over $\wedge$? | $\wedge$ and $\vee$ are **symmetric** here; arithmetic's $+$ and $\cdot$ are not | "Why can't you do that with numbers?" | 00:11:44–00:12:34 |
| 18 | Absorption | $A \vee (A \wedge B)$ | Guess what $A \vee (A \wedge B)$ simplifies to. Why can't $B$ matter? | case-split on $B$: both cases give $A$ | learner proves $A \wedge (A \vee B) = A$ (note practice 6) | 00:13:00–00:14:29 |
| 19 | De Morgan | $\neg(A \vee B)$ | Guess: does $\neg(A \wedge B)$ equal $\neg A \wedge \neg B$? | distribute the $\neg$ **and** flip the operator | verify with a 4-row table (note practice 3) | 00:14:29–00:15:28 |
| 20 | Simplify one formula end to end | $\neg(\neg(X \vee \neg Y) \vee \neg(Y \vee X))$ | Two variables, four negations. Guess what this formula is worth: $0$, $1$, $X$ or $Y$? | outer $\neg$ first, then inward, then factor the repeated variable | "Where did $Y$ go?" | 00:15:28–00:18:43 |
| 21 | Systems become one formula | the three friends again | Guess: are three formulas to satisfy at once harder than one? | $\wedge$ them all; consistent/inconsistent vocabulary | "Why is there no separate theory of systems?" | 00:19:34–00:21:40 |
| 22 | The pancake system algebraically | the same three formulas | Guess what shape the algebra will produce, and which variable drops out. | remove $\to$, De Morgan, factor, complement | read the two clauses back into recipes | 00:21:40–00:27:28 |
| 23 | DNF | $(\neg PF \wedge \neg H) \vee (BP \wedge \neg H)$ | Guess what shape of formula would let you *read* the recipes off directly. | or of and-clauses: flat clauses, no outer $\neg$, no nesting | "Is $\neg(A \wedge B) \vee C$ in DNF?" | 00:29:55–00:32:05 |
| 24 | A clause is a row | the three all-true pancake rows | Guess: a formula is true in 3 of 16 rows. How many clauses in its DNF? | one-to-one between clauses and satisfying assignments | "Formula true in 3 of 16 rows: how many clauses?" | 00:31:08–00:33:27 |
| 25 | The three rewrite rules | any formula | Guess which single law turns an *and of ors* into an *or of ands*. | double negation, De Morgan inward, distribute $\wedge$ over $\vee$ | do the note's Part 9 steps 1–3 alone | 00:32:05–00:34:19 |
| 26 | The example that collapses to false | $\neg(\neg(a \to b) \vee \neg(a \wedge \neg b))$ | Guess what a clause containing $A \wedge \neg A$ reduces to. | a clause containing a variable and its negation is $0$ | "What does $0$ mean for the system?" | 00:34:19–00:38:03 |
| 27 | Why anyone uses this | a formula with 10 000 variables | Guess: easy or hard to satisfy a formula with 100 variables? | NP-hard in general, SAT solvers fine in practice | "A truth table for 30 variables: how many rows?" | 00:38:05–00:39:14 |

After each session: run the matching **Practice** section from the lecture note (learner first, then reveal), and update [[Analytical Foundations of Data Science/00 Progress]].

**Sequencing note.** Stop after step 13 unless the pancake table was clean. Session B's steps 20 and 22 are the hardest in the topic; going in with a shaky implication column makes them hopeless.

---

## 5. Where this will probably go wrong

| Trap | Where | What to do |
|---|---|---|
| Reading $\vee$ as exclusive | Step 4 | the both-true row, out loud: "it rains **and** snows — was the forecast wrong?" |
| $0 \to 0$ marked false | Step 5 | the promise reading; then re-ask P4 after step 13 |
| Filling an implication column by memory | Steps 5, 13, 22 | use the lecturer's rule: mark every row where the **left side is false** as 1, then check only the rest |
| Losing brackets when symbolising | Step 6 | write them even when "obvious"; the lecture does |
| Missing rows, or an invented row order | Step 7 | 1-2-4 block pattern, every time |
| Forgetting the negated-variable columns | Step 7 | negating in your head on every row is where the errors come from |
| De Morgan without flipping the operator | Step 19 | say the rule with the flip in the sentence |
| Distributing $\vee$ over $\wedge$ on the way to DNF | Steps 23, 25 | only $\wedge$ over $\vee$ moves you toward DNF |
| Cancelling **three** negations | Step 16 | only pairs cancel; $4$ negations is two pairs |
| Nesting brackets inside a clause | Step 23 | a clause is flat; rewrite with De Morgan first |
| Treating DNF as the final answer | Step 23 | the blow-up ($2^n$ clauses) is the reason to simplify after |
| `not a and b` in Python when `not (a and b)` was meant | Steps 14, 19 | brackets after `not`; this is the same De Morgan mistake in code |

### Slips in the recordings to point out (so the learner isn't confused by the video)

- **4.1, 00:19:51–00:20:00:** the transcript reads "the only combination really is if we have false implies true … this whole thing is false". The one false row is **true $\to$ false**; the printed table is right. Treat it as an audio slip (re-listen at 00:19:40 if it matters).
- **4.1, 00:15:34:** "we have X or Y and X or Z as two sub-formulas" — the spoken form flattens the brackets. Always write them.
- **4.2, 00:11:54:** the arithmetic comparison comes out as "a b plus c is equal to a b plus b c"; the law being contrasted is $a(b + c) = ab + ac$.
- **4.2, 00:16:55:** he corrects his own slide — "sorry, that should have been an *or*". The correction is right, the slide operator is not.
- **4.2, 00:23:30–00:27:12:** the narration swaps which literal is factored and which side of the substitution is negated. The final formula is correct (checked on all 8 rows); follow [[12 Boolean algebra]] Part 7's chain, not the audio.
- **4.2, 00:24:37:** "sorry, should be three here" — another slide correction mid-sentence.

---

## 6. Visuals to generate during the session

Per the tutor design: write each with the `diagram` subagent, then verify with `diagram-check` before showing. Not generated yet.

| # | Diagram | For step |
|---|---|---|
| 1 | Four-way decision sketch: has a truth value? → proposition / imperative / question / self-reference | 2 |
| 2 | One grid holding the $\wedge$, $\vee$, $\neg$, $\to$ tables, with implication's single false row in red | 4–5 |
| 3 | The 1-2-4 block pattern drawn under a 3-variable table, blocks shaded alternately | 7, 13 |
| 4 | The pancake table with rows 2, 4, 8 shaded and the three recipes written to the right | 13 |
| 5 | Flow chart of the simplification: original → De Morgan → factor → $X$, with the vanishing variable circled as it disappears | 20 |
| 6 | Two panels side by side: arithmetic distribution works one way only; Boolean both ways | 17 |
| 7 | De Morgan: a $\neg$ outside a bracket, arrows pushing it inward, the operator flipping as they pass | 19 |
| 8 | Truth-table rows with arrows to the matching DNF clauses (three rows → three clauses) | 23–24 |
| 9 | Gate view: $X$, $Y$ into $\wedge$ / $\vee$ / $\neg$ gates; $\neg X \vee Y$ drawn as an OR with an inverter on one input | 9 |

---

## 7. Analogies that fit your "physics welcome" preference

*(None of these are in the lectures; use them after the maths is clear.)*
- **Gates.** $\wedge$, $\vee$, $\neg$ are literally AND/OR/NOT gates. $\neg X \vee Y$ is an OR with an inverter on one leg — which is why the implication is "free" in hardware.
- **De Morgan is a fabrication rule.** It is the reason a chip factory can build everything from NAND gates alone: you can always push the inversions to the inputs. *(Worth mentioning because it turns a symbol-pushing rule into a physical fact.)*
- **Vacuous truth as an instrument spec.** "If the coolant exceeds 100 °C, the valve opens" can only be violated on a run that exceeded 100 °C. A cold run satisfies the spec trivially. This is the $0 \to$ anything row.
- **DNF as an answer key.** One clause per correct row. Writing a DNF *is* transcribing the marking scheme.
- **Absorption as a dead branch.** A switch in parallel with a branch it can never affect: cut the branch, the circuit behaviour is identical. That is exactly what circuit minimisation does with larger rules (Karnaugh maps — **not** in this lecture).
- **SAT solvers as constraint propagation.** Solving a Boolean formula feels like Sudoku: propagate what is forced, branch only when stuck. The lecture's honest point is that the worst case is exponential and the engineering still works (00:38:24).

---

## 8. Open items to check against the slides

- **4.1:** the eight-row pancake table is recomputed in [[11 Logic]] and checked in Python; the row order follows the lecturer's stated pattern ($H$ alternating, $BP$ in twos, $PF$ in fours). If the slide shows a different column order, that alone is worth knowing.
- **4.2:** both worked formulas are reconstructions (the audio loses the symbols): $\neg(\neg(X \vee \neg Y) \vee \neg(Y \vee X)) = X$ and $\neg(\neg(a \to b) \vee \neg(a \wedge \neg b)) = 0$. Verified by brute force, but the *intermediate* steps are mine. Confirm against the slides.
- **4.2:** the pancake algebra chain in [[12 Boolean algebra]] Part 7 is mine; the lecture's end formula is not.
- **Terminology:** the lectures use $1/0$ rather than $\top/\bot$, and say "clause" without ever saying "literal". If the slides or the problem sheets use the other vocabulary, teach their words as synonyms.
- **Not in the recordings I have:** CNF, Karnaugh maps, resolution, and any 4.3 lecture. If a 4.3 is posted, add it as note 14 and extend this plan.

## Next
- Start with the probe in section 3, then Session A.
- Back to [[Analytical Foundations of Data Science/00 Progress]].
