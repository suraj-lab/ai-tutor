---
topic: Principles of Programming (BUCI063H7), Topic 3 Codio problem, Swap min and max (tracking indices, item assignment)
lecture: "Lists and sets (07), Objects, methods and mutation (06)"
---
# Codio: Swap min and max

> [!question] The question
> Given a sequence of numbers, swap the minimal and maximal elements of it. Print the resulting sequence. For simplicity, only consider the sequence without repeating numbers as input.
>
> Example — Input `5 7 3 2 1 6`, Output `5 1 3 2 7 6`.

**The problem:** given a sequence of numbers with no repeats, swap the smallest and largest elements, then print the sequence.

| Input | Output |
|---|---|
| `5 7 3 2 1 6` | `5 1 3 2 7 6` |

**The answer in one line:** track the **index** of the smallest and the index of the largest, then swap the two slots with one tuple assignment.

**Runnable file:** `~/Projects/ai-tutor/codio-solutions/17_swap_min_max.py`

> [!tip] The one idea
> You are not swapping the *numbers*, you are swapping the *slots they sit in*. That is why you track **indices** (`min_i`, `max_i`) rather than the values — a value tells you what to swap but not **where** to put it.

*Built from [[07 Lists and sets]] and [[06 Objects, methods and mutation]]. All code run in Python.*

---

## Part 1 — Value or index?

| You store | You learn | Can you swap? |
|---|---|---|
| the smallest **value** (`min_val = 1`) | what the minimum is | ✗ you don't know which slot to change |
| the smallest **index** (`min_i = 4`) | where it is | ✓ `nums[4]` is both readable and writable |

A list slot works on both sides of `=`. That is the mutability from [[06 Objects, methods and mutation]] (00:07:20–00:10:30) and the item assignment from [[07 Lists and sets]] (00:15:05–00:15:47):

```python
nums[4] = 99      # write
print(nums[4])    # read
```

So the search keeps indices, and only the final swap touches the list.

---

## Part 2 — Finding the two positions in one pass

```python
min_i = 0
max_i = 0

for i in range(len(nums)):
    if int(nums[i]) < int(nums[min_i]):
        min_i = i
    if int(nums[i]) > int(nums[max_i]):
        max_i = i
```

| Pass | `nums[i]` | `min_i` | `max_i` | what changed |
|---|---|---|---|---|
| start | — | 0 (`5`) | 0 (`5`) | assume position 0 is both |
| i=0 | `5` | 0 | 0 | nothing — `5` is neither below nor above itself |
| i=1 | `7` | 0 | **1** | `7 > 5`, so `max_i` moves |
| i=2 | `3` | **2** | 1 | `3 < 5`, so `min_i` moves |
| i=3 | `2` | **3** | 1 | `2 < 3` |
| i=4 | `1` | **4** | 1 | `1 < 2` |
| i=5 | `6` | 4 | 1 | nothing — `6` is between `1` and `7` |

Final: `min_i = 4` (value `1`), `max_i = 1` (value `7`). That is exactly the pair the example swaps.

Two independent `if`s, not `elif` — an element can be neither, one, or (on the first pass) both extremes.

### Why `int()` is not optional
`nums` comes from `split()`, so the elements are **strings**. String comparison is character-by-character:

| comparison | result | why |
|---|---|---|
| `'10' < '9'` | **`True`** | `'1'` comes before `'9'` |
| `10 < 9` | `False` | real numbers |

With strings, the largest value could be reported as `'9'` when `'10'` is present. Silent, no error, wrong answer.

---

## Part 3 — Two ways to swap

**With a temporary variable** — the version that shows the reasoning:

```python
temp = nums[min_i]
nums[min_i] = nums[max_i]
nums[max_i] = temp
```

Without `temp`, the first assignment destroys the minimum before you can copy it, and both slots end up holding the maximum.

**With tuple assignment** — one line, same result:

```python
nums[min_i], nums[max_i] = nums[max_i], nums[min_i]
```

Python evaluates the whole right-hand side **first** (reading both slots), then assigns. So `temp` is doing nothing extra — it's inside the language. Both forms are correct; the tuple one is what you would normally write.

---

## Part 4 — Printing

The output is one line of space-separated numbers. Two lectured ways:

```python
for x in nums:
    print(x, end=" ")
```

or, if the list already holds numbers:

