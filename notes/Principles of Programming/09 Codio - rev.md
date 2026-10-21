---
topic: Principles of Programming (BUCI063H7), Topic 3 Codio problem, reverse a list
lecture: "Lists and sets (07), Loops (04), Objects and mutation (06)"
---
# Codio: `rev(lst)`, reverse a list

**The problem:** write `rev(lst)` that returns a new list in reverse order. `rev([2, 1, 7])` gives `[7, 1, 2]`.
**The three implementations:** build the result by (1) joining with `+`, (2) `insert` at the front, (3) counting indexes downwards and `append`.

> [!tip] The one idea
> Every version has the same four-line shape:
> 1. `lst1 = []`: create the result **once, before the loop**.
> 2. Loop over the input.
> 3. Put each item in the right place in `lst1`.
> 4. `return lst1`: **after** the loop, at the same depth as the `for`.

*Built from [[06 Objects, methods and mutation]], [[07 Lists and sets]] and [[04 Loops]].*

---

## Part 1 — Implementation 1: prepend with `+`

```python
def rev(lst):
    lst1 = []                  # empty result list, created once before the loop
    for el in lst:             # visit elements front to back: 2, 1, 7
        lst1 = [el] + lst1     # new list: el first, then the old result
    return lst1                # after the loop, so it returns the full result
```

| `el` | `[el] + lst1` | `lst1` after |
|---|---|---|
| 2 | `[2] + []` | `[2]` |
| 1 | `[1] + [2]` | `[1, 2]` |
| 7 | `[7] + [1, 2]` | `[7, 1, 2]` |

- `+` **builds a new list** each pass and you assign it back with `lst1 = ...`.
- The first Codio attempt failed on indentation: `for` was indented under `lst1 = []`. It must line up with it.

## Part 2 — Implementation 2: `insert` at the front

```python
def rev(lst):
    lst1 = []                  # must exist before the loop
    for el in lst:
        lst1.insert(0, el)     # change lst1 in place: put el at index 0
    return lst1
```

- `insert(index, value)` is a **mutating** method that returns `None` ([[06 Objects, methods and mutation]]). Don't assign it.
- Creating `lst1` inside the loop would reset it every pass.
- The stray `lst1 = ??` line from the first attempt was the wrong block.

## Part 3 — Implementation 3: count down and `append`

```python
def rev(lst):
    lst1 = []
    for i in range(len(lst)-1, -1, -1):   # i: last index down to 0
        lst1.append(lst[i])               # change lst1 in place: add lst[i] to the end
    return lst1
```

### Breaking `range(len(lst)-1, -1, -1)` into pieces (`lst = [2, 1, 7]`)
1. **`len(lst)`** is the number of elements: `3` ([[06 Objects, methods and mutation]]).
2. **`len(lst)-1`** is the last index: `3 - 1 = 2`. Indexes start at 0 ([[07 Lists and sets]], 00:04:03–00:04:29).
3. **`range(start, stop, step)`** returns integers. `stop` is never included, and a negative step counts backwards ([[04 Loops]], 00:17:35–00:18:12).
   - `start = 2`, `stop = -1`, `step = -1`
   - Values: `2, 1, 0`. The next, `-1`, is the stop, so it's excluded.
   - The lecture's example: `range(5, 0, -1)` gives `5, 4, 3, 2, 1` (00:22:13–00:22:41).
4. **`for i in ...`** runs the body once per value, setting `i` each time:
   - `i = 2`: append `lst[2]` (7)
   - `i = 1`: append `lst[1]` (1)
   - `i = 0`: append `lst[0]` (2)
   - Result: `[7, 1, 2]`

| List | `len(lst)-1` | Values of `i` |
|---|---|---|
| `[1, 2, 3, 4]` | 3 | 3, 2, 1, 0 |
| `[9]` | 0 | 0 |
| `[]` | -1 | (none) |

> [!warning] The stop must be `-1`, not `0`
> With `range(len(lst)-1, 0, -1)` index 0 is skipped, and the first element is missing from the result.

## Part 4 — Edge cases (checked in Python)

| Input | Result of all three |
|---|---|
| `[]` | `[]` (the loop never runs) |
| `[9]` | `[9]` |
| `[2, 1, 7]` | `[7, 1, 2]` |

All three give the same answer as `lst[::-1]`, and none changes the input list.

---

> [!warning] Common slips
> - `for` indented under `lst1 = []`: syntax error.
> - `lst1 = []` inside the loop: only the last element survives, and an empty input crashes (`UnboundLocalError`).
> - `lst1 = lst1.append(el)`: the first pass sets `lst1` to `None`, and the second crashes (`AttributeError`).
> - A Codio block with `??` still in it is rejected.

---

## Practice

**1.** Trace Implementation 1 for `[4, 5, 6]`: what is `lst1` after each pass?
> [!success]- Answer
> `[4]`, then `[5, 4]`, then `[6, 5, 4]`.

**2.** What does `range(len(lst)-1, -1, -1)` give for `lst = [7, 8, 9, 10, 11]`? What would `range(len(lst)-1, 0, -1)` miss?
> [!success]- Answer
> `4, 3, 2, 1, 0`. With stop `0` you'd get `4, 3, 2, 1`: index 0 (the value 7) is skipped.

**3.** What's wrong here?
```python
def rev(lst):
    for el in lst:
        lst1 = []
        lst1.insert(0, el)
    return lst1
```
> [!success]- Answer
> `lst1 = []` is inside the loop, so it's reset each pass. `rev([1, 2, 3])` returns `[3]`, and `rev([])` crashes with `UnboundLocalError` because `lst1` never exists. Move `lst1 = []` above the `for`.

**4.** What goes wrong with this?
```python
lst1 = []
for el in lst:
    lst1 = lst1.append(el)
```
> [!success]- Answer
> `append` returns `None`, so `lst1` becomes `None` after the first pass. On the second pass, `None.append(...)` raises `AttributeError`. Write `lst1.append(el)` without assigning.

**5.** What do all three implementations return for `[]` and for `[9]`?
> [!success]- Answer
> `[]` and `[9]`. For `[]` the loop body never runs. For `[9]` there is one element to place.

**6.** Write `rev` a fourth way, using slicing from [[07 Lists and sets]]. (Not from the lecture: negative step.)
> [!success]- Answer
> ```python
> def rev(lst):
>     return lst[::-1]
> ```
> A slice with step `-1` goes from the end to the start. It returns a new list and leaves `lst` alone. For the Codio problem, stick to the three loop versions.

---

## Next
- [[10 Codio - cross_check]]
