---
topic: "Principles of Programming: Functional programming and comprehensions"
lecture: "Functional programming and list comprehension expressions_default.mp4"
source: "lectures/BUCI063H7/Functional programming and list comprehension expressions_default.txt; selected video frames"
---
# Functional programming and comprehensions

**The question:** How can we transform a collection without writing a separate loop and growing a list ourselves?
**The answer:** A comprehension states what each result is, where its input comes from, and optionally which inputs to keep.

> [!tip] The one idea
> Read `[expression for x in collection if condition]` as: take each `x`, keep it if the condition passes, then put the expression's value into a new list.

**Source:** [timestamped transcript](../../../lectures/BUCI063H7/Functional%20programming%20and%20list%20comprehension%20expressions_default.txt), 19 min 33 s. On-screen code checked in [source review](../../../lectures/BUCI063H7/functional-review/README.md). **Prepared, not taught.** Prerequisites: [[04 Loops]], [[05 Functions]], [[07 Lists and sets]], [[08 Dictionaries, tuples and strings]]. Course-topic number is not inferred from the note number.

## Part 1 — A different programming style (00:00:00–00:04:57)

**Lecture method:** contrast programming paradigms, then explain the functional approach's motivations.

A *paradigm* is a way of organising a program. The lecturer contrasts these styles:

| Style | What the lecture associates with it |
|---|---|
| Imperative | Loops, `if` statements, global variables |
| Procedural | Functions |
| Object-oriented | Objects with state and behaviour |
| Functional | Output depends on input parameters, not changing outside state |

The key restriction is that output is “dependent only on the input parameters” (00:01:02–00:01:16). The lecturer also minimises loops and local variables. Recursion is named as a later topic (00:01:53–00:02:06), **not worked here**; there is no recursion lesson in this note.

**Worked reading of this lecture's later example:** `is_even(4)` gives `True` because it checks the input `4`; it does not need a global setting to decide. Its implementation appears in Part 9, at the point where the recording introduces it.

Why bother? Independent functions are easier to test and debug (00:02:27–00:03:26), can be combined for larger problems (00:03:26–00:03:57), and suit parallel computing (00:03:57–00:04:57). The lecturer mentions Google's MapReduce as context, but does not implement parallel execution here.

> [!note] Not from the lecture — scope caution
> Using a comprehension does not automatically make a Python program run in parallel; the recording provides no such execution method.

## Part 2 — From a for-loop to a list (00:04:57–00:08:37)

**Lecture method:** iterate directly over the tuple `(1, 2, 3)`, then put the same iteration inside square brackets.

An *iterable* supplies elements to a `for` loop. The recording uses this exact tuple and names:

```python
collection_a = (1, 2, 3)
for x in collection_a:
    print(x)
```

```text
1
2
3
```

The comprehension creates one list instead of printing three separate values:

```python
list_a = [x for x in collection_a]
print(list_a)
print(type(list_a))
```

```text
[1, 2, 3]
<class 'list'>
```

| Piece | Meaning |
|---|---|
| `[ ... ]` | Make a list |
| First `x` | Value to put in that list |
| `for x in collection_a` | Supply each input value in turn |

The lecturer calls the notation “syntactic sugar” (00:08:17–00:08:31): a shorter way to express the operation.

## Part 3 — Materialising a collection (00:08:37–00:09:38)

**Lecture method:** contrast processing elements in the earlier loop with constructing the list in memory.

*Materialise* means actually create the collection and its elements in memory. In Part 2, `list_a` holds all three result values together. The original tuple still exists:

```text
collection_a ──→ tuple (1, 2, 3)
list_a       ──→ list  [1, 2, 3]
```

The result has a new collection type; the comprehension has not changed the tuple into a mutable object. The three-value example is small, but creating an entire extra result matters for large collections. [[47 Iterators]] follows the lecture's later alternative.

## Part 4 — A set comprehension (00:09:38–00:10:27)

**Lecture method:** change the outside brackets to braces.

```python
set_a = {x for x in collection_a}
print(set_a)
print(type(set_a))
```

```text
{1, 2, 3}
<class 'set'>
```

This is the recording's displayed set; the display order is not a promise. A set stores distinct values; it is not an ordered list.

| Outside notation | Result |
|---|---|
| `[x for x in collection_a]` | List |
| `{x for x in collection_a}` | Set |

## Part 5 — Keep only selected inputs (00:10:27–00:11:23)

**Lecture method:** add the trailing condition `if x >= 2`.

```python
list_a = [x for x in collection_a if x >= 2]
print(list_a)
```

```text
[2, 3]
```

| Input `x` | `x >= 2` | Included? |
|---|---|---|
| 1 | False | No |
| 2 | True | Yes: 2 |
| 3 | True | Yes: 3 |

The condition selects inputs; it is not the value put into the result.

## Part 6 — Two collections: nested iteration (00:11:23–00:13:01)

**Lecture method:** put two `for` clauses in the same comprehension and build a tuple `(x, y)` for every pairing.

```python
collection_b = ['a', 'b', 'c']
list_c = [(x, y) for x in collection_a for y in collection_b]
print(list_c)
```

