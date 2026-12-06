---
topic: "Practice: higher-order functions"
lecture: "Higher order functions_default.mp4"
---
# Worksheet 46 — higher-order functions

> [!question] Pinned problem
> Distinguish the caller, the function being passed, the calls made inside the loop, and the final returned value. Predict first; leave unknowns as `?`. Prepared, not taught.

**Source method:** function parameter and accumulated sum, 00:07:49–00:12:22. Code and revision: [[46 Higher-order functions]].

```python
def double(x):
    return 2 * x

def square(x):
    return x * x

def sum_function_vector(f, vector):
    sum = 0
    for x in vector:
        sum += f(x)
    return sum

vector_x = [1, 2, 3, 4]
sum1 = sum_function_vector(double, vector_x)
sum2 = sum_function_vector(square, vector_x)
```

## Name the roles first

| Expression | Function or data value? | Does this call a function now? |
|---|---|---|
| double | ? | ? |
| double(3) | ? | ? |
| vector_x | ? | ? |
| sum_function_vector(double, vector_x) | ? | ? |

## Trace the two calls separately

**Source method:** visualiser trace, 00:12:22–00:18:03.

| x | First call: f references | f(x) | Running sum | Second call: f references | f(x) | Running sum |
|---|---|---|---|---|---|---|
| 1 | ? | ? | ? | ? | ? | ? |
| 2 | ? | ? | ? | ? | ? | ? |
| 3 | ? | ? | ? | ? | ? | ? |
| 4 | ? | ? | ? | ? | ? | ? |

**sum1:** ?

**sum2:** ?

**Was vector_x changed? Explain from the code:** ?

## A function returned before a list is returned

**Source method:** `vectorize`, 00:22:18–00:27:21. Use the complete factory in the revision note; do not replace it with a different factory method.

```python
vec_double = vectorize(double)
vec_square = vectorize(square)
newvector1 = vec_double([1, 2, 3])
newvector2 = vec_square([1, 2, 3])
```

| After this line | What was returned? | Name now refers to |
|---|---|---|
| vec_double = vectorize(double) | ? | ? |
| vec_square = vectorize(square) | ? | ? |
| newvector1 = vec_double([1, 2, 3]) | ? | ? |
| newvector2 = vec_square([1, 2, 3]) | ? | ? |

Why does creating `vec_square` not make `vec_double` start squaring?

**Your answer:** ?

**Source method:** `Callable` hint, 00:27:21–00:28:42. Explain the two parts of `Callable[[int], int]`.

**Your answer:** ?

## Check after trying

Use the revision note's reveal answers after attempting. Do not equate tracing this one example with independent understanding of passing and returning functions; a fresh input needs an unprompted explanation too.
