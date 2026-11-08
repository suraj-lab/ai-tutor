---
topic: Principles of Programming (BUCI063H7), Topic 3 Codio problem, cross_check on dictionaries
lecture: "Dictionaries (08), Conditions (03), Simple data types (01)"
---
# Codio: `cross_check(b1, b2)`

**The problem:** `b1` and `b2` are phone books (dictionaries of name → number). Return `False` if any name in **both** books has different numbers. Otherwise return `True`.
- `cross_check({"jim": 54321, "john": 12345}, {"john": 12345, "mary": 56789})` → `True`
- `cross_check({"jim": 54321, "john": 12345}, {"john": 45123, "mary": 56789})` → `False`

> [!tip] The one idea
> Only compare a name that is in **both** books. Return `False` the moment you find a mismatch, and `True` only **after the loop**, once nothing mismatched.

*Built from [[08 Dictionaries, tuples and strings]], [[03 Conditions]] and [[01 Simple data types]].*

---

## Part 1 — First implementation: use `in`

```python
def cross_check(b1, b2):
    for name1 in b1:
        if name1 in b2:
            if b1[name1] != b2[name1]:
                return False
    return True
```

| Line | Indent level | Why |
|---|---|---|
| `for name1 in b1:` | 1 | each name in `b1` |
| `if name1 in b2:` | 2 | only names in both |
| `if b1[name1] != b2[name1]:` | 3 | inside the `in` check, so the lookup is safe |
| `return False` | 4 | a mismatch: answer found |
| `return True` | 1 | after the loop: no mismatch found |

### The mistakes on the way
**1. `KeyError: jim`.** The comparison line was at the **same depth** as `if name1 in b2:`, so it ran for every name. `b2["jim"]` crashes when `"jim"` isn't in `b2` ([[08 Dictionaries, tuples and strings]], 00:06:06–00:06:44).

**2. Swapping the `return` lines doesn't work.** Test `cross_check({"john": 12345}, {"john": 12345})`: the numbers match, so the answer must be `True`. A swapped version that returns `False` for any shared name gives `False`.

**3. `return True` can't go inside the loop.** Take `{"john": 12345, "jim": 1}` and `{"john": 12345, "jim": 2}` (answer `False`). With `return True` in the loop, the first pass sees `john` match and returns `True` before checking `jim`. After the loop, it reaches `jim` and returns `False`.

**4. No shared names means `True`.** For `{"jim": 54321}` and `{"mary": 56789}` nothing mismatches, so the function reaches `return True`.

---

## Part 2 — Second implementation (toggles): nested loops

```python
def cross_check(b1, b2):
    for name1, number1 in b1.items():
        for name2, number2 in b2.items():
            if name1 == name2 and number1 != number2:
                return False
    return True
```

| Line | Indent level | Why |
|---|---|---|
| `def cross_check(b1, b2):` | 0 | function header |
| `for name1, number1 in b1.items():` | 1 | each pair in `b1` |
| `for name2, number2 in b2.items():` | 2 | each pair in `b2`, for every pair in `b1` |
| `if name1 == name2 and number1 != number2:` | 3 | a shared name with different numbers |
| `return False` | 4 | mismatch found |
| `return True` | 1 | after both loops |

### The blank: `and`, not `or`
The toggle is `if name1 == name2 ?? number1 != number2:`. Fill it with **`and`**: `False` only when the names match **and** the numbers differ ([[01 Simple data types]], 00:20:06–00:21:27: `and` needs **both** true, `or` needs **either**).

Why `or` is wrong. Take `{"jim": 1}` and `{"john": 2}` (answer `True`: nothing to compare):
- with `and`: `False and True` → `False`, so no return. The function gives `True`. ✔
- with `or`: `False or True` → `True`, so `return False` runs. The function gives `False`. ✘

### `items()` (00:11:04–00:12:02)
`b1.items()` gives each key and value together, and `for name1, number1 in ...` unpacks them into two variables.

### Why no `in` check here
Both loops compare every name in `b1` with every name in `b2`, and `name1 == name2` does the matching. No lookup by key happens, so no `KeyError` is possible.

## Part 3 — Checked in Python

| `b1` | `b2` | Result |
|---|---|---|
| `{"jim": 54321, "john": 12345}` | `{"john": 12345, "mary": 56789}` | `True` |
| `{"jim": 54321, "john": 12345}` | `{"john": 45123, "mary": 56789}` | `False` |
| `{"jim": 54321}` | `{"mary": 56789}` | `True` |
| `{}` | `{"a": 1}` | `True` |

---

> [!warning] Common slips
> - Comparison at the wrong indent level → `KeyError`.
> - `return True` inside the loop → stops after the first shared name.
> - `or` instead of `and` in the toggle.
> - Returning `False` when there are no shared names. The answer is `True`.

---

## Practice

**1.** What does `cross_check({}, {"a": 1})` return, and why?
> [!success]- Answer
> `True`. The loop over `b1` never runs, so no mismatch is found and the function reaches `return True`.

**2.** Which pair triggers `return False` in `cross_check({"a": 1, "b": 2}, {"b": 2, "a": 3})`?
> [!success]- Answer
> `name1 = "a"` with `name2 = "a"`: the names are equal and `1 != 3`. (Version 2.) The pair `b`/`b` matches, so it's never a problem.

**3.** In Version 1, what error do you get for `cross_check({"jim": 1}, {"mary": 2})` if `if b1[name1] != b2[name1]:` is indented at the same level as `if name1 in b2:`?
> [!success]- Answer
> `KeyError: 'jim'`. `"jim"` isn't in `b2`, and the comparison runs anyway.

**4.** Version 2 with `or`: what does `cross_check({"jim": 1}, {"john": 2})` return? What should it return?
> [!success]- Answer
> It returns `False` with `or`, but should return `True`. The names differ, but `number1 != number2` is `True`, and `False or True` is `True`.

**5.** Write `cross_check` so it returns `True` only if every name in `b1` is also in `b2` **with the same number**. (A stricter version.)
> [!success]- Answer
> ```python
> def strict(b1, b2):
>     for name1 in b1:
>         if name1 not in b2:
>             return False
>         if b1[name1] != b2[name1]:
>             return False
>     return True
> ```
> The `not in` check comes first, so the lookup `b2[name1]` is only reached for names that are present. (My own variant: not a Codio problem.)

---

## Next
- [[11 Codio - restricted_included]]
