---
topic: Analytical Foundations of Data Science (BUCI091H7), Lecture 5 Part 1, Binary numbers and arithmetic
lecture: "lectures/BUCI091H7/Lecture 5 Part 1_default.txt"
status: prepared, not yet taught or assessed
---
# Binary numbers and arithmetic

**The question:** how can switches that have only two states represent numbers and do arithmetic?
**The answer:** give each position a value. Decimal uses powers of ten; binary uses powers of two. Carrying and borrowing follow the same positional rule.

> [!tip] The one idea
> A bit has value because of **where it sits**, not just whether it is 0 or 1.

Sources below refer to **Part 1** of Lecture 5. [[13 Number representation]] records the transcription and sampled-slide-review limits. The lesson sequence is [[17 Number representation teaching prep]].

> [!note] Not from the lecture
> Python checks and new practice questions below are study aids, not a reconstruction of the lecturer’s exact code. The conversion methods and main worked numbers follow the recording.

## Part 1 — Why representation matters (00:00:00–00:02:24)

The lecture opens with:

```python
print(101.1 - 101.2 + 0.1)
```

Output on the Python environment used to check these notes:

```text
-8.520961713998076e-15
```

In exact arithmetic the result is zero. That tiny nonzero result is the problem we will explain in [[16 Floating-point numbers and rounding]], not something to memorise now.

First distinguish the **mathematical number** from the **symbols used to represent it**:

| Set | Examples | Why we need it |
|---|---|---|
| Natural numbers, including 0 in this lecture | 0, 1, 2, … | Counting |
| Integers | …, −2, −1, 0, 1, 2, … | Negative whole values too |
| Rational numbers | 1/2, −7/3 | Ratios of integers, denominator nonzero |
| Irrational numbers | √2 | Real values that are not ratios of integers |

Changing the representation does not change the mathematical number: `101₂` and `5₁₀` name the same value.

## Part 2 — Powers and scientific notation (00:02:26–00:07:12)

Start with a concrete calculation: \(2^3=2\times2\times2=8\).

For a nonzero base \(b\):

- \(b^0=1\).
- \(b^{-k}=1/b^k\), so \(2^{-3}=1/8\), **not −8**.
- A negative base is different from a negative exponent: \((-2)^3=-8\).

```python
print(2 ** 3, 2 ** 0, 2 ** -3, (-2) ** 3)
```

Output:

```text
8 1 0.125 -8
```

Scientific notation moves the point and compensates with a power:

\[
1234=1.234\times10^3,\qquad 0.004=4\times10^{-3}.
\]

`1.234e3` means \(1.234\times10^3\); `e` here is notation, not a variable or Euler’s number. A negative exponent makes the magnitude small, not the sign negative. Thus the opening result is negative but extremely close to zero.

## Part 3 — Bits, words and positional value (00:07:21–00:11:50)

At 00:07:41–00:07:47 the lecturer describes the two-symbol alphabet and says, “each one of these switches we would call a bit.”

- A **bit** is a binary digit: 0 or 1.
- A **byte** contains 8 bits.
- A **word** is a group of bits; these lectures mostly use 32-bit words for manageable examples.

> [!note] Not from the lecture — architecture caution
> A machine being “64-bit” does not mean every number, memory access or data type occupies exactly 64 bits. Here, the important width is the width of the **particular representation** being studied.

Compare place values:

\[
257_{10}=2\times10^2+5\times10^1+7\times10^0.
\]

| Position, counting from the right | 2 | 1 | 0 |
|---|---:|---:|---:|
| Decimal weight | 100 | 10 | 1 |
| Binary weight | 4 | 2 | 1 |
| Bits in `101₂` | 1 | 0 | 1 |

Therefore \(101_2=1\times4+0\times2+1\times1=5_{10}\).

```python
print(1 * 2 ** 2 + 0 * 2 ** 1 + 1 * 2 ** 0)
```

Output:

```text
5
```

The subscript identifies the base. The unlabelled string `101` is ambiguous in a discussion using both bases.

## Part 4 — Width and conversion (00:12:00–00:18:03)

**Why are there \(2^n\) patterns?** Each of the n positions has two choices. Multiply those choices: \(2\times2\times\cdots\times2=2^n\).

For **unsigned** n-bit integers those patterns represent:

\[
0\quad\text{through}\quad2^n-1.
\]

There are eight 3-bit patterns, but the largest value is **7**, because zero uses one of them. For 32 bits:

```python
print(2 ** 32, 2 ** 32 - 1)
```

Output:

