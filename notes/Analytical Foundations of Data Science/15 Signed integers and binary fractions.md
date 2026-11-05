---
topic: Analytical Foundations of Data Science (BUCI091H7), Lecture 5 Part 2, Signed integers and binary fractions
lecture: "lectures/BUCI091H7/Lecture 5 Part 2_default.txt"
status: prepared, not yet taught or assessed
---
# Signed integers and binary fractions

**The question:** how can bits represent a minus sign or a fraction without adding new symbols?
**The answer:** change the interpretation of the patterns. Two’s complement makes ordinary fixed-width addition work for signed integers; fractional positions use negative powers of two.

> [!tip] The one idea
> A bit pattern is not a number until you know its **interpretation and width**. `1110` means 14 unsigned, but −2 in four-bit two’s complement.

Prerequisite: [[14 Binary numbers and arithmetic]]. Timestamps below refer to **Part 2** of Lecture 5. Review limits are in [[13 Number representation]].

> [!note] Not from the lecture
> Short Python checks and the practice questions are added study aids. Four-bit examples shorten the lecturer’s 32-bit negation examples without changing the method.

## Part 1 — Why not reserve a sign bit? (00:00:16–00:03:52)

In **sign-magnitude**, the first bit gives the sign; the remaining bits give the unsigned magnitude. With four bits:

| Pattern | Meaning |
|---|---:|
| `0010` | +2 |
| `1010` | −2 |
| `0000` | +0 |
| `1000` | −0 |

It is easy to read, but has two representations of zero. Worse, ordinary bitwise long addition does not automatically give signed arithmetic:

```text
    0010     +2
  + 1010     −2 in sign-magnitude
  ------
    1100     −4 in sign-magnitude, not zero
```

The lecture makes the same point with +18 and −18 (00:01:58–00:02:22). A sign-magnitude system needs additional arithmetic rules; simply labelling the first bit as a sign is not enough.

## Part 2 — Ones’ complement: invert every bit (00:04:02–00:05:49)

To negate a positive value in **ones’ complement**, change every 0 to 1 and every 1 to 0:

```text
+2: 0010
−2: 1101
```

Adding these patterns produces `1111`, which represents **negative zero** in ones’ complement. All zeros is positive zero, so the two-zero problem remains. The lecture uses this as a stepping stone, not as the arithmetic scheme to develop further.

| Four-bit representation | Range | Zero patterns | Distinct integer values |
|---|---|---|---:|
| Unsigned | 0 to 15 | `0000` | 16 |
| Sign-magnitude | −7 to +7 | `0000`, `1000` | 15 |
| Ones’ complement | −7 to +7 | `0000`, `1111` | 15 |
| Two’s complement | −8 to +7 | `0000` | 16 |

All four rows use 16 **patterns**. A duplicated zero reduces the number of distinct values, not the number of patterns.

## Part 3 — Two’s complement: invert, then add one (00:05:55–00:10:22)

For four-bit two’s complement:

```text
+2:             0010
invert:         1101
add one:      + 0001
                ----
−2:             1110
```

Now add the positive value and its negation:

```text
    0010
  + 1110
  ------
   10000
```

Keep the **four** result bits and discard the carry beyond the width: `0000`. This is the mechanism illustrated in the lecture at 00:06:51–00:07:49.

Negating again uses the same operation:

```text
1110 → invert → 0001 → add one → 0010
```

The n-bit signed range is:

\[
-2^{n-1}\leq x\leq2^{n-1}-1.
\]

The range is asymmetric: four bits have room for −8 but not +8. For the lecture’s 32-bit case:

```python
print(-(2 ** 31), 2 ** 31 - 1)
```

Output:

```text
-2147483648 2147483647
```

### Why does adding one fix the zero problem?

> [!note] Not from the lecture — derivation of its rule
> Interpreted unsigned, inverting an n-bit pattern for x produces \((2^n-1)-x\). Adding one gives \(2^n-x\). Therefore adding x gives \(2^n\), which leaves zero after discarding the carry beyond n bits. Zero itself stays zero under this fixed-width operation. This explains the rule rather than adding a new conversion method to memorise.

To **subtract y from x**, negate y in the same width, then add. For example, four-bit \(5-2\):

```text
    0101      +5
  + 1110      −2
  ------
   10011
```

Keep `0011`: the result is 3. Discarding that carry is correct; it does not mean the signed calculation overflowed.

> [!note] Not from the lecture — boundary check
> The most negative value cannot be positively represented in the same width. Four-bit `1000` is −8; invert-and-add-one gives `1000` again. This is an unrepresentable negation, not evidence that +8 fits.

## Part 4 — Overflow is about the interpreted result (00:10:54–00:13:38)

In four-bit two’s complement, the lecture’s example is:

```text
    0101      +5
  + 0100      +4
  ------
    1001      interpreted as −7
```

The mathematical answer is 9, but 9 lies outside −8 to +7. The stored pattern represents the wrong signed result: **signed overflow** occurred, even though there was **no carry out**.

The second slide example is **−7 + (−6)**, not subtraction of −6; the spoken transcript is misleading here. It produces the low four bits `0011`, interpreted as +3, instead of the unrepresentable −13.

For addition of two representable values in the **same n-bit two’s-complement format**:

