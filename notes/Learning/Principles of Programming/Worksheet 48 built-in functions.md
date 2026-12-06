---
topic: "Practice: map, filter and built-in functions"
lecture: "Map_ filter and other built-in higher-order functions_default_12c28a3a.mp4"
---
# Worksheet 48 — built-in functions

> [!question] Pinned problem
> Identify the job each function does, then predict the exact values. Do not run first. Unknown cells stay `?`; prepared, not taught.

Revision: [[48 Map filter and built-in functions]].

## Transform versus select

**Source methods:** map, 00:01:17–00:05:08; filter, 00:05:08–00:07:20.

```python
def plus(x, y):
    return x + y

def is_even(x):
    return x % 2 == 0

a, b = [1, 2, 3], [5, 6, 7]
result1 = list(map(plus, a, b))
result2 = list(filter(is_even, a))
```

| Position | a value | b value | plus result | is_even(a value) | Value kept by filter? |
|---|---|---|---|---|---|
| 0 | 1 | 5 | ? | ? | ? |
| 1 | 2 | 6 | ? | ? | ? |
| 2 | 3 | 7 | ? | ? | ? |

**result1:** ?

**result2:** ?

**Why pass plus instead of plus()?** ?

## Number versus pair

**Source methods:** enumerate, 00:07:20–00:08:39; zip, 00:08:39–00:11:26.

```python
x = ['a', 'b', 'c']
y = [0, 1]
z = [5, 6, 7]
numbered = list(enumerate(x))
paired = list(zip(x, y, z))
```

| Name | Predicted list | Meaning of each tuple |
|---|---|---|
| numbered | ? | ? |
| paired | ? | ? |

Why is there no tuple containing `'c'` in `paired`? Use the actual demonstrated output, not the recording's spoken equal-length slip.

**Your answer:** ?

## New sorted list versus changing the existing list

**Source method:** sorted/sort comparison, 00:11:26–00:13:27.

```python
x = [5, 7, 3, 8, 1]
result = sorted(x)
x.sort()
```

| Stop | x | result |
|---|---|---|
| After result = sorted(x) | ? | ? |
| After x.sort() | ? | ? |

Which operation mutates the original object, and which creates a new list?

**Your answer:** ?

## Check after trying

Use reveal answers in the revision note after attempting. The tutor should take one function and one prediction at a time, keeping the current input and expression in chat. No optional parameters or additional built-ins are needed.
