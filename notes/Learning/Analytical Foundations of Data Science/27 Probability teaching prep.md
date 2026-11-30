---
topic: Analytical Foundations of Data Science (BUCI091H7), Statistics 2 (probability) lesson sequence
lecture: "lectures/BUCI091H7/Sec 2_{1,2,3,4}_default.txt"
status: prepared, diagnostic and lessons not started
---
# Probability: ten lessons

**The question:** how do you put a number on "how likely", combine those numbers for "not", "or", "and" and "given", and turn "how often does the test catch it?" into "how likely is it, now that the test says yes?"
**The answer:** build it in order: list the outcomes, share 1 between them, learn the four combining rules, read them off a table of counts, draw them as a tree, then run the tree backwards (Bayes). Counting tools come last, because they only feed the classical approach.

> [!tip] The one idea
> **Every probability is "how many of these, out of how many of those?"** Most mistakes in this topic come from the wrong "those". Name the whole before you divide: everyone (marginal, joint), or only the cases you already know about (conditional).

This is **prepared lesson material**, not a report of lessons delivered. No progress record has been changed. The prompts and checks are new; the topics and times come from the recordings. It follows `config/learning-philosophy.md`: plain words first, one operation per message, real numbers, "check with a number".

Source notes: [[23 Probability basics]] (2.1), [[24 Rules of probability]] (2.2), [[25 Contingency tables and tree diagrams]] (2.3), [[26 Bayes theorem and counting]] (2.4).

## Part 1 — Route and how to use it

```mermaid
flowchart TD
    P["Probe: fractions, percents, decimals, sets"] --> L1["1: Experiments, sample spaces, events"]
    L1 --> L2["2: Assigning a probability (3 ways, large numbers)"]
    L2 --> L3["3: NOT and OR (complement, addition law)"]
    L3 --> L4["4: GIVEN and AND (conditional, multiplication)"]
    L4 --> L5["5: Independence, odds, redundancy"]
    L4 --> L6["6: Reading a contingency table"]
    L6 --> L7["7: Tree diagrams"]
    L5 --> L8["8: Bayes by counting 1,000 people"]
    L7 --> L8
    L8 --> L9["9: Bayes with three hospitals"]
    L2 --> L10["10: Counting: rule, n!, nPr, nCr"]
    L9 --> CAP["Capstone: the fraud detector"]
    L10 --> CAP
```

**Tutor rules for the session:**

- Start with the probe; propose this route and wait for the learner to approve it or choose a lesson.
- One prediction or one graded question per message. Repeat the current numbers in chat every time.
- **Practise first, then check:** never show an answer before an attempt.
- Any problem with several steps goes in a worksheet, linked with `link_md`. Prepared: [[Worksheet probability rules]] (lessons 3–4), [[Worksheet MBA contingency table]] (lessons 6–7), [[Worksheet Bayes pregnancy test]] (lesson 8), [[Worksheet counting]] (lesson 10).
- Calculations go in a table, one step per row. Ask each step as a question ("how many of the 900 test positive?"), not as a formula with named roles.
- "I'm not sure" → change the format (the 2 × 2 card table, a tree, a count of 1,000 people). Confused twice in a row → offer to pause and save where we stopped.
- **Source rule:** the recordings are the source. Anything else is labelled "not from the lecture". Say "not in the recordings I have", not "not covered".

For self-study: read one section of the matching note, try its practice question, then reveal the answer.

## Part 2 — Diagnostic, before teaching

Ask one at a time and record the reasoning. The logs show weak spots with division and with chaining steps, so don't skip the arithmetic items.

| Prompt | What it checks | If it is shaky |
|---|---|---|
| Write 13.5% as a decimal. | percent → probability | Lesson 2 opening |
| What is $70 / 280$? Say it as "how many 280s…" or simplify first. | division of counts | Lesson 2, simplify the fraction first ($7/28 = 1/4$) |
| What is $0.3 \times 0.47$? | multiplying decimals (multiplication law) | Lesson 4: $3 \times 47 = 141$, then count the decimal places |
| What is $0.12 / 0.4$? | dividing decimals (conditional) | Lesson 4: multiply both by 100 → $12/40$ |
| $A = \{1, 2, 3\}$, $B = \{2, 3, 4\}$. Which numbers are in $A$ **or** $B$? In $A$ **and** $B$? | union, intersection (links to [[11 Logic]]) | Lesson 3 |
| "60% of customers are online. Of those, 25% use a phone." Is 25% about *all* customers? | reading "of those" as a condition | Lesson 4, the core idea |
| What is $4 \times 3 \times 2 \times 1$? | factorial arithmetic | Lesson 10 |