```python
print(" ".join(nums))     # note: join needs strings — marked "not from the lecture"
```

`print(nums)` on its own gives `['5', '1', '3', '2', '7', '6']` — brackets and quotes, which fails the format.

---

## Part 5 — The solution

```python
s = input()
nums = s.split()

min_i = 0
max_i = 0

for i in range(len(nums)):
    if int(nums[i]) < int(nums[min_i]):
        min_i = i
    if int(nums[i]) > int(nums[max_i]):
        max_i = i

nums[min_i], nums[max_i] = nums[max_i], nums[min_i]

for x in nums:
    print(x, end=" ")
```

---

## Part 6 — Tested

| Input | Output | Note |
|---|---|---|
| `5 7 3 2 1 6` | `5 1 3 2 7 6` ✓ | the problem's example |
| `10 9 3 1` | `1 9 3 10` | proves numeric comparison — string order would pick `9` as max |
| `1 2 3` | `3 2 1` | min and max are the two ends |
| `42` | `42` | one element: swaps with itself, harmless |

---

> [!warning] Common slips
> - Tracking the **value** instead of the **index**.
> - Comparing strings, so `'9'` beats `'10'`.
> - Writing `nums[min_i] = nums[max_i]` and `nums[max_i] = nums[min_i]` back to back — the second line re-reads an already-overwritten slot. Both end up the same value. Use `temp` or the tuple form.
> - Putting the swap **inside** the loop, so it happens on every pass.
> - `print(nums)` instead of one line of bare numbers.
> - Using `elif` for the two tests, so an element can never be compared for both.

---

## Practice

**1.** Why track `min_i` (an index) rather than `min_val` (a value)?
> [!success]- Answer
> Because the swap needs to **write** into the slot. An index lets you both read and write that position; a value alone does not say where it lives.

**2.** What does `nums[min_i], nums[max_i] = nums[max_i], nums[min_i]` do that two separate assignments do not?
> [!success]- Answer
> It reads both values before assigning either, so nothing is destroyed. Two separate assignments overwrite the first slot before its old value has been copied.

**3.** Why does `10 9 3 1` need `int()` in the comparisons?
> [!success]- Answer
> Because as strings `'9' > '10'` is `True`, so `max_i` would point at `9` and the output would be wrong. Numerically `10 > 9`.

**4.** For `5 7 3 2 1 6`, what are `min_i` and `max_i` at the end, and what are the values there?
> [!success]- Answer
> `min_i = 4` (value `1`) and `max_i = 1` (value `7`). The output `5 1 3 2 7 6` confirms both slots changed.

**5.** Why are the two `if`s not `if`/`elif`?
> [!success]- Answer
> They answer different questions — "is this smaller than the current minimum?" and "is this larger than the current maximum?". An element must be tested for both; `elif` would skip the second test whenever the first succeeded.

**6.** What happens if the swap is placed inside the loop?
> [!success]- Answer
> It runs on every pass, using whatever `min_i` and `max_i` currently hold. The list is scrambled, and later passes compare against already-swapped values.

**7.** What does the loop print for a one-element input `42`?
> [!success]- Answer
> `42`. `min_i` and `max_i` are both 0, so it swaps the element with itself.

**8.** Write the search using a `for x in nums` values loop instead. What breaks?
> [!success]- Answer
> You get the values but not their positions, so nothing can be swapped. You would need an extra step (`nums.index(value)`), which fails when there are duplicates. Positions are the right tool — see the rule table in [[14 Codio - Even positions]].

**9.** What does `nums[-1]` give, and could you use negative indexes for this problem?
> [!success]- Answer
> The last element. They would work for reading, but you need to write to the slot as well, and you would still have to find which index holds the min and max first.

**10.** How would you find the **second** smallest element?
> [!success]- Answer
> One approach: after finding `min_i`, loop again and track the smallest value whose index is not `min_i`. As a sketch:
> ```python
> second_i = None
> for i in range(len(nums)):
>     if i != min_i:
>         if second_i is None or int(nums[i]) < int(nums[second_i]):
>             second_i = i
> ```
> This needs checking against edge cases before trusting it.

---

## Next
- Back to [[Principles of Programming/00 Progress]].
- The "index vs value" distinction is sharpened further by [[16 Codio - Number of distinct elements]] and the values-loop rule in [[18 Codio - Two sequences]].