```text
4294967296 4294967295
```

### Decimal → binary: repeatedly divide by two

Lecture example, 00:13:36–00:15:47:

| Number | Integer quotient after division by 2 | Remainder |
|---:|---:|---:|
| 123 | 61 | 1 |
| 61 | 30 | 1 |
| 30 | 15 | 0 |
| 15 | 7 | 1 |
| 7 | 3 | 1 |
| 3 | 1 | 1 |
| 1 | 0 | 1 |

Read the remainders **bottom to top**: \(123_{10}=1111011_2\).

Why that direction? The first division removes the units bit: \(123=2\times61+1\). Dividing the quotient next reveals the twos bit. You discover the bits from least significant to most significant.

```python
print(123 // 2, 123 % 2)
```

Output:

```text
61 1
```

### Binary → decimal: sum the weights

Lecture reverse check, 00:15:52–00:16:43:

\[
1111011_2=64+32+16+8+0+2+1=123.
\]

Leading zeros do not change an unsigned value. A binary 1 followed by k zeros has value \(2^k\), so `10000₂` is 16, not 10,000.

## Part 5 — Addition: carry at two (00:18:09–00:20:44)

| Column sum | Write in this column | Carry left |
|---|---:|---:|
| 0 + 0 | 0 | 0 |
| 0 + 1 or 1 + 0 | 1 | 0 |
| 1 + 1 | 0 | 1 |
| 1 + 1 + incoming carry 1 | 1 | 1 |

The last two rows work because \(2_{10}=10_2\) and \(3_{10}=11_2\).

Lecture example:

```text
    0011     3
  + 0101     5
  ------
    1000     8
```

Work right to left, including the carry **in each next column**. This example needs four result bits; three bits cannot hold 8.

## Part 6 — Subtraction: borrow a two (00:20:49–00:22:50)

The reverse calculation is:

```text
    1000     8
  - 0101     5
  ------
    0011     3
```

When the column cannot supply enough, borrow from the left. One unit in the next binary column becomes **two units** in this column. A borrow may need to travel through several zero columns. The recording restarts its spoken explanation; the result above is the checked calculation.

> [!warning] Common slips
> - Counting positions from 1 instead of 0 at the right-hand end.
> - Confusing the number of patterns, \(2^n\), with the largest unsigned value, \(2^n-1\).
> - Reading integer-conversion remainders top down.
> - Forgetting an incoming carry or failing to propagate a borrow through zeros.
> - Treating a bit string as signed without being told the representation.

## Practice

Attempt each question before opening its answer. These are newly written questions using the lecture’s methods.

1. **Predict:** what is `2 ** -4`?

> [!success]- Answer
> `0.0625`, or 1/16. A negative exponent means a reciprocal, not a negative result.

2. **Fill the blank:** `10110₂ = 1 × __ + 0 × __ + 1 × __ + 1 × __ + 0 × __`.

> [!success]- Answer
> 16, 8, 4, 2, 1; the value is 22.

3. **Convert:** write 13 in binary using division and remainders.

> [!success]- Answer
> Quotients 6, 3, 1, 0; remainders 1, 0, 1, 1. Read upward: `1101₂`.

4. **Spot the error:** “There are 16 four-bit patterns, so the largest unsigned four-bit number is 16.”

> [!success]- Answer
> The largest is 15. The 16 values run from 0 to 15, inclusive.

5. **Predict:** what decimal value does `100000₂` have?

> [!success]- Answer
> 32: the 1 has five zeros after it, so its weight is 2⁵.

6. **Add by columns:** `0111₂ + 0001₂`.

> [!success]- Answer
> `1000₂`, or 8. Each of the three trailing ones produces a carry.

7. **Subtract by columns:** `10000₂ − 00001₂`.

> [!success]- Answer
> `01111₂`, or 15. The borrow propagates across the zeros.

8. **Explain:** why does the first remainder in decimal-to-binary conversion belong at the right-hand end?

> [!success]- Answer
> Dividing by two leaves a remainder of 0 or 1: the units bit. Subsequent divisions reveal higher positions.

9. **Apply:** does the unsigned four-bit representation have room for the result of `1111₂ + 0001₂`?

> [!success]- Answer
> No. The exact sum is `10000₂` = 16, requiring five bits. Four unsigned bits stop at 15.

## Next

[[15 Signed integers and binary fractions]] asks how the same limited bit patterns can include negative values and fractions. To study with the tutor, use Lesson 1 in [[17 Number representation teaching prep]]; do not assume this note has already been mastered.
