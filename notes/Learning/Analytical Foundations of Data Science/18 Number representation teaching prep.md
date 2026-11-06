---
topic: Analytical Foundations of Data Science (BUCI091H7), Lecture 5 lesson sequence
lecture: "lectures/BUCI091H7/Lecture 5 Part {1,2,3}_default.txt"
status: prepared, diagnostic and lessons not started
---
# Number representation — six lessons

**The question:** how do we get from two-state switches to the nonzero answer for `101.1 - 101.2 + 0.1`?
**The answer:** build place value, width, signed interpretation, binary fractions and floating-point encoding in that order. Rounding then follows from the limits of the representation.

> [!tip] The one idea
> Do not memorise disconnected conversion recipes. Each recipe is a consequence of place value and a chosen interpretation of a finite bit pattern.

This is **prepared lesson material**, not a report of lessons already delivered. Existing progress and mastery records are unchanged. All prompts and exercises here are newly written; the mathematical topics and source times come from the recordings.

## Part 1 — Route and use

```mermaid
flowchart TD
    P["Probe: powers, place value, arithmetic"] --> A["1: Binary place value and conversion"]
    A --> B["2: Carries, borrows and fixed width"]
    B --> C["3: Signed integers and overflow"]
    A --> D["4: Binary fractions"]
    C --> E["5: IEEE 754 fields and conversion"]
    D --> E
    E --> F["6: Rounding and cancellation"]
    F --> G["Explain the opening nonzero result"]
```

For a tutor-led session, read the diagnostic first, propose this route and wait for approval before teaching. Skip an explanation only after an application check shows it is already understood. There is no time target: repeat or split a lesson as needed.

For self-study, use the corresponding topic note as the explanation. Attempt a prediction first, read **one small section**, then attempt its practice/check question before revealing the answer.

**Tutor rule:** one prediction or graded question per turn. Predictions are ungraded. After teaching one reasoning step, ask a transfer question; ask for confidence after the answer. Repair wrong or hesitant answers before building on them. Do not dump a whole lesson’s checks into one turn.

## Part 2 — Diagnostic, before teaching

Ask these individually and record the learner’s reasoning. Do not assume that the earlier mathematics notes were mastered merely because they exist.

| Prompt | What it checks | If it is shaky |
|---|---|---|
| What are 2³ and 2⁻³? Explain the difference. | Powers and reciprocal notation | Note 15, Part 2 |
| Why is 305 equal to 3×100 + 0×10 + 5? | Positional value | Note 15, Part 3 |
| What does the subscript in `101₂` tell you? Then find its value. | Base versus written digits | Lesson 1 |
| In three unsigned bits, is 8 available? Why? | Pattern count versus maximum | Lessons 1–2 |
| What is 1/2 + 1/8? | Fraction prerequisite | Before Lesson 4 |
| Why is 0.1 + 0.2 not guaranteed to compare equal to 0.3 in a binary float system? “I don’t know yet” is useful. | Starting model of approximation | Lesson 6; do not demand this before teaching it |

> [!success]- Diagnostic reference — reveal after an attempt
> 8 and 1/8; decimal places have weights 100, 10 and 1; base two and value 5; no, three unsigned bits represent 0–7; 5/8 = 0.625; binary approximations and rounded operations need not produce the same stored value as the separately rounded decimal target. The last question locates prior understanding, not an entry requirement.

## Part 3 — Lesson 1: discover binary place value

**Source:** Part 1, 00:02:26–00:18:03. **Read:** [[15 Binary numbers and arithmetic]], Parts 2–4.

**Goal:** decode a new bit string, convert an integer with division, and justify the unsigned range.

**Prediction, before explanation:** “If a counting system allows only 0 and 1, what should come after 1? What has run out?”

Teach as separate steps:

1. Show decimal running out of single digits after 9. Binary runs out after 1, so the next value needs another place.
2. Give that new place weight 2. Move left again and double: 1, 2, 4, 8, … . Decode the lecture’s `101₂`.
3. Explain how division by two peels off the units bit. Work through 123 → `1111011₂`; have the learner explain the upward reading direction.
4. Count the patterns for two, then three bits. Derive \(2^n\) patterns and maximum \(2^n-1\), rather than presenting the maximum as a separate rule.

**Transfer check:** what is `11010₂` in decimal?

