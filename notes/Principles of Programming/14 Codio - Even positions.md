---
topic: Principles of Programming (BUCI063H7), Topic 3 Codio problem, Even positions (strings, lists, indexing)
lecture: "Lists and sets (07), Dictionaries, tuples and strings (08), Objects, methods and mutation (06)"
---
# Codio: Even positions

> [!question] The question
> Read a single line of text containing a sequence of numbers (separated by space). Print a single line containing all the elements with an even positions of the input sequence.
>
> Example — Input `13 4 23 4 5 6`, Output `13 23 5`.
> >
> *Hint: Use `s.split()`, where `s` is a string, to obtain a list of strings resulting from splitting `s` by space.*

**The problem:** read one line of space-separated numbers. Print a single line containing the elements at **even positions** of that sequence.

| Input | Output |
|---|---|
| `13 4 23 4 5 6` | `13 23 5` |

Hint given by Codio: *Use `s.split()`, where `s` is a string, to obtain a list of strings resulting from splitting `s` by space.*

**The answer in one line:** split the line into a list, loop over the **positions** with `range(len(...))`, keep the ones where `i % 2 == 0`, and print with `end=" "`.

**Runnable file:** `~/Projects/ai-tutor/codio-solutions/14_even_positions.py`

> [!tip] The one idea
> `input()` gives you **one string**, including the spaces. `split()` turns it into a **list**, one item per number. Then *position* is a list index — and list indexes start at **0**, so the "even positions" are indexes `0, 2, 4, …`, not `1, 3, 5, …`.

*Built from [[07 Lists and sets]] and [[08 Dictionaries, tuples and strings]]. All code run in Python.*

---

## Part 1 — String vs list, and why `split()` is the hinge

| Thing | Value for the example | What `[0]` gives |
|---|---|---|
| `s` (the raw input) | `'13 4 23 4 5 6'` | `'1'` — the first **character** |
| `s.split()` | `['13', '4', '23', '4', '5', '6']` | `'13'` — the first **number** |

That's the whole reason for `split()`. Without it you index characters; with it you index numbers. Splitting by space is covered in [[08 Dictionaries, tuples and strings]] (00:31:05–00:31:55).

Note the list elements are **strings** (`'13'`, not `13`) — `split()` always gives strings. For this problem you never do arithmetic, so that doesn't matter.

---

## Part 2 — Indexing, including the honest count

List indexing from [[07 Lists and sets]] (00:04:03–00:04:39, and 00:06:19–00:06:44 on valid ranges):

| Index | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|---|
| Element | `13` | `4` | `23` | `4` | `5` | `6` |

Even indexes → `13 23 5`. That matches the expected output, which confirms "even position" means **0, 2, 4** here, not 1, 3, 5.

> [!warning] The count that bit us
> `len(s)` is **13** (characters, spaces included). `len(numbers)` is **6** (the numbers). If your loop length comes from `len(s)`, you loop over characters by accident.

---

## Part 3 — Looping over positions

The two loop shapes from [[07 Lists and sets]]:

```python
for i in range(len(numbers)):      # 00:06:48–00:09:56 — positions
    print(i, numbers[i])
```

```python
for x in numbers:                  # 00:10:28–00:11:50 — values
    print(x)
```

This problem needs **positions**, because the test is *about* the position (`is i even?`), not about the value. The value `4` appears at index 1 and at index 3 — one is kept and one dropped. Only the index can tell them apart.

That is the general rule and it is worth memorising:

| what the loop does with each element | loop shape |
|---|---|
| reads it (compare, print, membership test, append) | **values** — `for x in nums` |
| needs its position (even/odd, compare to neighbour, write back into the slot) | **positions** — `for i in range(len(nums))` |

---

## Part 4 — The solution

```python
s = input()

numbers = s.split()

for i in range(len(numbers)):
    if i % 2 == 0:
        print(numbers[i], end=" ")
```

Run on the example → `13 23 5` ✓

| Line | What it does | Why |
|---|---|---|
| `s = input()` | read the line into `s` | a bare `input()` throws the line away |
| `numbers = s.split()` | `['13','4','23','4','5','6']` | `split()` **returns** a list — you must store it |
| `for i in range(len(numbers)):` | `i = 0,1,2,3,4,5` | positions, because the test is about the position |
| `if i % 2 == 0:` | `True` for 0, 2, 4 | `%` is the remainder; even numbers leave 0 |
| `print(numbers[i], end=" ")` | prints `13`, `23`, `5` | `numbers[i]` looks up the **value** at position `i`; `end=" "` stops `print` starting a new line |

