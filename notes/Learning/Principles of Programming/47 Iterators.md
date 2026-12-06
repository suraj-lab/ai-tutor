---
topic: "Principles of Programming: Iterators"
lecture: "Iterators_default.mp4"
source: "lectures/BUCI063H7/Iterators_default.txt; selected video frames"
---
# Iterators

**The question:** Must we create every transformed value before we can examine the first one?
**The answer:** No. An iterator can supply one value at a time; the lecture uses a parenthesised comprehension-style expression and `next()` or a `for` loop.

> [!tip] The one idea
> `[square(x) for x in list_x]` builds the whole list. `(square(x) for x in list_x)` supplies squares as they are requested.

**Source:** [timestamped transcript](../../../lectures/BUCI063H7/Iterators_default.txt), 14 min 27 s. Code, slides and corrections checked in [source review](../../../lectures/BUCI063H7/functional-review/README.md). **Prepared, not taught.** Read [[45 Functional programming and comprehensions]] first. The hint section refers back to [[46 Higher-order functions]].

## Part 1 — Why building an extra list costs memory (00:00:01–00:03:27)

**Lecture method:** search the squares of a collection for 9, first using a materialised list.

An *iterable* supplies elements to a `for` loop. The lecture names lists, sets, strings and `range`. The starting program shown at 00:01:25 is:

```python
def square(x):
    return x * x

list_x = [1, 3, 7, 8, 11]
y = [square(x) for x in list_x]
i = 0
while i < len(y):
    if y[i] == 9:
        print(True)
        break
    i += 1
```

```text
True
```

`y` is already `[1, 9, 49, 64, 121]` **before the search starts**. Even though the match is the second value, all five squares were computed and stored.

```text
source → [1, 3, 7, 8, 11]
                  ↓ square every value first
extra  → [1, 9, 49, 64, 121]
                  ↓ then search
```

> [!note] Source precision
> The spoken explanation at 00:03:03 says the loop processes every element, but the displayed code already contains `break`. The clear inefficiency is the entire extra list constructed **before** the loop; do not teach that this first search necessarily scans all values.

The lecturer increases the input size with `range` to motivate the memory problem. We do not run the intentionally memory-exhausting version.

## Part 2 — Produce the next square on demand (00:03:27–00:06:55)

**Lecture method:** replace the square brackets with parentheses, then request the next value using `next()`.

```python
list_x = range(0, 1000)
it_squares_x = (square(x) for x in list_x)
while True:
    next_value = next(it_squares_x)
    if next_value == 9:
        print(True)
        break
```

```text
True
```

The expression is a generator expression, which supplies the iterator used by the lecture. The recording primarily calls it an iterator; this is **not a tuple comprehension**.

| Request | `x` supplied by range | Next square | Action |
|---|---|---|---|
| First `next` | 0 | 0 | Continue |
| Second | 1 | 1 | Continue |
| Third | 2 | 4 | Continue |
| Fourth | 3 | 9 | Print and stop |

No list of 1,000 squares is built. Later squares are not requested after `break`.

> “We only go as far as we need to in order to solve the problem.” (00:06:25–00:06:37)

The lecturer calls this *lazy evaluation*: calculate values when needed, and stop requesting them once the task is answered. This describes this search; it is not a measured promise that every iterator-based program is faster.

## Part 3 — Exhaustion and StopIteration (00:06:55–00:08:16)

**Lecture method:** change the range to even numbers so no square equals 9; observe what happens to `next()`.

With `list_x = range(0, 1000, 2)`, the same `while True` version reaches the end without a match. Its unhandled exception is:

```text
StopIteration
```

A small version makes the same behaviour visible without a long search:

```python
it_squares_x = (square(x) for x in [1, 2])
print(next(it_squares_x))
print(next(it_squares_x))
```

```text
1
4
```

A further `next(it_squares_x)` raises `StopIteration`: there is no third value. This small input is a tutor-sized replay of the demonstrated exhaustion, not a different search method.

The lecturer names catching the exception as one option, referring back to the earlier exceptions topic. His worked rewrite here uses a `for` loop instead, so that is the method continued below.

## Part 4 — Let for handle the housekeeping (00:08:16–00:09:49)

**Lecture method:** iterate directly over the iterator; change the condition to use the loop variable `y`.

```python
list_x = range(0, 1000)
it_squares_x = (square(x) for x in list_x)
for y in it_squares_x:
    if y == 9:
        print(True)
        break
```

```text
True
```

`for` obtains each next value and finishes cleanly when the iterator is exhausted. It removes the explicit `next()` call and the need to handle exhaustion yourself.

Change only the source to `range(0, 1000, 2)` and recreate `it_squares_x`: this program ends with **no output**, not `False`, and no unhandled `StopIteration`. The task was to print `True` on a match; the recording does not add a `False` branch.

> [!warning] The recording edits the code live
> At frame 00:09:00 the condition still temporarily says `next_value == 9`. The lecturer corrects it to `y == 9` at 00:09:07–00:09:20. The example above is the corrected version, not the intermediate editor state.

## Part 5 — Brackets and available operations (00:09:49–00:10:57)

**Lecture method:** compare the three outer-bracket forms.

