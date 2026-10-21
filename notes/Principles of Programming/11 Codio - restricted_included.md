---
topic: Principles of Programming (BUCI063H7), Topic 3 Codio problem, restricted_included on sets
lecture: "Lists and sets (07), Simple data types (01)"
---
# Codio: `restricted_included(s1, s2)`

**The problem:** `s1` and `s2` are sets of integers. Return `True` if every **non-negative** number in `s1` is also in `s2`. Otherwise return `False`.
- `restricted_included({3, -2, 4}, {3, 4, 5})` → `True` (`-2` is ignored; `3` and `4` are in `s2`)
- `restricted_included({3, -2, 4, 6}, {3, 4, 5})` → `False` (`6` is not in `s2`)

> [!tip] The one idea
> Two ways to say the same thing:
> 1. **Collect** the non-negative numbers into a set, then ask "is it inside `s2`?" (`<=`).
> 2. **Check each** number, and return `False` the moment a non-negative one is missing from `s2`.

*Built from [[07 Lists and sets]] and [[01 Simple data types]].*

---

## Part 1 — First implementation (toggles): build a set, then compare

### The blank: `s = ??` is `set()`
An empty set must be made with `set()`, because `{}` makes a dictionary ([[07 Lists and sets]], 00:24:54–00:25:49).

### Where it goes: before the loop
Inside the loop, every pass would create a new empty set and only the last non-negative number would survive. It's the same mistake as creating `lst1` inside the loop in [[09 Codio - rev]].

```python
def restricted_included(s1, s2):
    s = set()                  # created once, before the loop
    for el in s1:
        if el >= 0:
            s.add(el)          # keep only non-negative numbers
    return s <= s2
```

| Line | Indent level | Why |
|---|---|---|
| `def restricted_included(s1, s2):` | 0 | function header |
| `s = set()` | 1 | empty result set, created once |
| `for el in s1:` | 1 | each number in `s1` |
| `if el >= 0:` | 2 | only non-negative numbers |
| `s.add(el)` | 3 | `add` changes `s` in place, so no assignment |
| `return s <= s2` | 1 | after the loop. `<=` means "is a subset of" |

Checked in Python: `[6, 3]` against `{3, 4}` gives `False`. The version with `s = set()` inside the loop gives `True`, which is wrong.

> [!note] Not from the lecture
> `s <= s2` is the subset operator. `{3, 4} <= {3, 4, 5}` is `True`, and `{3, 6} <= {3, 4, 5}` is `False`. The empty set is a subset of every set, so a `s1` with no non-negative numbers gives `True`.

---

## Part 2 — Second implementation (toggles): check each number

### The blank: `el not in`
The line reads `if el >= 0 and ?? s2:`. The blank makes it `el not in s2`, which is `True` when a non-negative number is missing from `s2`.

`in` is the membership operator ([[08 Dictionaries, tuples and strings]], 00:08:03–00:08:45), negated. The `and` is the logical operator from [[01 Simple data types]] (00:20:06–00:21:27): the number must be non-negative **and** missing.

```python
def restricted_included(s1, s2):
    for el in s1:
        if el >= 0 and el not in s2:
            return False
    return True
```

| Line | Indent level | Why |
|---|---|---|
| `def restricted_included(s1, s2):` | 0 | function header |
| `for el in s1:` | 1 | each number in `s1` |
| `if el >= 0 and el not in s2:` | 2 | non-negative and missing from `s2` |
| `return False` | 3 | one missing number is enough |
| `return True` | 1 | after the loop: nothing was missing |

Checked in Python:
- `{3, -2, 4}` vs `{3, 4, 5}` → `True`
- `{3, -2, 4, 6}` vs `{3, 4, 5}` → `False`
- `set()` vs `set()` → `True`
- `{-1, -5}` vs `set()` → `True` (no non-negative numbers)
- `{0, 7}` vs `{0}` → `False` (`7` is missing, and `0` counts as non-negative)

## Part 3 — Compared

| | First (build a set) | Second (check each number) |
|---|---|---|
| Idea | collect non-negative numbers, then compare with `<=` | return `False` on the first missing number |
| Key line | `s = set()` before the loop | `if el >= 0 and el not in s2:` |
| Concepts | `set()`, `add`, subset | `and`, `not in`, early `return` |

---

> [!warning] Common slips
> - `s = set()` inside the loop.
> - Writing `s = {}`: a dictionary, and `.add` fails on it.
> - Using `el > 0`: that drops `0`, but the problem says "greater or equal 0".
> - Assigning the result of `s.add(el)`: it returns `None`.
> - `return True` inside the loop.

---

## Practice

**1.** What does `restricted_included({-1, -2}, {5})` return, and why?
> [!success]- Answer
> `True`. There are no non-negative numbers in `s1`, so nothing can be missing. In version 1, `s` is empty, and an empty set is a subset of every set.

**2.** What does `restricted_included({0}, {1})` return?
> [!success]- Answer
> `False`. `0 >= 0` is `True`, so `0` counts, and `0` is not in `{1}`.

**3.** Why must `s = set()` be above the loop in version 1?
> [!success]- Answer
> Inside the loop it would be reset every pass, so only the **last** number visited stays in `s`. For `s1 = [6, 3]` (a list, so the order is fixed) against `{3, 4}` the answer should be `False`, but you'd get `True`: only `3` is left, and `{3} <= {3, 4}`. (A set has no fixed order, so which number is last isn't something to rely on.)

**4.** Why is `s = {}` wrong?
> [!success]- Answer
> `{}` is an empty **dictionary**, so `s.add(el)` fails. An empty set needs `set()`.

**5.** Version 2 returns `False` as soon as it finds a number. Why is `return True` outside the loop?
> [!success]- Answer
> `True` is only the right answer once **every** number has been checked. Inside the loop it would return after the first number.

**6.** Write the return line of version 1 using set difference (`-`) instead of `<=`. (Hint: when is `s - s2` empty?)
> [!success]- Answer
> ```python
> return s - s2 == set()
> ```
> `s - s2` is the elements in `s` that aren't in `s2` ([[07 Lists and sets]], 00:28:06–00:28:22). It's empty exactly when `s` is inside `s2`. Checked: `{3, -2, 4}` vs `{3, 4, 5}` → `True`, `{3, -2, 4, 6}` vs `{3, 4, 5}` → `False`, `set()` vs `set()` → `True`.

---

## Next
- Back to [[Principles of Programming/00 Progress]].
