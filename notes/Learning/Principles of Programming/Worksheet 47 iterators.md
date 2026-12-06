---
topic: "Practice: iterators"
lecture: "Iterators_default.mp4"
---
# Worksheet 47 — iterators

> [!question] Pinned problem
> Explain when the squares are calculated and how the search ends. Use the lecturer's iterator-and-for-loop method, not a shortcut. Predict before running; no answers are recorded yet.

Revision: [[47 Iterators]]. **Source method:** materialised list versus iterator, 00:00:36–00:06:55; for-loop rewrite, 00:08:16–00:09:49. The source below uses a smaller range to make the same method traceable by hand.

```python
def square(x):
    return x * x

list_x = range(0, 6, 2)
it_squares_x = (square(x) for x in list_x)
for y in it_squares_x:
    if y == 9:
        print(True)
        break
```

## Concept before trace

| Expression | Whole result collection now, or values requested later? |
|---|---|
| [square(x) for x in list_x] | ? |
| (square(x) for x in list_x) | ? |

## Current rows

| Source x | Supplied y = square(x) | y == 9? | Printed anything? |
|---|---|---|---|
| ? | ? | ? | ? |
| ? | ? | ? | ? |
| ? | ? | ? | ? |

**Final stdout:** ?

**Does this for loop raise an unhandled StopIteration? Why?** ?

## Change one thing

Change the range to `range(0, 6)` and recreate the iterator.

| Stop | Your prediction |
|---|---|
| Values supplied up to the match | ? |
| Input x at the match | ? |
| What is printed? | ? |
| Are squares for x = 4 and x = 5 requested? | ? |

## Explicit next, separately

**Source method:** explicit requests and exhaustion, 00:04:57–00:05:59 and 00:06:55–00:08:16. This is a separate fresh iterator, not the one already used above.

```python
it_squares_x = (square(x) for x in [1, 2])
```

| Call | Value or exception |
|---|---|
| First next(it_squares_x) | ? |
| Second next(it_squares_x) | ? |
| Third next(it_squares_x) | ? |

**Source method:** conversion, 00:10:57–00:12:59. How would you materialise a fresh iterator as a list, and why does doing so cost memory?

**Your answer:** ?

## Check after trying

Use [[47 Iterators]] only after prediction. Keep the recording's scope: no memory-exhaustion experiment, custom iterator class, `yield` implementation or alternative search shortcut is required.
