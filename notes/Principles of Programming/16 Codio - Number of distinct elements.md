---
topic: Principles of Programming (BUCI063H7), Topic 3 Codio problem, Number of distinct elements (sorted order, neighbour comparison)
lecture: "Lists and sets (07), Loops (04), Dictionaries, tuples and strings (08)"
---
# Codio: Number of distinct elements

> [!question] The question
> Given a sequence of numbers with all of its elements in ascending order, returns the quantity of distinct elements in it.
>
> Example — Input `1 1 2 3 3`, Output `3`.
> >
> **You may not use sets in this problem.**

**The problem:** given a sequence already in **ascending order**, print how many distinct elements it contains. Sets are forbidden.

| Input | Output |
|---|---|
| `1 1 2 3 3` | `3` |

**The answer in one line:** exploit the sorted order — duplicates sit **next to each other**, so count `1` for the first element and add one whenever an element differs from the one before it.

**Runnable file:** `~/Projects/ai-tutor/codio-solutions/16_distinct_elements.py`

> [!tip] The one idea
> Sorting is what makes this problem easy. In a sorted list a value appears in **one unbroken block**, so "is this a new value?" needs only a look at the **immediate previous** element — not a search of the whole list. The ban on sets is the hint pushing you towards that.

*Built from [[07 Lists and sets]]. All code run in Python.*

---

## Part 1 — Why sorted order is the whole trick

```
1 1 2 3 3
```

Scan left to right, always comparing to the element just before:

| position | element | previous | new? |
|---|---|---|---|
| 0 | 1 | — | **new** (first) |
| 1 | 1 | 1 | same |
| 2 | 2 | 1 | **new** |
| 3 | 3 | 2 | **new** |
| 4 | 3 | 3 | same |

Three "new" rows → the answer.

Compare with an **unsorted** list, `1 2 1 3 2`, where the two `1`s are far apart — neighbour comparison would count wrongly. That is why the problem guarantees ascending order.

> [!warning] This will not work on unsorted input
> If the input were not sorted, you would need a different approach (a set, or a search). The problem's guarantee is load-bearing, not decorative.

---

## Part 2 — Why the count starts at 1

The first element has nothing before it, so its comparison can never fire — but it is still a distinct value. So:

- **start the count at `1`** (pre-counting the first element), and
- **start the loop at index `1`**, because index 0 has no `i-1`.

That pairing is the elegant bit: the loop skips exactly the element you pre-counted.

```python
count = 1
for i in range(1, len(nums)):
    if nums[i] != nums[i-1]:
        count += 1
```

Starting the count at `0` would lose the first element. Starting the loop at `0` would ask for `nums[-1]` — which Python reads as "the **last** element" (negative indexing, [[07 Lists and sets]] 00:05:36), silently comparing the first element with the last. No error, wrong answer.

---

## Part 3 — The solution

```python
num = input()
nums = num.split()

count = 1
for i in range(1, len(nums)):
    if nums[i] != nums[i-1]:
        count += 1

print(count)
```

Run on the example → `3` ✓

| Line | What it does | Why |
|---|---|---|
| `nums = num.split()` | `['1','1','2','3','3']` | a list, so positions and neighbours exist |
| `count = 1` | pre-count the first element | index 0 never enters the loop |
| `for i in range(1, len(nums)):` | `i = 1,2,3,4` | starts at 1 so `i-1` is always valid |
| `if nums[i] != nums[i-1]:` | `True` when the value changed | the new-value test |
| `count += 1` | one more distinct value | `+=` is shorthand for `count = count + 1` |

### No `int()` needed
This problem only **compares and counts** — it never does arithmetic and never sorts. Since `split()` gives matching strings on both sides of the comparison, string equality is the same answer as numeric equality. Converting would add work for no benefit.

> [!note] Where `int()` would be required
> The moment you need **order** (`sort`) or **arithmetic**, strings break. Compare the trap in [[18 Codio - Two sequences]], where `'20' < '4'` is `True`.

---

## Part 4 — The mistake we hit

```python
if i != i+1:
```

`i` is the **position**, not the value. `i != i+1` compares `0` with `1`, then `1` with `2` — **always true**. So `count` would rise on every pass and print the length of the list.

The fix is to index *into* the list on both sides:

```python
if nums[i] != nums[i-1]:
```

Also note it is `i-1` (the **previous** element), not `i+1` (the next). The trace table in Part 1 compares each element with the one above it — that is "backwards", which is why the loop starts at 1.

---

## Part 5 — Tested

| Input | Output |
|---|---|
| `1 1 2 3 3` | `3` |
| `5` | `1` (single element — the loop never runs, so the pre-count stands) |
| `1 2 3 4` | `4` |
| `2 2 2` | `1` |

---

> [!warning] Common slips
> - `if i != i+1` — comparing positions instead of values.
> - `count = 0` — loses the first element.
> - `range(len(nums))` — asks for `nums[-1]` on the first pass (silently the last element).
> - Using `i+1` instead of `i-1`, which also needs `range(len(nums) - 1)`.
> - Putting `print(count)` **inside** the loop, so it prints a running total.

---

## Practice

**1.** For `1 1 2 3 3`, how many times does `count += 1` run?
> [!success]- Answer
> Twice — at index 2 (`2 != 1`) and index 3 (`3 != 2`). Final count is `1 + 2 = 3`.

**2.** Why does the count start at 1 rather than 0?
> [!success]- Answer
> The first element is always a distinct value, but the loop deliberately skips index 0 (it has no previous element). Pre-counting keeps the total right.

**3.** What happens with `count = 0` and the loop starting at 1?
> [!success]- Answer
> The answer is one too low. For `1 1 2 3 3` it would print `2` instead of `3`.

**4.** What does `nums[-1]` mean, and why is it dangerous here?
> [!success]- Answer
> It is Python's **last** element (negative indexing). If the loop started at 0, the first pass would compare the first element with the last — no error, just a wrong count.

**5.** Would this code give the right answer for `1 2 1 3 2`? Why?
> [!success]- Answer
> No — it would print `5`. The repeated `1` and `2` are not adjacent, so neighbour comparison sees all five as new. The problem guarantees sorted input precisely to make this approach valid.

**6.** Why does this problem not need `int()`?
> [!success]- Answer
> It only compares elements with each other and counts. Both sides are strings, so `==` and `!=` behave the same as they would for numbers. No arithmetic, no sorting.

**7.** What does `count += 1` mean in full?
> [!success]- Answer
> `count = count + 1` — take the old value, add one, store it back.

**8.** Write the loop for an **unsorted** list without using sets.
> [!success]- Answer
> ```python
> count = 0
> for x in nums:
>     seen = False
>     for y in nums[:nums.index(x)]:
>         if x == y:
>             seen = True
>     if not seen:
>         count += 1
> ```
> This is a sketch of the approach, not the lecturer's: you must check the **whole earlier part** of the list, which is why sorted input is such a gift. It needs checking carefully before trusting it.

**9.** What does `range(1, len(nums))` produce for `len(nums) == 5`?
> [!success]- Answer
> `1, 2, 3, 4`. The stop value is never included, and the start is 1, so four passes.

**10.** Rewrite the same loop comparing with the **next** element instead.
> [!success]- Answer
> ```python
> count = 1
> for i in range(len(nums) - 1):
>     if nums[i] != nums[i+1]:
>         count += 1
> ```
> Same answer, different direction — but the range must now stop one short, exactly as in [[15 Codio - Neighbours of same sign]].

---

## Next
- Back to [[Principles of Programming/00 Progress]].
- Compare with the membership approach in [[18 Codio - Two sequences]], which answers a different question without relying on order.
