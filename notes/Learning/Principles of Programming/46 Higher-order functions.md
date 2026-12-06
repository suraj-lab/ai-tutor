---
topic: "Principles of Programming: Higher-order functions"
lecture: "Higher order functions_default.mp4"
source: "lectures/BUCI063H7/Higher order functions_default.txt; selected video frames"
---
# Higher-order functions

**The question:** Can we reuse the same loop while changing the operation it performs?
**The answer:** Pass a function as a parameter. A function can also build and return another function.

> [!tip] The one idea
> `double` is the function; `double(3)` calls that function and gives a value. Pass `double` when the receiving function must decide when to call it.

**Source:** [timestamped transcript](../../../lectures/BUCI063H7/Higher%20order%20functions_default.txt), 28 min 59 s; code and memory diagrams checked against [video evidence](../../../lectures/BUCI063H7/functional-review/README.md). **Prepared, not taught.** Read [[45 Functional programming and comprehensions]] first; the memory discussion revisits [[24 Data types and memory]] and [[26 Functions and memory]].

## Part 1 — A function can be an input (00:00:01–00:03:57)

**Lecture method:** view a comprehension conceptually as a function taking a collection, a transformation function and a condition function.

```text
collection ──→ condition function ──→ transformation function ──→ result list
                 keep or reject          result value
```

This is a way of understanding the comprehension, not a new Python function declaration. The conditional function supplies a Boolean; the transformation can supply the desired result type (00:02:06–00:02:25).

> “A function where one or more of the parameters is a function itself is known as a higher order function.” (00:02:25–00:02:37)

Functions are *first-class citizens*: we can treat them as values, including passing them as parameters (00:03:25–00:03:44).

**Worked reading:** in the lecture's later `sum_function_vector(double, vector_x)`, the first argument is the function `double`, not the result of doubling a number. The second argument is ordinary data, a list. A higher-order function can take both kinds of input.

## Part 2 — The duplicated-loop problem (00:03:57–00:07:49)

**Lecture method:** write separate doubling and squaring totals, then identify the repeated loop.

Here a *vector* is represented by a one-dimensional list. The code at 00:05:00 is:

```python
def double(x):
    return 2 * x

def sum_double_vector(vector):
    sum = 0
    for x in vector:
        sum += double(x)
    return sum

vector_x = [1, 2, 3, 4]
result = sum_double_vector(vector_x)
print(result)
```

```text
20
```

The contribution of each element is `2 + 4 + 6 + 8 = 20`. The captions say “one plus four plus six plus eight”; the displayed code doubles **every** element, so the first contribution is 2.

```python
def square(x):
    return x * x

def sum_square_vector(vector):
    sum = 0
    for x in vector:
        sum += square(x)
    return sum

result2 = sum_square_vector(vector_x)
print(result2)
```

```text
30
```

Now the contributions are `1 + 4 + 9 + 16`. Nearly the whole summing function was copied just to change `double(x)` to `square(x)`.

> “Whenever you see duplication of code, you should always consider, is there a better way of doing this?” (00:07:15–00:07:22)

## Part 3 — One loop, a function parameter (00:07:49–00:12:22)

**Lecture method:** replace the fixed call `double(x)` with `f(x)` and pass the desired operation as `f`.

Keep `double`, `square` and `vector_x` from Part 2:

```python
import math

def sum_function_vector(f, vector):
    sum = 0
    for x in vector:
        sum += f(x)
    return sum

sum1 = sum_function_vector(double, vector_x)
sum2 = sum_function_vector(square, vector_x)
sum3 = sum_function_vector(math.sqrt, vector_x)
print(sum1)
print(sum2)
print(sum3)
```

```text
20
30
6.146264369941973
```

The lecturer's parameter order is **function first, vector second**. His accumulator is named `sum`; it is a local number, not a call to the built-in function of that name.

| Line | What happens |
|---|---|
| `sum_function_vector(double, vector_x)` | Pass the function object and the list |
| `sum = 0` | Begin a new total for this call |
| `for x in vector` | Supply one list value at a time |
| `f(x)` | Call whichever function was passed in |
| `sum += f(x)` | Add its result |
| `return sum` | Return the final number |

For `double`, the running totals are `2 → 6 → 12 → 20`. For `square`, they are `1 → 5 → 14 → 30`. The loop is unchanged.

## Part 4 — What f points to (00:12:22–00:18:03)

**Lecture method:** step through the function calls in the visualiser, using frames and references to function objects.

Defining `double` creates a function object; it does not yet execute its body. In the first call:

```text
Global names                         Function objects
  double ───────────────────────────→ double(x)
                                           ↑
Call: sum_function_vector             f ────┘
  vector ───────────────────────────→ [1, 2, 3, 4]
  x = 1
  sum = 0

f(1) calls double(1)
  double's call has its own x = 1
  return 2
back in the summing call: sum = 2
```

The next `sum_function_vector(square, vector_x)` gives its `f` a reference to **square** instead. It does not redefine or rewrite the summing function.

| Stop in the first call | `x` | Called function | Returned value | New total |
|---|---|---|---|---|
| First iteration | 1 | `double(1)` | 2 | 2 |
| Second iteration | 2 | `double(2)` | 4 | 6 |
| Third iteration | 3 | `double(3)` | 6 | 12 |
| Fourth iteration | 4 | `double(4)` | 8 | 20 |

This follows the recording's memory diagram, rather than adding a different explanation of Python's implementation.

## Part 5 — Return a function: vectorize (00:18:03–00:24:34)

**Lecture method:** first transform a vector with a fixed operation; then define a nested function and return it.

The definition of higher-order function now expands: a function that **returns a function** also qualifies (00:18:14–00:18:29).

First, the fixed version at 00:20:50:

