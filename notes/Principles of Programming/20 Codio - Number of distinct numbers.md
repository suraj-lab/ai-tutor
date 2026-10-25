---
topic: Principles of Programming (BUCI063H7), Topic 3 Codio problem, Number of distinct numbers (sets remove duplicates)
lecture: "Lists and sets (07)"
---
# Codio: Number of distinct numbers

> [!question] The question
> Given a sequence of numbers, print how many distinct number are in the sequence.
>
> *Hint: use sets to solve the problem quickly.*
>
> Example — Input `5 3 2 3 2 4`, Output `4`.

| Input | Output |
|---|---|
| `5 3 2 3 2 4` | `4` |

**Runnable file:** `~/Projects/ai-tutor/codio-solutions/20_number_of_distinct_numbers.py`

> [!tip] The one idea
> A set **cannot hold duplicates** — building one from a list silently throws the repeats away. So counting distinct values is `len(set(...))`, with no loop and no comparison.

*Built from [[07 Lists and sets]]. All code run in Python.*

---

## Part 1 — What a set does to duplicates

Lecture 3.2 (00:24:15–00:24:48): defining a set with repeated members does not raise an error, it just **eliminates** them.

| step | value |
|---|---|
| `num.split()` | `['5','3','2','3','2','4']` |
| `set(...)` | `{'5','3','2','4'}` |
| `len(...)` | `4` |

`len` works on sets just as it does on lists and strings (00:01:22–00:01:53).

---

## Part 2 — The code

```python
num = input()
nums = num.split()

print(len(set(nums)))
```

| Line | Why |
|---|---|
| `num.split()` | the line becomes a list of number-strings |
| `set(nums)` | duplicates removed |
| `len(...)` | count what survives |

Three lines. There is nothing to add: no loop, no counter, no `int()`.

### Why no `int()` here
The comparison is between identical strings — `'3'` equals `'3'` — so string identity gives exactly the same grouping as numeric identity. Converting would change nothing.

> [!note] Where this differs from [[16 Codio - Number of distinct elements]]
> That problem **banned** sets and guaranteed sorted input, so it needed a loop comparing neighbours. This one hands you the set and drops the ordering guarantee. Same question, different constraint, different tool.

---

## Part 3 — Tested

| Input | Output |
|---|---|
| `5 3 2 3 2 4` | `4` |
| `1 1 1` | `1` |
| `7` | `1` |
| (empty) | `0` |
| `1 2 3 4 5` | `5` |

---

> [!warning] Common slips
> - Writing a loop with a counter when `set` already does it.
> - `len(nums)` — that counts *elements*, not distinct values. For the example it gives `6`, not `4`.
> - `set(num)` instead of `set(nums)` — that makes a set of **characters** `{'5',' ','3',…}`, because `num` is still one string.
> - Adding `int()` around each element for no reason.

---

## Practice

**1.** What is `len(nums)` for the example, and why is it wrong?
> [!success]- Answer
> `6`. That counts every element including repeats. Distinct values need `len(set(nums))`.

**2.** What does `set('5 3 2 3 2 4')` give, and why is it not the same as `set(nums)`?
> [!success]- Answer
> A set of **characters** — `{'5', '3', '2', ' ', '4'}` — because `set` on a string iterates its characters, spaces included. `nums` is already a list of number-strings.

**3.** Why is no `int()` needed?
> [!success]- Answer
> Identical strings are identical, so `'3'` groups with `'3'` exactly as `3` would. Nothing is compared numerically.

**4.** What does an empty input line produce here?
> [!success]- Answer
> `''.split()` gives `[]`, so `set()` is empty and `len` is `0`. No crash.

**5.** Without sets, how would you count distinct values?
> [!success]- Answer
> A loop with a counter and a membership test — roughly:
> ```python
> count = 0
> seen = []
> for x in nums:
>     if x not in seen:
>         seen.append(x)
>         count += 1
> ```
> More code for the same answer. This is the shape [[16 Codio - Number of distinct elements]] uses, though it exploits sorted order instead of a `seen` list.

---

## Next
- Back to [[Principles of Programming/00 Progress]].
- Compare with [[16 Codio - Number of distinct elements]] (no sets, sorted input) and [[21 Codio - Number of common numbers]] (sets again).
