---
topic: "Principles of Programming: Modules and exceptions"
lecture: "Modules and exceptions_default.mp4, 00:00:00–00:20:29"
source: "lectures/BUCI063H7/Modules and exceptions_default.txt; import, handler and factorial code checked against video frames"
---
# Modules and exceptions

**The question:** how do we reuse functions from another file, and respond when an operation cannot produce its normal result?

**The answer:** import reusable code from a module. Use `try`/`except` to handle exceptions, and `raise` when a function needs to signal an error itself.

> [!tip] The one idea
> Follow the call: which function receives the data, what does it return on success, and what happens instead if it raises an exception?

Built from [[05 Functions]], [[25 Aliasing, copy and deep copy]] (which already uses a module), and [[26 Functions and memory]]. Lesson: [[Worksheet 29 modules and exceptions]]. Use the call model in any exercise where a caller supplies data to a function.

**Source:** [timestamped subtitles](../../../lectures/BUCI063H7/Modules%20and%20exceptions_default.txt). Recording: `/home/suraj/Downloads/Modules and exceptions_default.mp4`. Captions say “maths” and “tri/accept”; on-screen spellings are `math`, `try`, and `except`.

## Part 1 — A module is reusable Python code (00:00:08–00:01:35)

> “A file containing Python code” — 00:00:18.

A **module** gives other code access to functions and other definitions. You already met `copy`; here the lecturer uses `math`, which comes with Python. Reusing `sqrt` avoids implementing the square-root algorithm yourself.

```python
import math
n = float(input("Enter a number: "))
m = math.sqrt(n)
print("Square root of this number is", m)
```

With input `9`, output is `Square root of this number is 3.0` (apart from the input prompt). `input` returns text, `float` converts it, `math.sqrt` computes a value, and `print` displays it. None of these operations substitutes for the others.

## Part 2 — What the three import forms make available (00:03:53–00:05:37)

| Import | Call | Name you use in this file |
|---|---|---|
| `import math` | `math.sqrt(9)` | The module name, then its function. |
| `from math import sqrt` | `sqrt(9)` | The imported function name directly. |
| `from math import *` | `sqrt(9)` | Names made available by the wildcard import. |

```python
from math import sqrt
print(sqrt(9))
```

Output: `3.0`. The lecture demonstrates all three spellings; understand which name each provides before choosing one.

> [!note] Not from the lecture: import clarification
> A direct import is not a guarantee of faster program execution. Here the important difference is which names you use. An explicit function import also makes its source easier to see than a wildcard import.

## Part 3 — Your own module and the caller (00:05:37–00:07:20)

The lecturer puts this definition in `testmodule.py`:

```python
def my_add(a, b):
    return a + b
```

A different file imports and calls it:

```python
from testmodule import my_add
print(my_add(3, 4))
```

Output: `7`. The filename is `testmodule.py`; the import uses `testmodule`, without `.py`.

```text
caller file                         testmodule.py
my_add(3, 4) ──────────────────────► a = 3, b = 4
                                   compute a + b
print receives 7 ◄────────────────── return 7
```

| Step | What changes |
|---|---|
| Define the function | Give Python a body of code it can run later. |
| Import its name | Make the function available to the caller. |
| Call `my_add(3, 4)` | Supply two arguments; inside the function their names are `a` and `b`. |
| `return a + b` | Send the result back to the call. |
| `print(...)` | Display that returned result. |

This is the same distinction needed when a test calls your `ship_type`: the test supplies a tuple; your function receives it as `ship`. Merely defining a function does not run its body.

> [!note] Not from the lecture: project application
> Imports can execute top-level statements in the imported file. Keep your interactive game inside functions and retain the assignment's bottom-of-file main guard. That lets a normal test import functions without starting the game. The guide requires this structure; do not split the required functions into extra files just to practise modules.

## Part 4 — Standard-library examples (00:07:20–00:09:26)

The lecturer also uses `random`:

```python
import random
print(random.randint(1, 6))
```

Output is an integer from 1 through 6, **including both ends**. One run need not match the previous one. Test the allowed range rather than expecting a particular random result.

The lecture mentions other third-party libraries, but you do not need to install anything for these examples. Random placement or a computer opponent is not part of the Battleships requirements.