> [!success]- Diagnostic reference — reveal after an attempt
> 0.135; 0.25; 0.141; 0.3; or: {1, 2, 3, 4}, and: {2, 3}; no, only about the online customers (it's a conditional, $P(\text{phone} \mid \text{online})$); 24.

## Part 3 — Lesson 1: experiments, sample spaces, events

**Source:** 2.1, 00:00:30–00:05:06. **Read:** [[23 Probability basics]], Parts 1–3.

**Goal:** write a sample space as a set, count it (including two dice), and tell a simple event from a compound one.

**Prediction, before explanation:** "You roll two dice. How many different results are there?" (Common guesses: 11 or 12, counting sums. Let the answer stand, then build the grid.)

Teach as separate steps:

1. A random experiment: you can't know the result in advance, and you don't interfere. Coin, payment method.
2. The sample space as a set: curly brackets, no order, no repeats. Coin {heads, tails}, payments (4 items).
3. Two dice: build the $6 \times 6$ grid. (2, 5) and (5, 2) are different cells. Count: 36.
4. When you can't list: phone call length, "all $X$ such that $X \ge 0$".
5. Events: a subset. "Roll a 4" (simple) versus "roll an even number" (compound).

**Transfer check:** you flip a coin and roll a die. How many outcomes are in the sample space?

- A. 8
- B. 12
- C. 6
- D. 2

> [!success]- Tutor reference
> B, $2 \times 6 = 12$. A adds instead of multiplying; C and D count only one part. If wrong, build the $2 \times 6$ grid. (This previews the counting rule in lesson 10.)

**Exit evidence:** writes a sample space for a new experiment and gives one simple and one compound event. Use note 23 practice 1, 2, 11.

## Part 4 — Lesson 2: assigning a probability

**Source:** 2.1, 00:05:06–00:16:53. **Read:** note 23, Parts 4–9.

**Goal:** use $0 \le P \le 1$ and "the simple events add up to 1"; compute $f/n$; name the three approaches; say what the law of large numbers promises.

**Prediction:** "A coin lands heads 3 times in 3 flips. Does that tell you the coin is unfair?" (Expected: unsure. That sets up the law of large numbers.)

1. Counts → probabilities: payment percentages ÷ 100; then counts 3, 5, 2 ÷ 10. Check the sum is 1. *Why:* one outcome must happen.
2. Empirical, $f/n$: 70 hired of 280 → 0.25. Then the slide's slip: $2118/100000$. Ask the learner to check it by multiplying back.
3. The running proportion table for H, H, H, T, T. Then the 200-flip picture: wobbles shrink.
4. Classical: two dice adding up to 7, find the diagonal in the grid, $6/36$.
5. Subjective: when nothing can be repeated. A range is better than one number.

**Transfer check:** which estimate of $P(\text{heads})$ would you trust most?

- A. 7 heads in 10 flips
- B. 520 heads in 1,000 flips
- C. 1 head in 1 flip
- D. all three equally

> [!success]- Tutor reference
> B: more trials, smaller wobble (the law of large numbers). D ignores the number of trials; C is a single trial. If wrong, return to the coin-flip table.

**Exit evidence:** normalises a set of counts, and puts one example in each of the three approaches. Use note 23 practice 3–6, 8.

## Part 5 — Lesson 3: NOT and OR

**Source:** 2.2, 00:00:41–00:07:59. **Read:** [[24 Rules of probability]], Parts 1–5. **Worksheet:** [[Worksheet probability rules]], Part 1.

**Goal:** use $P(A') = 1 - P(A)$; compute "or" with the general addition law and say why the overlap is subtracted; recognise mutually exclusive events.

**Prediction:** "4 queens and 26 red cards. How many cards are a queen *or* red?" (Expected: 30. Then count the red queens.)

1. Complement on a die: "not a 1" is the other five outcomes. $1 - 1/6$.
2. Build the 2 × 2 card table (queen/not × red/black) with the learner, one cell per message.
3. Count queen-or-red directly from the table: 28. Compare with $4 + 26 = 30$: the 2 red queens were counted twice.
4. Write the law: add, take off the overlap. Then the formula.
5. Mutually exclusive: no overlap, nothing to take off. Under 21 / over 65: $0.28 + 0.12 = 0.40$ (the audio says .48; ask the learner to check).
6. Exhaustive and binary: warranty / no warranty.

**Transfer check:** $P(A) = 0.5$, $P(B) = 0.4$, $P(A \cap B) = 0.1$. $P(A \cup B)$?

- A. 0.9
- B. 0.8
- C. 0.2
- D. 1.0

> [!success]- Tutor reference
> B, $0.5 + 0.4 - 0.1$. A forgets the overlap; C multiplies; D adds the overlap back. If wrong, draw the overlap as the red queens.

**Exit evidence:** a correct "or" for a new pair of overlapping events, with the overlap named. Use note 24 practice 1–4.

## Part 6 — Lesson 4: GIVEN and AND

**Source:** 2.2, 00:07:59–00:15:24. **Read:** note 24, Parts 6–7. **Worksheet:** [[Worksheet probability rules]], Parts 2–3.

**Goal:** compute $P(A \mid B)$ as "of the $B$ cases, what share are $A$?"; get $P(A \cap B)$ from $P(A \mid B)P(B)$; read "of those" as "given".

**Prediction:** "Of all cards, a quarter are hearts. If I tell you the card is red, what share are hearts now?" (Expected: a half. The whole has shrunk to 26 red cards.)

1. The shrinking box: once we know $B$, $B$ is the new whole. Cards first, with counts: 13 hearts out of 26 red.
2. The same with probabilities: $P(H \cap R) / P(R) = (13/52)/(26/52)$. The 52s cancel.
3. Unemployment: name the events, percentages → decimals, *which is given?* (dropout, on the bottom), divide: 0.1831. Compare with 0.135: knowing more changed it.
4. Multiply back: $0.1831 \times 0.2905 = 0.0532$. That is the multiplication law.
5. Video games: "of those" → $P(G \mid D)$. $0.30 \times 0.47 = 0.141$, column by column ($3 \times 47 = 141$, three decimal places).

**Transfer check:** 40% of students drive. Of the drivers, 10% park on campus. What share of all students drive *and* park on campus?

- A. 0.04
- B. 0.10
- C. 0.50
- D. 0.25

> [!success]- Tutor reference
> A, $0.10 \times 0.40$. B reads "of the drivers" as about everyone; C adds; D divides $0.10 / 0.40$ (a conditional the wrong way). If wrong, ask "10% of whom?"

**Exit evidence:** one conditional and one "and" on new numbers, with the given event named before calculating. Use note 24 practice 5, 6, 11.

## Part 7 — Lesson 5: independence, odds, redundancy

**Source:** 2.2, 00:15:29–00:21:22. **Read:** note 24, Parts 8–10.

**Goal:** test independence two ways; use the special multiplication law only when it applies; convert odds to probability.

**Prediction:** "Does knowing the lecturer's sock colour change the chance he takes the tube?" (Expected: no. Name it: independent.)

1. Independence means $P(A \mid B) = P(A)$: knowing $B$ changes nothing.
2. Then $P(A \cap B) = P(A)P(B)$. The dessert test: $0.08 \times 0.14 = 0.0112$, matches.
3. A dependent example: note 24 practice 7 ($0.2 \ne 0.3$).
4. Redundancy: $0.03^2$, $0.03^3$ as a table. Slide 37's $0.00027$ slip: count the decimal places. Then the catch (shared power).
5. Odds: 4 to 1 against → $1/5$. Check by going back.

**Transfer check:** $A$ and $B$ are mutually exclusive, $P(A) = 0.3$, $P(B) = 0.5$. Are they independent?

- A. Yes, because they don't overlap
- B. No: $P(A \cap B) = 0$ but $P(A)P(B) = 0.15$
- C. Yes, because $0.3 + 0.5 < 1$
- D. It can't be decided

> [!success]- Tutor reference
> B. If one happens the other can't, so knowing one changes the other's chance to 0, which makes them dependent. A is the classic confusion of "separate" with "independent".

**Exit evidence:** a correct independence verdict with a number, and one odds conversion. Use note 24 practice 7–9, 12.

## Part 8 — Lesson 6: reading a contingency table

**Source:** 2.3, 00:00:06–00:07:23. **Read:** [[25 Contingency tables and tree diagrams]], Parts 1–6. **Worksheet:** [[Worksheet MBA contingency table]].

**Goal:** check the totals; read marginal, joint and conditional probabilities, choosing the denominator by asking "out of whom?"

**Prediction:** "15 executives are highly engaged. Is the probability $15/360$ or $15/37$?" (Expected: unsure. Answer: both, to different questions.)

1. Row totals, column totals, grand total; check both sums give 360.
2. Marginal: a total ÷ 360. $P(E_1) = 280/360$.
3. Joint: one cell ÷ 360. $P(M_2 \cap E_2) = 17/360$.
4. Conditional: one cell ÷ its row or column total. $P(E_3 \mid M_3) = 15/37$.
5. Row or column? $64/280$ versus $64/88$, said in words both ways.
6. Divide everything by 360: cells are joints, margins are marginals, the total is 1.

**Transfer check:** what is $16/37$?

- A. $P(M_3 \cap E_2)$
- B. $P(E_2 \mid M_3)$
- C. $P(M_3 \mid E_2)$
- D. $P(E_2)$

> [!success]- Tutor reference
> B: 37 is the executive row, so "given executive". A would be $16/360$; C would be $16/53$; D would be $53/360$.

**Exit evidence:** the worksheet's classification table correct, with "out of whom?" said aloud. Use note 25 practice 3–7.

## Part 9 — Lesson 7: tree diagrams

**Source:** 2.3, 00:07:23–00:11:20. **Read:** note 25, Part 7. **Worksheet:** [[Worksheet MBA contingency table]], Part 3 (the fund tree).

**Goal:** build a two-level tree from a table: marginals first, conditionals second, multiply along paths, check the leaves add up to 1.

**Prediction:** "Along a path in a tree, do you add or multiply?" (Link to "and": multiply.)

1. First branches: $P(B) = 21/44$, $P(S) = 23/44$.
2. Second branches: inside each column, $11/21$, $7/21$, $3/21$, … Each set adds up to 1.
3. Multiply one path: $0.4773 \times 0.5238 = 0.25$. Check with the table: $11/44$.
4. All six leaves; add them up to 1.

**Transfer check:** in a tree, $P(X) = 0.6$ and $P(Y \mid X) = 0.5$. What is on the leaf "X then Y"?

- A. 1.1
- B. 0.3
- C. 0.5
- D. 0.83

> [!success]- Tutor reference
> B, multiply along the path. A adds; C copies the last branch; D divides.

**Exit evidence:** a complete tree for the café table (note 25 practice 11) with a leaf check.

## Part 10 — Lesson 8: Bayes by counting 1,000 people

**Source:** 2.4, 00:00:03–00:09:17. **Read:** [[26 Bayes theorem and counting]], Parts 1–5. **Worksheet:** [[Worksheet Bayes pregnancy test]].

**Goal:** get $P(\text{pregnant} \mid +)$ from a 1,000-person tree; explain the base rate; match the counts to the formula; name the prior and posterior.

**Prediction:** "The test is right 96% of the time for pregnant women and 95% for others. It says positive. Chance she's pregnant?" (Expected: about 95%. Don't correct yet; the count will.)

1. 1,000 women: how many pregnant? (100.) Not pregnant? (900.)
2. Of the 100, how many test positive? (96.) Of the 900? (45.) One question per message.
3. How many positives in total? (141.) Of those, pregnant? $96/141 = 0.68$.
4. Why so low: the 45 come from the big group. Rerun with 10 pregnant, then 500 (note 26, Part 4).
5. Now the formula: 0.096 is "96 of 1,000", 0.141 is "141 of 1,000". Prior 0.10 → posterior 0.68.
6. Derive the formula as a balance: two ways to write "A and B", set them equal, divide both sides by $P(A)$.

**Transfer check:** a condition affects 1 in 100. A test catches it 90% of the time and has a 10% false-positive rate. Roughly what is $P(\text{condition} \mid +)$?

- A. about 0.9
- B. about 0.5
- C. about 0.08
- D. about 0.01

> [!success]- Tutor reference
> C: of 1,000, 10 have it → 9 positive; 990 don't → 99 positive. $9/108 = 0.083$. A is the test accuracy; D is the prior. If wrong, draw the 1,000-person tree.

**Exit evidence:** the worksheet tree and table filled in correctly, and one sentence on the base rate. Use note 26 practice 2–6.

## Part 11 — Lesson 9: Bayes with three hospitals

**Source:** 2.4, 00:09:17–00:14:37. **Read:** note 26, Parts 6–7.

**Goal:** fill in the prior × likelihood = joint → posterior table for three categories, and check the posteriors add up to 1.

**Prediction:** "Hospital 1 has half the patients. Does it have half the lawsuits?" (Use the answer to motivate the table.)

1. List the given facts as probabilities: the priors 0.5, 0.3, 0.2 and the suit rates 0.001, 0.005, 0.008.
2. Joint column, one row per message: $0.0005$, $0.0015$, $0.0016$.
3. Add them up: $P(A) = 0.0036$.
4. Posteriors: each joint ÷ 0.0036. Check they add up to 1.
5. The area picture: slivers of each strip.

**Transfer check:** in the table, what does the 0.0036 stand for?

- A. $P(\text{hospital 1} \mid \text{suit})$
- B. $P(\text{suit})$, from any hospital
- C. $P(\text{suit} \mid \text{hospital 3})$
- D. the sum of the priors

> [!success]- Tutor reference
> B: the total over all paths that end in a suit, the denominator of Bayes. D adds up to 1.

**Exit evidence:** $P(B_3 \mid A)$ worked out alone, and the add-up-to-1 check. Use note 26 practice 7–8.

## Part 12 — Lesson 10: counting

**Source:** 2.4, 00:14:37–00:20:48. **Read:** note 26, Parts 8–10. **Worksheet:** [[Worksheet counting]].

**Goal:** apply the counting rule; compute $n!$; decide permutation or combination by asking "would swapping two chosen items make a different answer?"

**Prediction:** "Labels with two letters then four digits. More or fewer than a million?" (Then count box by box.)

1. SKU boxes: $26 \times 26 \times 10 \times 10 \times 10 \times 10$, one box per step.
2. Three stops: 3, then 2, then 1. List all six. Name it $3!$.
3. Five customers, three slots, order matters: $5 \times 4 \times 3 = 60$. Then the formula $5!/2!$, as a check.
4. Order doesn't matter: each group of three appears $3! = 6$ times in the 60. $60/6 = 10$. (The audio says "multiply"; ask the learner which makes sense.)

**Transfer check:** choose 2 of 4 people for a team (no roles). How many ways?

- A. 12
- B. 6
- C. 24
- D. 8

> [!success]- Tutor reference
> B, $_4C_2 = 12/2 = 6$. A is the permutation count; C is $4!$; D is $4 \times 2$.

**Exit evidence:** correct choice and value for one permutation and one combination. Use note 26 practice 9–12.

## Part 13 — Capstone: the fraud detector

Note 26 practice 13, done as a worksheet session, one step per message:

| Step | Question | Result (reference) |
|---|---|---|
| 1 | Name the events and write the given facts as probabilities | $P(F) = 0.01$, $P(\text{flag} \mid F) = 0.99$, $P(\text{flag} \mid F') = 0.02$ |
| 2 | Imagine 10,000 transactions: how many are fraud? | 100 |
| 3 | Flagged frauds? Flagged legitimate? | 99; $0.02 \times 9{,}900 = 198$ |
| 4 | Put the counts in a 2 × 2 contingency table with totals | flagged column total 297 |
| 5 | $P(\text{fraud} \mid \text{flagged})$ from the table | $99/297 = 0.333$ |
| 6 | The same from Bayes' formula | $0.0099 / 0.0297 = 0.333$ |
| 7 | Are "fraud" and "flagged" independent? | no: $0.333 \ne 0.01$ |
| 8 | Prior and posterior, in one sentence | 1% before; 33% after a flag |

## Part 14 — Weak spots to watch (predicted, not observed)

From the existing logs and the notes' slip lists; none has been seen on this topic yet.

- **Division and decimal places:** $0.0532/0.2905$, $0.03^3$. Convert to whole numbers first where possible ($12/40$, not $0.12/0.4$).
- **Chaining steps:** the Bayes tree has six steps; keep it to one per message.
- **Wrong denominator** in a conditional (row versus column), and $P(A \mid B)$ swapped for $P(B \mid A)$.
- **Writing answers with labels:** $P(U \mid D) = 0.1831$, not a bare number.
- **Logic link:** "or" includes "both", the same trap as $\vee$ in [[11 Logic]].

## Next

Start with the probe (Part 2). After the session, record results in [[00 Progress]], name the worksheet under "Next session", and put any topic-specific slip there.
