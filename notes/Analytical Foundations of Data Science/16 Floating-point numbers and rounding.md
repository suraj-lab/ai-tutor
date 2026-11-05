---
topic: Analytical Foundations of Data Science (BUCI091H7), Lecture 5 Part 3, IEEE 754 and rounding
lecture: "lectures/BUCI091H7/Lecture 5 Part 3_default.txt"
status: prepared, not yet taught or assessed
---
# Floating-point numbers and rounding

**The question:** how can 32 bits hold tiny fractions and enormous numbers, and why can a simple calculation miss zero?
**The answer:** store a binary significand and a scale factor, like scientific notation. The available bit patterns still form a finite set, so many mathematical values need approximation.

> [!tip] The one idea
> Floating point buys **range**, not exactness for every value. Before decoding a pattern, classify its exponent field: normal, subnormal/zero, or infinity/NaN.

Prerequisites: [[14 Binary numbers and arithmetic]] and [[15 Signed integers and binary fractions]]. Timestamps below refer to **Part 3**. [[13 Number representation]] records source-review limits.

> [!note] Not from the lecture
> Executable checks, new practice questions and the diagrams are study aids. Accuracy clarifications are labelled separately; the main conversions follow the recording.

## Part 1 — Scientific notation in base two (00:00:00–00:02:45)

Decimal scientific notation writes \(5730000=5.73\times10^6\). Binary can do the same thing:

\[
101_2=1.01_2\times2^2=1.25_{10}\times4=5.
\]

We move the binary point, then compensate with a power of two. This is **normalisation**: write a positive nonzero magnitude with one nonzero digit before the point.

In base two that digit must be **1**. For normal floating-point values, we therefore do not need to store it; the format supplies the leading 1 implicitly. The stored fraction in `1.01₂` is only `.01₂`.

```python
print((1 + 2 ** -2) * 2 ** 2)
```

Output:

```text
5.0
```

Do not apply the implicit-1 rule to zero or subnormal values; those are separate encodings in Part 4 below.

## Part 2 — Layout, sign and exponent bias (00:02:45–00:04:55)

```mermaid
flowchart LR
    S["Sign S: 1 bit"] --- E["Stored exponent E: 8 bits"] --- F["Fraction: 23 bits"]
```

| Format shown in the lecture | Total bits | Sign | Exponent | Stored fraction |
|---|---:|---:|---:|---:|
| Single precision, binary32 | 32 | 1 | 8 | 23 |
| Double precision, binary64 | 64 | 1 | 11 | 52 |

The worked conversions below are **binary32**, with exponent bias **127**.

- \(S=0\): positive; \(S=1\): negative.
- Let \(E\) be the stored exponent interpreted as an **unsigned** integer.
- For a normal value, the actual exponent is \(e=E-127\), so storing an exponent means computing \(E=e+127\).
- Let \(F\) be the value of the stored bits **as a binary fraction**, not as an unsigned whole number. For fraction bits `010…`, \(F=0.01_2=1/4\).

For normal binary32 values:

\[
\boxed{x=(-1)^S(1+F)2^{E-127}},\qquad 1\leq E\leq254.
\]

Why a bias? The exponent needs both positive and negative values, but its stored field can then be handled as a nonnegative bit pattern. **It is not a two’s-complement exponent field.**

> [!warning] Accuracy clarification
> The recording initially describes an unbiased range from −127 to +128. Those endpoints come from blindly subtracting 127 from 0 and 255, but those stored fields are reserved. The actual **normal** binary32 exponent range is **−126 to +127**. The special-value and notable-representation slides later distinguish the reserved patterns.

## Part 3 — Decode −5, then encode −0.75 (00:04:55–00:07:41)

### Decode the lecture’s pattern

```text
Sign   Exponent   Fraction
 1     10000001   01000000000000000000000
```

1. Sign 1 means negative.
2. `10000001₂ = 129`, so \(e=129-127=2\).
3. Fraction `010…` means \(F=1/4\).
4. Supply the implicit 1: \(1+F=1.25\).
5. Scale and sign: \(-1.25\times2^2=-5\).

```python
print((-1) ** 1 * (1 + 2 ** -2) * 2 ** (129 - 127))
```

Output:

```text
-5.0
```

### Encode the lecture’s −0.75 example

1. Negative value → \(S=1\).
2. Magnitude \(0.75=0.11_2\).
3. Normalise: \(0.11_2=1.1_2\times2^{-1}\).
4. Bias the exponent: \(E=-1+127=126=01111110_2\).
5. Drop the leading 1 and pad the fraction to 23 bits.

