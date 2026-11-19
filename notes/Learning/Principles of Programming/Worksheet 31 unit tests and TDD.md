---
topic: "Unit tests and TDD: lesson worksheet"
lecture: "Unit tests and test driven development_default.mp4"
---
# Worksheet 31: unit tests and TDD

> [!question] The problem
> A function should return the remainder after division by 2. A first version always returns `1`. Decide what a single passing test tells us, then use another input to investigate it.

Revision: [[31 Unit tests and test driven development]]. Fill the `?` cells before opening the practice answers in the note.

## Part 1 — One check at a time (00:05:10–00:09:34)

```python
def mod_2(n):
    return 1

def test_mod_2():
    assert mod_2(1) == 1
```

| Question | Your answer |
|---|---|
| What input enters `mod_2`? | ? |
| What actual value comes back? | ? |
| What value does the test expect? | ? |
| Does this particular assertion pass? | ? |

## Part 2 — Another input (00:13:42–00:19:28)

| Input | Correct remainder | Actual result of this version | Pass or fail? |
|---|---|---|---|
| 1 | ? | ? | ? |
| 2 | ? | ? | ? |

Write an `assert` for the second row: ?

Explain why the first passing check cannot establish that every input works: ?

## Part 3 — Follow the cycle

A new check fails, then the implementation is changed and all current checks pass. What does **red** mean? What does **green** mean? What can we do during refactoring? ?

## Next

Trace a two-function example in [[Worksheet 32 pytest and TDD demo]].
