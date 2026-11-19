---
topic: "Pytest and TDD demo: lesson worksheet"
lecture: "Pytest and TDD hands on demo_default.mp4"
---
# Worksheet 32: pytest and TDD demo

> [!question] The problem
> Follow a value through `is_even`, into `mod_2`, and back to the test. Then find an input that would catch a function that always returns `True`.

Revision: [[32 Pytest and TDD demo]]. The lecturer's demo uses `mod_2`, `is_even` and pytest; the parameter name here is simplified.

```python
def mod_2(n):
    return n % 2

def is_even(n):
    return mod_2(n) == 0

def test_is_even():
    assert is_even(2) == True
```

## Part 1 — One call (00:05:30–00:07:00)

| Moment | Value |
|---|---|
| Input entering `is_even` | ? |
| Input entering `mod_2` | ? |
| Value returned by `mod_2` | ? |
| Result of comparing that value with `0` | ? |
| Value returned by `is_even` | ? |
| Does the test pass? | ? |

## Part 2 — An odd input

Repeat for `is_even(3)`: remainder `?`; comparison `?`; returned value `?`.

Write a test assertion for that input: ?

Why would your new test catch `is_even` if its whole body were `return True`? ?

## Part 3 — Read a failure (00:03:30–00:05:30)

A failure says `assert 0 == 1` for `assert mod_2(1) == 1`. Which is the actual value, and which is expected? ?

What is different about an import error that prevents pytest from collecting the test? ?

## Next

Learn the local/remote distinction in [[Worksheet 33 Git and GitHub]].
