---
topic: Analytical Foundations of Data Science (BUCI091H7), Lecture 5, Number representation
status: source review, not a record of material taught or mastered
---
# Number representation — Lecture 5 review

**Core idea:** a fixed number of bits can represent only finitely many values. Integer overflow and floating-point rounding are consequences of that limit, not necessarily programming bugs.

## Study notes and lessons

| Recording | Detailed note |
|---|---|
| Part 1 | [[15 Binary numbers and arithmetic]] |
| Part 2 | [[16 Signed integers and binary fractions]] |
| Part 3 | [[17 Floating-point numbers and rounding]] |

Start a tutor-led or self-study session with [[18 Number representation teaching prep]]: six lessons, a prerequisite diagnostic, prediction prompts and transfer checks. Each topic note has practice questions with collapsed answers. Preparing this material does not mark it as taught or mastered.

## Sources and review coverage

Three recordings, approximately **58 minutes** total. Timestamped, automatic transcripts are in `lectures/BUCI091H7/Lecture 5 Part {1,2,3}_default.txt`.

Transcription used local **whisper.cpp / large-v3-turbo**, with GPU acceleration. Slides were extracted with Vulkan hardware decoding on the **AMD Radeon RX 9070 XT**. Contact sheets are in `lectures/BUCI091H7/lecture-5-review/`.

**Visual review was sampled, not continuous playback:** frames were extracted every 30 seconds; selected frames across every contact sheet were inspected, roughly every 2–3 minutes. Contact-sheet time labels are approximate sampling times. Black tiles at the end of a sheet are padding. This does not guarantee that every slide or annotation was seen. Raw transcripts have not been manually corrected word-for-word; spoken equations and bit strings need checking against the slides.

## Part 1 — Binary numbers and arithmetic (23:01)

- Starts with `101.1 - 101.2 + 0.1`: mathematically zero, but floating-point computation can leave a tiny residual.
- Reviews number sets, powers, negative exponents and scientific notation.
- Bits encode binary digits; positional weights are powers of two. For unsigned n-bit integers, the range is **0 to 2ⁿ − 1**.
- Convert decimal integers to binary by repeated division by two; read the remainders **bottom to top**. Example: **123₁₀ = 1111011₂** (slide sampled around 14:30).
- Binary addition uses carries; subtraction uses borrows.

## Part 2 — Negative numbers and binary fractions (18:17)

- Compares sign-magnitude, ones’ complement and two’s complement. The first two have two representations of zero.
- Two’s complement has one zero; its n-bit range is **−2ⁿ⁻¹ to 2ⁿ⁻¹ − 1**. Negate by inverting the bits and adding one, within the chosen width.
- Signed addition overflows when two operands with the same sign produce a result with the opposite sign. Example: 4-bit **5 + 4** produces `1001`, interpreted as **−7**, not 9 (around 11:00).
- Fractional bit weights are 2⁻¹, 2⁻², … . Example: **16.625₁₀ = 10000.101₂** (around 14:30).
- Convert a decimal fraction by repeatedly multiplying by two; read the integer parts **top to bottom**. Example: **0.6875₁₀ = 0.1011₂** (around 17:00).

## Part 3 — IEEE 754 and numerical errors (16:45)

- Binary32 (single precision) stores **1 sign bit, 8 exponent bits and 23 fraction bits**.
- For normal values: **(−1)ˢ × (1 + F) × 2^(E−127)**, where F is the binary fraction encoded by the fraction field and E is the unsigned stored exponent.
- Worked examples decode **−5** and encode **−0.75**. For −0.75, the sign is 1, E is 126, and the fraction starts with `1` followed by zeros (around 6:00).
- Special encodings cover signed zero, subnormal values, infinity and NaN. The implicit leading 1 is for **normal values only**.
- Many fractions, including 1/3 and 0.1, have infinite binary expansions and must be rounded.
- Errors can accumulate. Subtracting nearly equal approximate values can expose large relative error (**catastrophic cancellation**). Exact equality to zero can therefore be an unsuitable test for a computed floating-point result.

## Accuracy cautions

- For **normal binary32**, E ranges from 1 to 254, so the unbiased exponent ranges from **−126 to +127**. Fields 0 and 255 have special meanings.
- The −0.75 conversion slide appears to contain a sign typo in the exponent calculation: **−1 + 127 = 126** is the correct calculation.
- IEEE infinity/NaN encodings do not mean every programming language returns them for division by zero; ordinary Python division by zero raises an exception.

These are source-review notes, not a diagnostic of the learner’s understanding. No progress/mastery records were changed.