- A. 26
- B. 13
- C. 11010
- D. 22

> [!success]- Tutor reference
> A: 16 + 8 + 2 = 26. B suggests all weights were shifted down one place; C ignores the base; D misassigns the second 1’s weight.

**Exit evidence:** correctly convert a different integer, explain remainder order, and distinguish pattern count from maximum. Use note 15 practice 3–5, one at a time.

## Part 4 — Lesson 2: carrying, borrowing and width

**Source:** Part 1, 00:18:09–00:22:50. **Read:** note 15, Parts 5–6.

**Goal:** perform binary addition/subtraction and identify an unsigned result requiring more bits.

**Prediction:** “What should happen in a column when 1 + 1 is too large to write as one binary digit?”

Teach separately:

1. A carry is not an arbitrary convention: two units in this place equal one unit in the next place.
2. Work through `0011 + 0101 = 1000`, including each incoming carry.
3. Reverse it with `1000 − 0101 = 0011`. Borrowing one from the next position supplies two here, not ten.
4. Keep the exact mathematical answer distinct from what fits in a chosen width. Three unsigned bits cannot hold 8.

**Transfer check:** as **unsigned values**, what is `0110 + 0011`?

- A. `1001` = 9
- B. `0111` = 7
- C. `1111` = 15
- D. `0001` = 1

> [!success]- Tutor reference
> A. The twos column must include a carry, and the result fits four unsigned bits. If the answer is wrong, ask for each column’s incoming carry rather than repeating the full calculation.

**Exit evidence:** a correct addition, a subtraction through zeros, and an explanation of why an exact sum may need a fifth bit. Use note 15 practice 6, 7 and 9 separately.

## Part 5 — Lesson 3: why two’s complement works

**Source:** Part 2, 00:00:16–00:13:38. **Read:** [[16 Signed integers and binary fractions]], Parts 1–4.

**Goal:** negate a fixed-width integer, subtract by adding, and distinguish carry out from signed overflow.

**Prediction:** “If the leading bit merely means minus, will adding the patterns for +2 and −2 automatically give zero? Try it.”

Teach separately:

1. Show sign-magnitude failing that addition; compare its two zeros with the ones’-complement attempt.
2. Invert `0010`, then add one. Add the resulting `1110` back to `0010` and keep four bits. Explain why the result is zero.
3. State the width and signed range. Contrast interpreting `1110` unsigned and as two’s complement.
4. Subtract 2 from 5 by adding −2. Check the decoded result against ordinary arithmetic.
5. Compare a harmless carry out with `0101 + 0100`: signed overflow can occur without a carry out. Introduce the same-sign/result-sign test only after that contrast.

**Transfer check:** in four-bit **two’s complement**, what does `0101 + 0011` produce?

- A. `1000`, interpreted as −8: signed overflow
- B. +8, with no overflow
- C. `1000`, interpreted as −8: no overflow because there is no carry out
- D. Zero, because the extra information is discarded

> [!success]- Tutor reference
> A. +5 + +3 is mathematically +8, outside −8 to +7. B forgets the signed range; C substitutes the unsigned carry test; D loses bits that actually remain in the four-bit result.

**Exit evidence:** explain both `2 + (−2)` and `5 + 4`, and perform a fresh subtraction. Do not advance on “flip and add one” recitation alone.

## Part 6 — Lesson 4: fractions are more place values

**Source:** Part 2, 00:13:46–00:18:04. **Read:** note 16, Parts 5–6.

**Goal:** decode fractional bits and convert a terminating decimal fraction using multiplication by two.

**Prediction:** “If every move right divides a place’s weight by two, what weights belong immediately after the binary point?”

Teach separately:

1. Continue 4, 2, 1 to 1/2, 1/4, 1/8. Decode the lecture’s `10000.101₂` as 16.625.
2. Multiply 0.6875 by two. The integer part is its first fractional bit. Keep only the remaining fraction for the next step.
3. Complete the table and justify reading downward. Contrast this with integer conversion’s upward reading.
4. Convert integer and fraction separately, then combine at the point. Do not imply all fractions eventually terminate.

**Transfer check:** which binary fraction equals 0.8125?

- A. `0.1101₂`
- B. `0.1011₂`
- C. `0.0111₂`
- D. `0.1100₂`