| Expression | Result described in the lecture |
|---|---|
| `[square(x) for x in list_x]` | A materialised list |
| `{square(x) for x in list_x}` | A materialised set |
| `(square(x) for x in list_x)` | An iterator supplying squares on demand |

For `[1, 2]`, the collection forms hold the values 1 and 4 together; the iterator yields 1, then 4 when requested. The lecture's working tools for the iterator are `next()` and `for`, rather than treating it as an indexed list.

> [!note] Not from the lecture — terminology caution
> The recording says tuple immutability is why there is no tuple comprehension. Keep the practical syntax fact: parentheses here produce an iterator, not a tuple. The recording does not establish a general proof from immutability; no such proof is supplied in this lesson.

## Part 6 — Materialise an iterator, or iterate a collection (00:10:57–00:12:59)

**Lecture method:** pass the iterator to `list`, `set` or `tuple`; use `iter` for the reverse direction.

The slide lists these as alternative conversions. Use a fresh iterator for each independent demonstration:

```python
it_squares_x = (square(x) for x in [1, 2])
y = list(it_squares_x)
print(y)

it_squares_x = (square(x) for x in [1, 2])
y = tuple(it_squares_x)
print(y)

it_squares_x = (square(x) for x in [1, 2])
y = set(it_squares_x)
print(y)
```

```text
[1, 4]
(1, 4)
{1, 4}
```

Set display order is not part of the promised result. Each conversion reads through its iterator to build a concrete collection.

For the reverse direction, the slide uses:

```python
x = {1, 2, 3}
it_over_x = iter(x)
```

This produces an iterator over the set; it does not prescribe an ordering for those values. The next slide shows `y = list(x)` as equivalent in result to `y = list(iter(x))` for this conversion. Converting large collections creates concrete results and costs time and memory, so convert “as little as possible” (00:12:46–00:12:59).

> [!note] Not from the lecture — checked consumption detail
> A consumed iterator does not restart. That is why the examples above recreate it between conversions. For a small checked replay, `it = (x*x for x in [1, 2])`: after `next(it)` gives 1, `list(it)` gives `[4]`, and another `list(it)` gives `[]`. This makes explicit what the slide's alternative conversion lines do not explain.

## Part 7 — Iterator type hints (00:12:59–00:14:26)

**Lecture method:** import `Iterator` and put the yielded type in square brackets.

```python
from typing import Iterator

list_x = [1, 2, 3]
it_squares_x: Iterator[int] = (square(x) for x in list_x)
print(next(it_squares_x))
```

```text
1
```

`Iterator[int]` says successive values are integers; it does not turn the object into a list. As in [[30 Type hints basics]], annotations support readability and static checks, not runtime conversion.

> [!note] Not from the lecture — checked slide correction
> The slide at 00:13:45 also annotates `range(0, 1000, 2)` as `Iterator[int]`. In Python, `range` is **iterable**, not itself an iterator: `next(range(3))` raises `TypeError`. The example above retains the lecture's valid generator annotation and leaves the source collection unannotated. No new annotation method is introduced.

> [!warning] Common slips
> - Calling the parenthesised expression a tuple.
> - Assuming `next()` after exhaustion returns `None` or `False`.
> - Leaving `next_value` in the condition after changing the loop variable to `y`.
> - Expecting `False` from a program that only prints on a match.
> - Materialising a full list before a search and still expecting that conversion to be lazy.

## Practice

Tutor-written variations using the lecture's demonstrated methods; outputs and exceptions checked in `functional-review/verify.py`.

1. Which form builds every square immediately: square brackets or parentheses?
   > [!success]- Answer
   > Square brackets; the list comprehension materialises the result list.

2. Is `(x*x for x in [1, 2])` a tuple?
   > [!success]- Answer
   > No; it supplies the iterator used by this lecture.

3. What do the first two `next()` calls on that iterator return?
   > [!success]- Answer
   > 1, then 4; one square is supplied per request.

4. What happens on the third call?
   > [!success]- Answer
   > `StopIteration` is raised because there are no values left.

5. Fill the missing word: `for y ___ it_squares_x:`.
   > [!success]- Answer
   > `in`; the loop gets values directly from the iterator.

6. The source is `range(0, 6, 2)`. Which squares are supplied?
   > [!success]- Answer
   > 0, 4, 16; the input values are 0, 2, 4.

7. What does the corrected search print for that source when looking for 9?
   > [!success]- Answer
   > Nothing; the `for` loop finishes cleanly with no match.

8. Write the statement that turns a fresh `it_squares_x` into a tuple.
   > [!success]- Answer
   > `y = tuple(it_squares_x)`; this materialises the remaining values as a tuple.

9. What does `Iterator[int]` say about the values supplied? Does it change execution?
   > [!success]- Answer
   > It hints that successive supplied values are integers; annotations do not change runtime execution.

10. Using the lecture's `for` method, write the search body that prints `True` and stops on a square of 9.
    > [!success]- Answer
    > ```python
    > for y in it_squares_x:
    >     if y == 9:
    >         print(True)
    >         break
    > ```
    > `for` handles exhaustion; `break` stops when the match is found.

## Next

[[Worksheet 47 iterators]], then [[48 Map filter and built-in functions]]. Teaching route: [[49 Functional programming teaching prep]].