- Two positive operands giving a negative result → overflow.
- Two negative operands giving a nonnegative result → overflow.
- Opposite-sign operands → no signed addition overflow.

**Carry out and signed overflow are different questions.** Compare `2 + (−2)`: it has a carry out but no signed overflow.

```python
print(5 + 4, -7 + (-6))
```

Output:

```text
9 -13
```

These are ordinary Python integers, **not four-bit simulation**. The lecture explicitly contrasts Python with fixed-width behaviour at 00:13:21–00:13:38. Do not expect Python’s built-in `int` to wrap at 4 or 32 bits.

> [!note] Not from the lecture — language caution
> Fixed-width bit-pattern arithmetic here is a representation model. Actual languages and numeric libraries differ in whether overflow wraps, raises an error or has other consequences. In particular, do not treat the lecture’s C remark as a guarantee about signed C overflow.

## Part 5 — Fractions continue the same place-value pattern (00:13:46–00:16:03)

There is no new rule for place weights: moving one place right divides the weight by two.

| Binary position | … | 2 | 1 | 0 | point | −1 | −2 | −3 |
|---|---|---|---|---|---|---|---|---|
| Weight | … | 4 | 2 | 1 | . | 1/2 | 1/4 | 1/8 |

Lecture example:

\[
16.625_{10}=16+\tfrac12+\tfrac18=10000.101_2.
\]

```python
print(2 ** 4 + 2 ** -1 + 2 ** -3)
```

Output:

```text
16.625
```

The first bit after the binary point is worth **1/2**, not 1/10. This is binary notation for a fraction, not yet a complete storage format for signed floating-point numbers.

## Part 6 — Decimal fraction → binary: repeatedly multiply by two (00:16:09–00:18:04)

For the fractional part, multiply by two and record the integer part. Continue using **only the remaining fractional part**:

| Current fraction | Times two | Record integer part | Fraction to continue with |
|---:|---:|---:|---:|
| 0.6875 | 1.375 | 1 | 0.375 |
| 0.375 | 0.75 | 0 | 0.75 |
| 0.75 | 1.5 | 1 | 0.5 |
| 0.5 | 1.0 | 1 | 0 |

Read the recorded bits **top to bottom**:

\[
0.6875_{10}=0.1011_2.
\]

```python
print(2 ** -1 + 2 ** -3 + 2 ** -4)
```

Output:

```text
0.6875
```

Why top down? Multiplying by two moves the first fractional binary digit into the units position. So you discover the fractional bits in reading order.

For a mixed value, convert the integer and fractional parts separately and join them at the binary point. Added example: \(5.6875_{10}=101.1011_2\). Trailing zeros after the final fractional bit do not change the value.

> [!warning] Common slips
> - Using “invert the bits” without the final +1 for two’s complement.
> - Changing width midway through a calculation.
> - Calling every carry out “signed overflow”.
> - Treating the top bit of a negative two’s-complement number as an independent sign attached to an unsigned magnitude.
> - Reading fractional bits bottom up, or multiplying the entire previous result instead of its fractional remainder.
> - Assuming every decimal fraction eventually reaches remainder zero. The next note explains why some never do.

## Practice

These are added exercises. State the representation and width before working with a bit string.

1. **Interpret:** what does four-bit `1110` mean unsigned, and in two’s complement?

> [!success]- Answer
> 14 unsigned, −2 in two’s complement. The pattern is identical; the interpretation differs.

2. **Fill the blank:** the five-bit two’s-complement range is __ to __.

> [!success]- Answer
> −16 to +15, from −2⁴ to 2⁴−1.

3. **Negate:** find −3 in four-bit two’s complement.

> [!success]- Answer
> +3 is `0011`; invert to `1100`, then add one: `1101`.

4. **Subtract by adding:** calculate 6 − 3 in four-bit two’s complement.

> [!success]- Answer
> `0110 + 1101 = 10011`; keep `0011`, or 3. No signed overflow.

5. **Spot the error:** “`0010 + 1110 = 10000` has a carry, so the signed sum overflowed.”

> [!success]- Answer
> False. It represents 2 + (−2) = 0, within range. Keep `0000`; a carry out is not the signed-overflow test.

6. **Predict:** does four-bit `0111 + 0001` overflow in two’s complement?

> [!success]- Answer
> Yes. +7 + +1 produces `1000`, interpreted as −8. Two positive operands gave a negative result.

7. **Decode:** what decimal value is `10.101₂`?

> [!success]- Answer
> 2 + 1/2 + 1/8 = 2.625.

8. **Convert:** express 0.375 in binary using multiplication by two.

> [!success]- Answer
> 0.375×2 = 0.75 → 0; 0.75×2 = 1.5 → 1; 0.5×2 = 1 → 1. Read downward: `0.011₂`.

9. **Combine:** express 6.375 in binary.

> [!success]- Answer
> 6 is `110₂`; 0.375 is `0.011₂`; combine them as `110.011₂`.

10. **Explain the directions:** why read integer remainders upward but fractional integer parts downward?

> [!success]- Answer
> Division discovers integer bits from the units upward. Multiplication moves the next fractional bit into the units position, discovering fractional bits from left to right.

## Next

[[16 Floating-point numbers and rounding]] combines a sign, a binary fraction and a power of two into a fixed-width storage format. Lessons 3 and 4 in [[17 Number representation teaching prep]] cover this note one step at a time.
