---
topic: Principles of Programming (BUCI063H7), Topic 3 Codio problem, Number of common numbers (set intersection)
lecture: "Lists and sets (07)"
---
# Codio: Number of common numbers

> [!question] The question
> Given two sequences of numbers, count how many numbers occur in both of them. Do not count repeating numbers more than once (see example).
>
> *Hint: use sets to solve the problem quickly.*
>
> Example — Input `5 3 3 10 40` and `40 3 3 40 1 2`, Output `2`.

| Input | Output |
|---|---|
| `5 3 3 10 40`<br>`40 3 3 40 1 2` | `2` |

**Runnable file:** `~/Projects/ai-tutor/codio-solutions/21_number_of_common_numbers.py`

> [!tip] The one idea
> "In both, counting repeats once" is the definition of set **intersection**. `set()` kills the duplicates on each side, `&` keeps only the values in both, `len` counts them.

*Built from [[07 Lists and sets]]. All code run in Python.*

---

## Part 1 — The three operators

Lecture 3.2 (00:27:00–00:28:22) introduced the set operations:

| operation | symbol | example | result |
|---|---|---|---|
| union | `\|` | `{1,2,3} \| {3,4,5}` | `{1,2,3,4,5}` |
| **intersection** | `&` | `{1,2,3} & {3,4,5}` | `{3}` |
| difference | `-` | `{1,2,3} - {3,4,5}` | `{1,2}` |

This problem wants **intersection** — 00:27:52: *"We can do a set intersection using the ampersand."*

---

## Part 2 — The code

```python
num = input()
num2 = input()

seq1 = num.split()
seq2 = num2.split()

print(len(set(seq1) & set(seq2)))
```

| Step | value for the example |
|---|---|
| `seq1` | `['5','3','3','10','40']` |
| `set(seq1)` | `{'5','3','10','40'}` — the second `3` disappears |
| `seq2` | `['40','3','3','40','1','2']` |
| `set(seq2)` | `{'40','3','1','2'}` — both repeats disappear |
| `&` | `{'3','40'}` |
| `len(...)` | `2` |

### Why `set()` is needed on **both** sides
`&` only works on sets. But more importantly, the duplicates are what the problem warns about: `3 3` and `40 40` would otherwise be counted repeatedly. Turning each list into a set **first** means the repeats are gone before any comparison happens.

---

## Part 3 — Tested

| seq1 | seq2 | output |
|---|---|---|
| `5 3 3 10 40` | `40 3 3 40 1 2` | `2` ✓ |
| `1 2 3` | `4 5 6` | `0` |
| `1 2 3` | `1 2 3` | `3` |
| `7` | `7` | `1` |
| `1 2` | `2 3` | `1` |

---

> [!warning] Common slips
> - A loop with `in` and a counter — works, but ignores the hint and the tool you were given.
> - `set(seq1) & seq2` — `&` needs a set on both sides.
> - `len(set(seq1) + set(seq2))` — `+` is not defined for sets.
> - `|` (union) instead of `&` (intersection) — that counts everything in either, not both.
> - Forgetting that `set()` is what removes the duplicates; `len(seq1) ... len(seq2)` cannot.

---

## Practice

**1.** For the example, what are `set(seq1)` and `set(seq2)`?
> [!success]- Answer
> `{'5', '3', '10', '40'}` and `{'40', '3', '1', '2'}`. Note the repeats are already gone.

**2.** What does `set(seq1) | set(seq2)` give, and why is it not the answer?
> [!success]- Answer
> `{'5','3','10','40','1','2'}` — 6 elements. Union gives everything in **either** sequence; the problem asks for what is in **both**.

**3.** What does `set(seq1) - set(seq2)` give here?
> [!success]- Answer
> `{'5', '10'}`, size 2. Coincidentally the same count as the right answer, but a different set — a good reminder that matching counts is not evidence of a correct method.

**4.** Why must both sides be sets before `&`?
> [!success]- Answer
> `&` between two sets is intersection. On other types it means something else entirely (bitwise AND on integers), so `set(seq1) & seq2` fails or misbehaves.

**5.** If `seq1` had no duplicates at all, would `set(seq1)` still be needed?
> [!success]- Answer
> Yes — `&` requires sets on both sides, and `seq2` may still contain duplicates. Converting both is simplest and always correct.

**6.** What does this print for two empty lines?
> [!success]- Answer
> `0`. Both splits give `[]`, both sets are empty, the intersection is empty, and `len` is `0`.

---

## Next
- Back to [[Principles of Programming/00 Progress]].
- Compare [[20 Codio - Number of distinct numbers]] (counting one set) with this one (comparing two).