> [!note] Not from the recorded lectures
> `end=" "` does not appear in the transcripts I have. `print` finishes with a new line by default, so without it each number lands on its own line. `end=" "` replaces that with a space. Probably from the live lecture — worth checking the slides.

### Why `%` and not something else
`i % 2` is the remainder of `i` divided by two: `0 % 2 == 0`, `1 % 2 == 1`, `2 % 2 == 0`… So `== 0` means even. (The same operator is the usual test for "is a number divisible by something".)

---

## Part 5 — The mistakes we hit (all reproduced)

| # | What was written | What happened | The fix |
|---|---|---|---|
| 1 | `num = input()` then `space = s.split()` | `NameError: name 's' is not defined` | the name in `split` must be the name you read into: `num.split()` |
| 2 | `s.split(num)` | `num` is passed as the **separator** | `split()` with nothing in the brackets splits on spaces |
| 3 | `for i in len(num):` | `TypeError: 'int' object is not iterable` — `len` gives one number | `for i in range(len(num)):` |
| 4 | `print(numbers[i])` alone | every number on its own line | `print(numbers[i], end=" ")` |
| 5 | `if i == 0 or i == 2 or i == 4:` | works for 5 numbers only | `i % 2 == 0` works for any length |

### Why you cannot loop over `len(...)` on its own
`len(numbers)` is a single integer, `6`. A `for` loop needs something with many items. `range(6)` gives `0,1,2,3,4,5` — the positions — which is what you wanted all along.

---

## Part 6 — Tested

| Input | Output |
|---|---|
| `13 4 23 4 5 6` | `13 23 5` |
| `1 2` | `1` |
| `7` | `7` |
| `1 2 3 4` | `1 3` |

---

> [!warning] Common slips
> - Splitting a variable you never assigned (`s` vs `num`).
> - Passing an argument to `split` when you meant the default space split.
> - `for i in len(...)` instead of `for i in range(len(...))`.
> - Taking the length from the raw string (13) instead of the list (6).
> - Printing without `end=" "`, so each number goes on its own line.
> - Assuming "even position" means the 2nd, 4th… — Python indexes start at 0, so it is the 1st, 3rd, 5th.

---

## Practice

**1.** For `s = "13 4 23 4 5 6"`, what are `len(s)` and `len(s.split())`?
> [!success]- Answer
> `13` and `6`. The first counts characters (spaces included), the second counts numbers. Always take the loop length from the **list**.

**2.** Why does `for i in len(numbers):` fail, and what is the fix?
> [!success]- Answer
> `len` returns one integer, and you cannot loop over an integer (`TypeError: 'int' object is not iterable`). Wrap it: `for i in range(len(numbers)):`.

**3.** Predict the output: `"7 8 9 10".split()`, looped with `if i % 2 == 0: print(numbers[i], end=" ")`.
> [!success]- Answer
> `7 9 `. Indexes 0 and 2 are even, giving `7` and `9`.

**4.** What does `print("a", "b")` output, and what does `print("a", end=" "); print("b")` output?
> [!success]- Answer
> First: `a b` on **one** line (print adds a space between arguments). Second: also `a b` on one line — but only because `end=" "` cancelled the new line that would normally split them.

**5.** What is `10 % 2` and `11 % 2`? What does that tell you about an even test?
> [!success]- Answer
> `0` and `1`. Even numbers leave remainder 0, so `x % 2 == 0` tests evenness.

**6.** If the problem asked for **odd** positions instead, what one thing changes?
> [!success]- Answer
> The condition: `if i % 2 == 1:`. The loop and the print stay the same.

**7.** Why does this problem need the **positions** loop rather than `for x in numbers`?
> [!success]- Answer
> Because the decision depends on the **position**, not the value. `4` appears twice and must be printed once. `for x in numbers` gives you values only — no position to test.

**8.** What does `s.split("4")` give for `s = "13 4 23 4 5 6"`, and why is that not what the hint wants?
> [!success]- Answer
> It cuts the string at every `4` instead of at spaces, so you get pieces that are not the numbers. The hint wants the default `split()`, which splits on whitespace.

**9.** Write the whole program again from memory.
> [!success]- Answer
> ```python
> s = input()
> numbers = s.split()
> for i in range(len(numbers)):
>     if i % 2 == 0:
>         print(numbers[i], end=" ")
> ```

---

## Next
- Back to [[Principles of Programming/00 Progress]].
- Carry the values-vs-positions rule into [[15 Codio - Neighbours of same sign]].