```text
[(1, 'a'), (1, 'b'), (1, 'c'), (2, 'a'), (2, 'b'), (2, 'c'), (3, 'a'), (3, 'b'), (3, 'c')]
```

Read the clauses in order: hold `x = 1`, run through **all** three `y` values, then move to `x = 2`. This is not pairwise matching.

```text
x = 1 → (1,'a') (1,'b') (1,'c')
x = 2 → (2,'a') (2,'b') (2,'c')
x = 3 → (3,'a') (3,'b') (3,'c')
```

The lecturer temporarily misspells `collection_a`, gets `NameError`, and fixes it (frame 00:12:40). The working expression above follows the corrected code.

## Part 7 — Transform each value (00:13:01–00:14:55)

**Lecture method:** replace the first `x` with an arithmetic expression.

```python
list_d = [x ** 2 for x in collection_a]
print(list_d)
```

```text
[1, 4, 9]
```

`for x ...` supplies `1`, `2`, `3`; `x ** 2` produces `1`, `4`, `9`. A function call can occupy that expression position too.

The lecturer recommends expanding comprehensions into ordinary or nested loops while learning them (00:14:24–00:14:42), and warns that **not every existing loop** can be replaced by a comprehension (00:14:42–00:14:55). Do not force one onto every problem.

## Part 8 — Read numbers from one input line (00:14:55–00:17:22)

**Lecture method:** `input()`, then `.split()`, then `int(x)` for each string.

```python
nums = [int(x) for x in input().split()]
print(nums)
```

With input `1 3 5 2 6` (visible at 00:16:20):

```text
[1, 3, 5, 2, 6]
```

| Stage | Value |
|---|---|
| `input()` | `'1 3 5 2 6'` |
| `.split()` | `['1', '3', '5', '2', '6']` |
| Each `int(x)` | Converts one string to an integer |
| Finished list | `[1, 3, 5, 2, 6]` |

Do not read this as one unexplained trick: identify what each function returns. The lecturer warns that heavily nested comprehensions can become “opaque or unreadable” (00:17:04–00:17:14).

## Part 9 — A function in the condition (00:17:22–00:19:32)

**Lecture method:** define `is_even`, then call it in the trailing condition.

```python
def is_even(x):
    return x % 2 == 0

lista = [1, 2, 3, 4]
listb = [x for x in lista if is_even(x)]
print(listb)
```

```text
[2, 4]
```

The function answers a question about each input. A `True` result means keep the **original `x`**, not put `True` into the result. The lecturer requires a Boolean result for this predicate (00:17:31–00:17:37).

> [!warning] Common slips
> - Putting the condition at the front rather than after the `for` clause used here.
> - Reading two `for` clauses as pairing positions rather than nested iteration.
> - Forgetting `int(x)`: `.split()` supplies strings, not integers.
> - Assuming the source collection is overwritten by creating the result.
> - Introducing comprehensions into earlier exercises where the allowed methods excluded them. This note does not change those exercise rules.

## Practice

Tutor-written variations using only the lecture's methods; not additional lecturer questions. Predict before revealing. Computations checked in `lectures/BUCI063H7/functional-review/verify.py`.

1. Which matters to the output of a function in the functional style: input parameters or a changing global setting?
   > [!success]- Answer
   > Input parameters; the lecture excludes references to global variables from these functions.

2. Predict `[x for x in (4, 1, 4)]`.
   > [!success]- Answer
   > `[4, 1, 4]`; a list comprehension preserves these input values and their order.

3. What values are in `{x for x in (4, 1, 4)}`?
   > [!success]- Answer
   > The set `{1, 4}`; repeated values are not separate set elements. No display order is promised.

4. Predict `[x for x in (1, 2, 3) if x >= 2]`.
   > [!success]- Answer
   > `[2, 3]`; only those inputs meet the condition.

5. Fill the expression: `[___ for x in (1, 2, 3)]` should give `[1, 4, 9]`.
   > [!success]- Answer
   > `x ** 2`; the first expression determines the output value.

6. Predict `[x * x for x in (1, 2, 3) if x >= 2]`.
   > [!success]- Answer
   > `[4, 9]`; select inputs 2 and 3, then square them.

7. Predict `[(x, y) for x in (1, 2) for y in ['a', 'b']]`.
   > [!success]- Answer
   > `[(1, 'a'), (1, 'b'), (2, 'a'), (2, 'b')]`; the second clause runs fully for each `x`.

8. Input is `7 2 9`. What does `[int(x) for x in input().split()]` create?
   > [!success]- Answer
   > `[7, 2, 9]`; each split string is converted to an integer.

9. Is `[x for x in lista if is_even(x)]` a list of Booleans or selected values?
   > [!success]- Answer
   > Selected values: `[2, 4]` for the lecture's `lista`; the Boolean decides inclusion only.

10. Write `even_values(values)` using the lecture's `is_even` and a comprehension.
    > [!success]- Answer
    > ```python
    > def even_values(values):
    >     return [x for x in values if is_even(x)]
    > ```
    > It constructs a new list from the inputs whose predicate result is `True`.

## Next

Practise in [[Worksheet 45 comprehensions]]. Then [[46 Higher-order functions]] explains passing the function itself. Teaching route: [[49 Functional programming teaching prep]].
