---
topic: "Principles of Programming: Map, filter and built-in functions"
lecture: "Map_ filter and other built-in higher-order functions_default_12c28a3a.mp4"
source: "lectures/BUCI063H7/Map_ filter and other built-in higher-order functions_default.txt; selected video frames"
---
# Map, filter and built-in functions

**The question:** Which ready-made functions transform, select, number, pair and sort collection values?
**The answer:** `map`, `filter`, `enumerate`, `zip` and `sorted` each perform one of those jobs.

> [!tip] The one idea
> Choose by the job: **map transforms**, **filter selects**, **enumerate numbers**, **zip pairs**, **sorted returns a sorted list**.

**Source:** [timestamped transcript](../../../lectures/BUCI063H7/Map_%20filter%20and%20other%20built-in%20higher-order%20functions_default.txt), 13 min 37 s; on-screen code and outputs checked in [source review](../../../lectures/BUCI063H7/functional-review/README.md). **Prepared, not taught.** Read [[46 Higher-order functions]] and [[47 Iterators]] first. No additional library or undocumented optional arguments are needed here.

## Part 1 — Map: apply an operation (00:00:01–00:03:27)

**Lecture method:** define a two-argument `plus` function, then pass it and two lists to `map`.

```python
def plus(x, y):
    return x + y

a, b = [1, 2, 3], [5, 6, 7]
it = map(plus, a, b)
result = list(it)
print(result)
```

```text
[6, 8, 10]
```

`plus` takes two inputs, so this call supplies two iterables. Each result uses values at the same position, not every possible pair:

| Position | From `a` | From `b` | Call | Result |
|---|---|---|---|---|
| 0 | 1 | 5 | `plus(1, 5)` | 6 |
| 1 | 2 | 6 | `plus(2, 6)` | 8 |
| 2 | 3 | 7 | `plus(3, 7)` | 10 |

`map` is higher-order because its first argument is a function. Pass `plus`, not a call to `plus` that has already produced a number.

## Part 2 — A map object is not a displayed result list (00:03:27–00:05:08)

**Lecture method:** inspect `type(it)`, print the object, then materialise it using `list(it)`.

Recreate the map so this example has a fresh iterator:

```python
it = map(plus, a, b)
print(type(it))
result = list(it)
print(result)
```

```text
<class 'map'>
[6, 8, 10]
```

The recording also prints `it` directly. Its representation is `<map object at 0x...>`; the address varies, so that is not a literal expected output to memorise. `list(it)` requests its values and builds a concrete list you can print.

```text
map(plus, a, b) → map iterator → list(...) → [6, 8, 10]
```

This is the materialisation idea from [[47 Iterators]], not an extra arithmetic operation.

## Part 3 — Filter: keep values that pass (00:05:08–00:07:20)

**Lecture method:** define `is_even`, then let `filter` use its Boolean result to decide inclusion.

```python
def is_even(x):
    return x % 2 == 0

a = [1, 2, 3, 4, 5]
it = filter(is_even, a)
result = list(it)
print(result)
```

```text
[2, 4]
```

| Input | `is_even` result | Result contains |
|---|---|---|
| 1 | False | Nothing for this input |
| 2 | True | 2 |
| 3 | False | Nothing for this input |
| 4 | True | 4 |
| 5 | False | Nothing for this input |

The result contains the original selected values, **not** `[False, True, False, True, False]`. Like `map`, this is higher-order because it takes a function parameter, and the result is materialised here with `list`.

## Part 4 — Enumerate: attach positions (00:07:20–00:08:39)

**Lecture method:** pass the letter list to `enumerate`, then convert the result to a list.

```python
x = ['a', 'b', 'c']
it = enumerate(x)
result = list(it)
print(result)
```

```text
[(0, 'a'), (1, 'b'), (2, 'c')]
```

Each output element is a tuple: integer position first, original value second. The displayed example begins numbering at zero. It does not change `x` into a list of numbers.

The lecturer mentions an optional starting value but does not work through it. This lesson stays with his demonstrated default; no additional option is required.

## Part 5 — Zip: values at matching positions (00:08:39–00:10:51)

**Lecture method:** combine two collections into tuples, then extend the example to three collections.

```python
x, y = ['a', 'b', 'c'], [0, 1, 2]
result = list(zip(x, y))
print(result)
```

```text
[('a', 0), ('b', 1), ('c', 2)]
```

With the third collection added on screen:

```python
z = [5, 6, 7]
result = list(zip(x, y, z))
print(result)
```

```text
[('a', 0, 5), ('b', 1, 6), ('c', 2, 7)]
```

```text
position     x      y      z       tuple
    0       'a'     0      5   →  ('a', 0, 5)
    1       'b'     1      6   →  ('b', 1, 6)
    2       'c'     2      7   →  ('c', 2, 7)
```

Unlike two `for` clauses in a comprehension, `zip` combines only corresponding positions.

## Part 6 — Unequal zip lengths: follow the demonstrated output (00:10:51–00:11:26)