```text
Sign   Exponent   Fraction
 1     01111110   10000000000000000000000
```

```python
print((-1) ** 1 * (1 + 2 ** -1) * 2 ** (126 - 127))
```

Output:

```text
-0.75
```

> [!warning] Accuracy clarification
> The conversion slide appears to have a sign typo in the written addition for the exponent. The correct arithmetic is **−1 + 127 = 126**, consistent with the value and stored field. Also, “exponent of 2” means multiply by \(2^2\); it does **not** mean square the significand.

## Part 4 — Zero, subnormals, infinity and NaN (00:07:49–00:11:34)

**Classify before applying a formula.** Here F still means the fraction’s value.

| Stored exponent E | Fraction F | Interpretation |
|---|---|---|
| 1–254 | Any | Normal: \((-1)^S(1+F)2^{E-127}\) |
| 0 | 0 | Signed zero, +0 or −0 |
| 0 | Nonzero | Subnormal: \((-1)^S F2^{-126}\) |
| 255 | 0 | Signed infinity |
| 255 | Nonzero | NaN, “not a number” |

Subnormal values do **not** have an implicit leading 1. They fill the small gap toward zero below the smallest positive normal value.

> [!warning] Accuracy clarification — the subnormal exponent
> The spoken explanation near 00:07:49 begins by subtracting 127 from E = 0. That is **not** the subnormal value formula. Use the effective scale **2⁻¹²⁶**, with leading 0 rather than 1. The notable-representation slide around 00:10:19–00:11:34 confirms this: its smallest positive subnormal is \(2^{-126}\times2^{-23}=2^{-149}\).

Useful boundaries from that slide:

| Positive binary32 value | Exact form | Approximate magnitude |
|---|---|---|
| Smallest subnormal | \(2^{-149}\) | \(1.4\times10^{-45}\) |
| Smallest normal | \(2^{-126}\) | \(1.18\times10^{-38}\) |
| Largest finite value | \((2-2^{-23})2^{127}\) | \(3.40\times10^{38}\) |

Zero reintroduces two signed encodings even though two’s-complement integers had only one zero. They are different formats with different design choices.

> [!note] Not from the lecture — Python behaviour
> An IEEE encoding for infinity or NaN does not mean every language returns it on division by zero. Ordinary Python `1.0 / 0.0` and `0.0 / 0.0` raise `ZeroDivisionError`. Likewise, do not infer Python’s behaviour for `0 ** 0` from the recording’s discussion of undefined values; Python defines it as 1. These notes do not use that example to define NaN.

## Part 5 — Why 1/3 and 0.1 must be rounded (00:11:34–00:14:06)

The lecturer’s counting argument is enough to establish the limit: a finite number of bit patterns cannot represent infinitely many real numbers exactly.

The lecture converts 1/3 using the preceding lesson’s fractional method:

| Current fraction | Times two | Record | Next fraction |
|---|---|---:|---|
| 1/3 | 2/3 | 0 | 2/3 |
| 2/3 | 1 + 1/3 | 1 | 1/3 |

We are back at the start, so the pattern repeats forever:

\[
\frac13=0.01010101\ldots_2.
\]

A finite fraction field cannot hold all those bits. IEEE 754 supplies rounding rules to choose a representable value. Rounding is **not always equivalent to chopping off the remaining bits**.

> [!note] Not from the lecture — why the base matters
> A finite binary fraction is an integer divided by a power of two. Therefore a rational number has a terminating binary expansion exactly when its reduced denominator is a power of two. 1/8 terminates; 1/10 and 1/3 do not. Terminating in binary is necessary but not sufficient for fitting **a particular fixed-width format**: range and available significant bits still matter.

A number being rounded does not mean every floating-point value is inexact: 0.5, 0.75 and the worked −5 are exactly representable in binary32.

The table of notable representations also shows the next binary32 value above 1 is \(1+2^{-23}\). Once the available fractional bits have been used, there is a gap to the next representable value.

## Part 6 — Errors in arithmetic and cancellation (00:14:06–00:16:44)

At 00:14:59–00:15:09 the lecturer reminds us that floating-point numbers are “simply approximations.” Some individual values are exact, but a calculation must not assume all its inputs and intermediate results are exact.

Two related problems:

1. **Accumulation:** rounding at many stages can affect the final answer. Errors need not always grow or all point in the same direction, but they can accumulate.
2. **Catastrophic cancellation:** subtracting nearly equal approximate values leaves a small difference, so pre-existing errors can become large **relative to that difference**. Subtracting two close values is not automatically wrong if both were exact.

> [!note] Not from the lecture — a small decimal illustration
> Suppose true values are 1.234 and 1.233, but a toy system stores both as 1.23. The true difference is 0.001; the stored difference is zero. This is a deliberately simplified decimal illustration of losing the small difference, not an IEEE 754 encoding example.

Now the opening calculation makes sense:

```python
print(101.1 - 101.2 + 0.1)
print(101.1 - 101.2 + 0.1 == 0)
```

Output:

```text
-8.520961713998076e-15
False
```

The decimal tenths require approximation in binary. Subtraction exposes their small difference; adding the approximate 0.1 does not necessarily cancel it exactly.

At 00:15:53–00:16:44 the lecturer mentions higher/arbitrary-precision and decimal arithmetic, and warns about testing a computed result for equality to zero. The recording does not supply a universal tolerance, and neither should we: a suitable comparison depends on the scale and purpose of the computation.

> [!warning] Common slips
> - Applying the normal-value formula to E = 0 or E = 255.
> - Using 127 instead of 126 as the effective subnormal exponent magnitude.
> - Treating the fraction bits as a whole number, or storing the implicit 1 in the 23-bit fraction field.
> - Using two’s complement to encode a negative floating-point value.
> - Assuming single and double precision are interchangeable, or that Python’s ordinary float checks demonstrate binary32 storage.
> - Assuming every float is inexact, every near subtraction is catastrophic, or a printed decimal proves exact internal storage.

> [!note] Not from the lecture — what the Python checks demonstrate
> Ordinary Python floats on this environment use double precision, not the 32-bit layout studied here. The executable checks confirm arithmetic and the rounding example; the explicit field diagrams define the binary32 examples.

## Practice

These added questions use the lecture’s representations. Reveal answers only after an attempt.

1. **Fill the blanks:** binary32 has __ sign bit(s), __ exponent bits and __ stored fraction bits.

> [!success]- Answer
> 1, 8 and 23, totalling 32. The leading 1 for a normal value is implicit, not a 24th stored fraction bit.

2. **Normalise:** write `101.1₂` in normalised binary scientific notation.

> [!success]- Answer
> `1.011₂ × 2²`. Moving the point two places left requires multiplication by four.

3. **Decode:** `0 | 10000000 | 10000000000000000000000`.

> [!success]- Answer
> +3. E = 128, so e = 1; F = 1/2; value = 1.5 × 2 = 3.

4. **Encode:** give the three binary32 fields for +0.5.

> [!success]- Answer
> `0 | 01111110 | 00000000000000000000000`. Normal form is 1.0 × 2⁻¹, so E = 126.

5. **Classify:** E = 0 and a nonzero fraction. Is this an ordinary normal value with exponent −127?

> [!success]- Answer
> No: it is subnormal. Use no implicit 1 and scale the fraction by 2⁻¹²⁶.

6. **Classify:** E = 255, F = 0, S = 1. What changes if F is nonzero?

> [!success]- Answer
> Initially negative infinity. With a nonzero fraction it is NaN instead, regardless of the sign bit.

7. **Spot the error:** “0.1 has one decimal digit, so it fits exactly in 23 binary fraction bits.”

> [!success]- Answer
> Decimal length does not determine binary length. 1/10 has an infinite binary expansion and must be rounded in binary32.

8. **Predict:** is 0.125 exactly representable in binary32? What about 1/3?

> [!success]- Answer
> 0.125 is 2⁻³, exactly representable. 1/3 repeats forever in binary and must be rounded.

9. **Explain:** does subtracting two nearly equal numbers necessarily introduce catastrophic error?

> [!success]- Answer
> No. The concern is amplification of existing approximation errors relative to the small difference; close exact inputs can subtract exactly.

10. **Apply:** a calculation that is mathematically zero prints `-8.52e-15`. Does that alone prove the algorithm’s algebra is wrong?

> [!success]- Answer
> No. Representation and rounding can explain the residual. Check the computation and its numerical scale rather than assuming either an algebra bug or an automatically harmless error.

## Next

[[17 Number representation teaching prep]] turns these three notes into six short lessons with prerequisite checks, prediction prompts and transfer questions. No material has been marked as learned merely because these notes exist.