## Part 5 — An exception changes the flow (00:09:26–00:15:59)

An **exception** signals that an operation could not complete normally. The lecturer causes `ValueError` in two ways: converting letters with `float`, and passing a negative number to `math.sqrt`, which works with real square roots.

`try` marks the code to attempt. A matching `except` handles an exception from that code. On an exception, Python leaves the rest of that `try` body and goes to the handler; it does not resume the failed calculation afterward.

At 00:11:36 the lecturer first gives a generic error message. At 00:13:53 he binds the exception object to `e` and displays details. This follows that improved example, including the demonstrated broad `Exception` handler:

```python
from math import *
try:
    n = float(input("Enter a number: "))
    m = sqrt(n)
    print("Square root of this number is", m)
except Exception as e:
    print("Your number is not correct. Here are more details:")
    print(e)
print("Programme carries on")
```

With input `-5`, the handler prints its message and `math domain error`, then the final line displays `Programme carries on`. With input `9`, the calculation prints `3.0` and then that final line. The handler does not automatically ask for input again: a retry would need additional control flow.

| Situation | Where control goes |
|---|---|
| No exception in `try` | Skip `except`; continue afterward. |
| An exception caught by the handler | Leave `try`, run handler, continue afterward. |
| No matching handler | The exception propagates to the caller; unhandled, it stops normal execution. |

> [!warning] Do not hide programming mistakes
> The broad handler is the lecturer's demonstration. Do not wrap the whole unfinished game in it to turn unexpected bugs into “Water!” or silently continue. An invalid placement is an ordinary result in this assignment, not a reason to suppress Python errors.

## Part 6 — Raising an error from your own function (00:15:59–00:19:49)

`raise` signals an exception. `return` sends back a normal result. The lecturer's factorial example rejects values below 1:

```python
def my_factorial(n):
    if n < 1:
        raise ValueError("Factorial defined for positive numbers only")
    product = 1
    for i in range(1, n + 1):
        product *= i
    return product

print(my_factorial(5))
```

Output: `120`. Here `product *= i` means multiply `product` by `i` and store the result back. Calling this same function with `-10` instead raises `ValueError` with the displayed message; it does not return an error string. The caller can handle that exception using `try`/`except`.

> [!note] Not from the lecture: example boundary
> This is the lecturer's chosen **positive-integer** contract. Mathematically, `0!` is defined as 1, but this particular implementation rejects 0. Its lower-bound check alone is not a complete type check: a string can fail at `n < 1` with `TypeError`. Do not silently treat a lecture demonstration as a full input validator.

> [!warning] Common slips
> Confusing importing with calling; writing `.py` in an import; expecting `print` to return the calculated value; assuming `except` retries; confusing `raise` with `return`; hiding unrelated errors with a broad handler.

## Practice

1. After `import math`, which name calls the square-root function?
> [!success]- Answer
> `math.sqrt`, because `math` is the imported module name.

2. After `from math import sqrt`, can you call `sqrt(16)`? What value results?
> [!success]- Answer
> Yes; it returns `4.0`.

3. `my_add(3 + 4)` supplies how many arguments? The function expects two.
> [!success]- Answer
> One argument, the computed value 7. It raises `TypeError` because the second argument is missing.

4. Is a result of 6 possible from `random.randint(1, 6)`?
> [!success]- Answer
> Yes. Both bounds are included.

5. With input `"letters"`, which operation fails first in the square-root program?
> [!success]- Answer
> `float(...)`, before `sqrt` is called.

6. If the first operation in a `try` raises a caught exception, do the remaining statements in that `try` run?
> [!success]- Answer
> No. Control moves to the handler.

7. Does printing an error message in `except` automatically repeat `input()`?
> [!success]- Answer
> No. Repetition requires a loop or another explicit call.

8. Does the lecturer's factorial return a value for `-10`?
> [!success]- Answer
> No. It raises `ValueError` before reaching its return statement.

9. Does that same implementation accept 0? Explain from its condition, not from the mathematical definition.
> [!success]- Answer
> No. Its `n < 1` condition rejects 0.

## Next

[[Worksheet 29 modules and exceptions]], then [[30 Type hints basics]]. Apply the caller/function distinction to [[Worksheet Battleships 01 ship_type]] before advancing to another project function.