**Lecture method:** shorten `y` to `[0, 1]` and run the same three-input zip.

```python
y = [0, 1]
result = list(zip(x, y, z))
print(result)
```

```text
[('a', 0, 5), ('b', 1, 6)]
```

Only two complete tuples can be formed. The remaining `'c'` and `7` have no third-position partner in `y`.

> [!warning] Spoken slip — use the on-screen result
> The lecturer says zip “will only zip together collection data types that have the same length” (00:11:12–00:11:26). The screen at 00:11:08 shows unequal inputs still producing **two** tuples. The demonstrated rule is: zip stops when the shortest input is exhausted. It does not reject the entire shorter list or discard that argument. This is verified against the recording's own example, not a new zip mode.

## Part 7 — Sorted versus list.sort (00:11:26–00:13:37)

**Lecture method:** call `sorted(x)`, inspect the result type, then compare `x` before and after `x.sort()`.

```python
x = [5, 7, 3, 8, 1]
result = sorted(x)
print(type(result))
print(result)
print(x)
x.sort()
print(x)
```

```text
<class 'list'>
[1, 3, 5, 7, 8]
[5, 7, 3, 8, 1]
[1, 3, 5, 7, 8]
```

| Operation | Lecture's result | Original `x` |
|---|---|---|
| `result = sorted(x)` | A new, sorted list | Unchanged |
| `x.sort()` | Sorts the existing list in place | Mutated |

Unlike the earlier iterator-producing functions, `sorted` has already produced a concrete list. The recording says it is “not returning an iterable” (00:12:04–00:12:20); read the intended distinction as **not returning an iterator**. A list is iterable too, as the earlier lectures establish.

| Function | Job | Result in these examples | Function argument? |
|---|---|---|---|
| `map` | Transform corresponding inputs | Iterator, materialised with `list` | Yes |
| `filter` | Keep inputs passing the condition | Iterator, materialised with `list` | Yes |
| `enumerate` | Attach integer positions | Iterator of tuples | No |
| `zip` | Combine corresponding inputs | Iterator of tuples | No |
| `sorted` | Sort into a new list | List | No in the demonstrated call |

The title does not mean **every** function shown is higher-order in these examples. The lecturer explicitly identifies `map` and `filter` as higher-order (00:00:18–00:00:25).

> [!warning] Common slips
> - Supplying one collection for `plus(x, y)` instead of two.
> - Printing a map object and expecting its values to appear as a list.
> - Expecting `filter` to replace values with Boolean results.
> - Confusing `enumerate`'s `(position, value)` with a list of values alone.
> - Reading zip as all combinations rather than corresponding positions.
> - Assuming `sorted(x)` changed `x`; it returns a separate list.

## Practice

Tutor-written variations; all computed results checked in `functional-review/verify.py`. Use only the functions demonstrated in the recording.

1. Why is `map` higher-order in the `plus` example?
   > [!success]- Answer
   > It accepts the function `plus` as an argument and calls it on input values.

2. Predict `list(map(plus, [2, 4], [10, 20]))`.
   > [!success]- Answer
   > `[12, 24]`; add corresponding values, not all combinations.

3. What is wrong with `map(plus(), a, b)`?
   > [!success]- Answer
   > It attempts to call `plus` immediately without its two required arguments. Pass the function name `plus` instead.

4. Predict `list(filter(is_even, [1, 3, 5]))`.
   > [!success]- Answer
   > `[]`; none of the values passes the evenness condition.

5. Predict `list(enumerate(['x', 'y']))`.
   > [!success]- Answer
   > `[(0, 'x'), (1, 'y')]`; each tuple has the default position followed by the value.

6. Predict `list(zip(['a', 'b'], [7]))`.
   > [!success]- Answer
   > `[('a', 7)]`; the shortest input has only one value.

7. For `x = [3, 1, 2]; result = sorted(x)`, give both lists.
   > [!success]- Answer
   > `result` is `[1, 2, 3]`; `x` is still `[3, 1, 2]`. `sorted` returns a new list.

8. Which call deliberately mutates the original list: `sorted(x)` or `x.sort()`?
   > [!success]- Answer
   > `x.sort()`; this is the contrast demonstrated at the end of the recording.

9. Write `even_values(values)` using the lecture's `filter` method and the given `is_even`.
   > [!success]- Answer
   > ```python
   > def even_values(values):
   >     return list(filter(is_even, values))
   > ```
   > For `[1, 2, 3, 4, 5, 6]`, the returned list is `[2, 4, 6]`.

10. Which operation gives `[1, 4, 9]` from `[1, 2, 3]` using the earlier `square`: map or filter? Write the call.
    > [!success]- Answer
    > `list(map(square, [1, 2, 3]))`; map transforms every input. `filter(is_even, ...)` would only select 2.

## Next

Try [[Worksheet 48 built-in functions]]. The full lesson sequence is [[49 Functional programming teaching prep]]. This finishes the four newly prepared recordings; it does not mark them as learned.