```python
def vec_double(vector):
    result = []
    for x in vector:
        result.append(double(x))
    return result

print(vec_double(vector_x))
```

```text
[2, 4, 6, 8]
```

This returns a **new list**, not a sum and not a mutation of the input. The lecturer explicitly avoids mutating the input in the functional style (00:19:39–00:19:59). Duplicating this whole function for square would repeat the same problem.

The on-screen spelling is `vectorize` (the captions render it several ways):

```python
def vectorize(f):
    def new_func(vector):
        result = []
        for x in vector:
            result.append(f(x))
        return result
    return new_func

vec_double = vectorize(double)
vec_square = vectorize(square)
newvector1 = vec_double([1, 2, 3])
newvector2 = vec_square([1, 2, 3])
print(newvector1)
print(newvector2)
```

```text
[2, 4, 6]
[1, 4, 9]
```

The recording's factory test uses `[1, 2, 3]`, whereas the earlier fixed-vector example uses `[1, 2, 3, 4]`. Do not accidentally carry the earlier fourth element into these outputs.

| Stage | Value returned |
|---|---|
| `vectorize(double)` | A new function, assigned to `vec_double` |
| `vec_double([1, 2, 3])` | A new list `[2, 4, 6]` |
| `vectorize(square)` | Another new function, assigned to `vec_square` |
| `vec_square([1, 2, 3])` | A new list `[1, 4, 9]` |

Indentation matters. `return result` belongs inside `new_func`; `return new_func` belongs to `vectorize`. The recording returns the **function name**, not `new_func()`.

## Part 6 — Two returned functions, two parent calls (00:24:34–00:27:21)

**Lecture method:** inspect the visualiser's two `new_func` objects and their different parent labels.

```text
vectorize(double) → new_func [parent f1: f → double] → vec_double
vectorize(square) → new_func [parent f2: f → square] → vec_square
```

These are two created functions, not one function whose operation was overwritten. Calling `vec_double([1, 2, 3])` still doubles after `vec_square` has been made. The worked outputs in Part 5 demonstrate this. The nested name `new_func` is scoped inside `vectorize`; outside, the returned functions are reached through `vec_double` and `vec_square`.

The lecturer shows the parent references; he does not develop additional closure machinery or decorators here. Those are not added to this lesson.

## Part 7 — Callable type hints (00:27:21–00:28:59)

**Lecture method:** import `Callable` and specify the parameter and return types of the passed function.

```python
from typing import Callable

def sum_function_vector(f: Callable[[int], int], vector: list[int]) -> int:
    sum = 0
    for x in vector:
        sum += f(x)
    return sum

print(sum_function_vector(double, [1, 2, 3, 4]))
```

```text
20
```

| Hint piece | Meaning |
|---|---|
| `Callable` | A callable function value |
| Inner `[int]` | One integer argument to that function |
| Second `int` | Its integer return value |
| `vector: list[int]` | The vector contains integers |
| `-> int` | The summing function returns an integer |

Hints help static checks; they do not change how Python executes the code (00:27:42–00:27:54).

> [!note] Not from the lecture — checked source limitation
> The final screen retains the earlier `math.sqrt` call alongside the narrower `Callable[[int], int]` annotation. Its actual output is a float, as the earlier demonstration shows. The annotated example above uses only `double`, which fits that hint. We have not invented a replacement type-hint method for the mixed case.

> [!warning] Common slips
> - Passing `double(x)` instead of `double`: that passes a result rather than the operation.
> - Reading `f(x)` as the literal function name `f` instead of the function referenced by the parameter.
> - Confusing `return new_func` (a function) with `return result` (a list).
> - Putting the factory's `return new_func` inside the nested function.
> - Assuming the original vector was mutated: the lecture builds a new result list.

## Practice

Tutor-written variations; use the definitions above. Numerical and list answers checked in `functional-review/verify.py`.

1. What makes `sum_function_vector` higher-order?
   > [!success]- Answer
   > It accepts a function as a parameter; the vector is a separate data parameter.

2. Choose the argument for the operation: `double` or `double(2)`?
   > [!success]- Answer
   > `double`; `double(2)` is the number 4, not the function to call later.

3. Predict `sum_function_vector(double, [2, 5])`.
   > [!success]- Answer
   > `14`; the contributions are 4 and 10.

4. Predict `sum_function_vector(square, [2, 5])`.
   > [!success]- Answer
   > `29`; the contributions are 4 and 25.

5. In `sum_function_vector(square, [2, 5])`, what does `f` reference?
   > [!success]- Answer
   > The function object named `square`; the same loop now calls that operation.

6. Does `vectorize(double)` return a number, a list, or a function?
   > [!success]- Answer
   > A function; the list is produced only when the returned function is called with a vector.

7. Fill the factory's last line: `return ___`.
   > [!success]- Answer
   > `new_func`, with no parentheses; we are returning the function itself.

8. After both factory calls, predict `vec_double([2, 5])` and `vec_square([2, 5])`.
   > [!success]- Answer
   > `[4, 10]` and `[4, 25]`; the two returned functions retain different parent references.

9. What does `Callable[[int], int]` describe? Does it force runtime conversion?
   > [!success]- Answer
   > A callable taking an integer and returning an integer. It is a hint, not runtime conversion.

10. Using only `vectorize` and `square`, create `square_values` and apply it to `[2, 5]`.
    > [!success]- Answer
    > ```python
    > square_values = vectorize(square)
    > result = square_values([2, 5])
    > ```
    > `result` is `[4, 25]`; factory call first, returned-function call second.

## Next

[[Worksheet 46 higher-order functions]] separates the caller, passed function and returned value. Then [[47 Iterators]]. Route: [[49 Functional programming teaching prep]].