> [!success]- Tutor reference
> A: 1/2 + 1/4 + 1/16 = 0.8125. B is 0.6875; C is 0.4375; D is 0.75. Ask for the weights if the bits are being guessed.

**Exit evidence:** convert 0.375 and then 6.375; explain the two different reading directions. Use note 16 practice 8–10.

## Part 7 — Lesson 5: build and read a floating-point value

**Source:** Part 3, 00:00:00–00:11:34. **Read:** [[17 Floating-point numbers and rounding]], Parts 1–4.

**Goal:** encode/decode simple normal binary32 values and classify the reserved exponent patterns before using a formula.

**Prediction:** “When a positive nonzero binary number is normalised to one nonzero digit before the point, what can that digit be? Would we need to store it?”

Teach separately:

1. Normalise a familiar binary value. Motivate the implicit leading 1; do not simply announce it.
2. Draw sign | exponent | fraction, with widths 1 | 8 | 23. Distinguish stored E from actual exponent e and stored fraction F from the full 1 + F.
3. Bias and unbias the exponent. Decode −5 using the lecture’s pattern.
4. Encode −0.75 with the lecture’s order: sign, binary magnitude, normalisation, bias, fraction padding. Use −1 + 127 = 126, not the slide’s apparent sign typo.
5. Classify E = 0 and E = 255 separately. For subnormals, remove the implicit 1 and use scale 2⁻¹²⁶. Explicitly correct the spoken −127 implication using the later notable-representation slide.

**Normal-value transfer check:** decode `0 | 01111101 | 10000000000000000000000`.

- A. 0.375
- B. 1.5
- C. 0.1875
- D. 0.25

> [!success]- Tutor reference
> A. E = 125, so e = −2; 1 + F = 1.5; 1.5 × 2⁻² = 0.375. B omits scaling; C uses the wrong bias; D drops the fractional contribution.

**Then, in a separate turn, check classification:** “E = 0 with a nonzero fraction: should we use the same formula?” The learner must identify a subnormal, no implicit 1, scale 2⁻¹²⁶. Follow later with an E = 255 classification question. A correct normal conversion alone is not enough to exit this lesson.

## Part 8 — Lesson 6: explain the error we started with

**Source:** Part 3, 00:11:34–00:16:44, returning to Part 1’s opening. **Read:** note 17, Parts 5–6.

**Goal:** explain why a representation error appears, why cancellation can make it important, and why exact-zero comparisons need care.

**Prediction:** “In the multiplication-by-two method, what happens if the fractional remainder returns to an earlier value instead of reaching zero?”

Teach separately:

1. Convert 1/3 until the remainder repeats. A repeating state produces repeating bits.
2. Contrast the infinite expansion with a finite fraction field. Explain why a representable approximation must be chosen.
3. Compare an exact binary fraction such as 1/8 with the repeating 1/10. Avoid teaching that every float is inaccurate.
4. Distinguish accumulated rounding from cancellation exposing a small difference. Use the toy decimal example in note 17, clearly labelled as an added illustration.
5. Return to `101.1 - 101.2 + 0.1`. Have the learner explain the cause before running the example. Discuss the lecture’s warning about exact-zero tests without inventing a universal tolerance.

**Transfer check:** which explanation is best?

- A. A mathematically zero result can be nonzero because the stored inputs and intermediate results are rounded.
- B. Every floating-point calculation is wrong.
- C. Python has a special bug in subtraction.
- D. Any sufficiently small nonzero result is safe to ignore, regardless of context.

> [!success]- Tutor reference
> A. B ignores exactly representable values; C ignores representation and the same issue in other systems; D ignores scale and the purpose of the computation.

**Final explanation task, in a later turn:** “Starting from finite bits, explain the opening residual, then distinguish an overflow error from a rounding error.” Require the distinction between an out-of-range result and an inexact but in-range representation. This tests the complete structure, not vocabulary alone.

## Part 9 — Retrieval and record keeping

After a lesson has genuinely landed, practise its note’s questions with the answer callouts closed. On a later visit, mix integer conversions, signed interpretation, fractional conversion and exponent classification without announcing the technique.

Only then record what was actually attempted, the errors observed and the next repair in the existing progress note. **Prepared notes, passed automated arithmetic checks and a tutor’s confidence are not evidence of the learner’s mastery.**
