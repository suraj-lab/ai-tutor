---
topic: Principles of Programming (BUCI063H7), Topic 1, simple data types, arithmetic and Boolean expressions
lecture: "~/Projects/ai-tutor/lectures/BUCI063H7/Simple data types_ arithmetic and Boolean expressions_default_97e5e4c7.txt"
---
# Simple data types, arithmetic and Boolean expressions

**The question:** what is a data type, and what does Python do when you mix them?
**The answer:** every value has a type (`int`, `float`, `str`, `bool`). An operator only works on combinations of types that make sense. Python converts for you when it safely can, and gives a `TypeError` when it can't.

> [!tip] The one idea
> Python checks **types** before it does anything.
> - `40 + 3.14` → it can convert safely, so it gives a `float` (no data lost).
> - `"hello" + 2` → it can't guess, so you get a `TypeError`. **You** convert with `str(...)` or `int(...)`.

*Timestamps are `hh:mm:ss` in the lecture. Examples were run in Python.*

---

## Part 1 — What is a data type? (00:00:09–00:01:50)

Almost every program has data (a person's salary, a person's name). Each piece of data has a **data type**. The simple (or "primitive") types are:

| Type | Python name | What it is | Example |
|---|---|---|---|
| integer | `int` | whole numbers: negative, positive or zero | `40` |
| floating point | `float` | a number with a decimal point | `3.14` |
| string | `str` | a sequence of alphanumeric characters | `"hello world"` |
| Boolean | `bool` | only two values | `True`, `False` |

### See the type: `type(...)` (00:02:13–00:03:19)
`type` is a **function**: a bit of code that does something useful. You pass it a **parameter** in round brackets.

```python
type(40)         # <class 'int'>
type(3.14)       # <class 'float'>
type(40.0)       # <class 'float'>   (the .0 makes it a float, 00:03:50–00:04:07)
type("hello")    # <class 'str'>
type(True)       # <class 'bool'>
```

"We don't have to think too much initially about our data types, because Python will assign what it thinks is the most appropriate data type" (00:03:08–00:03:19).

### Literals
A **literal** is "a piece of data represented in the form that we want to store it", for example `"hello world"`, `40.0` or `3.14` (00:04:54–00:05:08).

### Strings: quotes (00:04:17–00:06:15)
- Forgetting the closing quote gives a **syntax error** (an error in the grammar of the code). The message says `EOL` (end of line) while scanning a string literal.
- Single and double quotes are interchangeable: `'hello world'` and `"hello world"` are both `str`. The subtle differences come in topic 3.
- Shell tip: the up arrow brings back the last line you typed (00:05:14–00:05:23).

### Booleans are reserved words (00:06:15–00:07:28)
```python
True
False
```
There are **no quotes** around `True` and `False`: they're "reserved words". The lecturer says Python 3.9 has 36 of them, listed in the official documentation.

> [!note] Not from the lecture
> `keyword.kwlist` on my Python gives 35, because the exact number changes between versions. Don't rely on the count.

---

## Part 2 — Arithmetic operators (00:07:28–00:11:48)

| Operator | Name | Meaning | `40` and `3` give | Type of result |
|---|---|---|---|---|
| `+` `-` `*` | add, subtract, multiply | usual | | `int` if both are `int` |
| `/` | division | normal division | `13.333...` | always `float` |
| `//` | floor division | divide and **throw away the remainder** | `13` | `int` |
| `%` | modulus | divide and **keep only the remainder** | `1` | `int` |
| `**` | exponentiation | raise to a power | `2 ** 3` is `8` | `int` |

Use the shell "like a calculator" (00:08:24–00:08:33):

```python
40 + 2         # 42       (int)
40 + 3.14      # 43.14    (float)
40 / 3         # 13.333333333333334
40 // 3        # 13
40 % 3         # 1
2 ** 3         # 8        (2 × 2 × 2)
```

Why `//` is always an `int`: "we're throwing away everything to the right hand side of the decimal point" (00:11:00–00:11:07). Why `%` is: the remainder of dividing by 3 is 0, 1 or 2 (00:11:17–00:11:28).

### Mixed types: `int + float` gives `float` (00:09:15–00:10:03)
"The normal behavior of Python is to make sure that we don't lose any data when we execute an arithmetic expression." So `40 + 3.14` becomes `43.14`, not `43`.

---

## Part 3 — Strings and `+` (00:11:48–00:16:25)

`+` on two strings **concatenates** (joins) them (00:12:00–00:12:18):

```python
"hello" + "world"          # 'helloworld'    (no space unless you add one)
"hello" + " " + "world"    # 'hello world'
```

"These arithmetic operators are defined to work with particular combinations of data types that make sense" (00:12:54–00:13:03).

### A string plus an integer is a `TypeError` (00:13:13–00:13:56)
```python
"hello" + 2    # TypeError: can only concatenate str (not "int") to str
```
Python "doesn't know what to do here".

### Fix 1: turn the number into a string (00:13:56–00:14:48)
```python
"hello" + str(2)      # 'hello2'
"hello" + str(3.14)   # 'hello3.14'
```
`str` is another function. It turns the integer literal into "a string with a single character in it that represents the number two".

### Fix 2: turn the string into a number (00:15:31–00:16:25)
```python
"5" + 2          # TypeError (same error)
int("5") + 2     # 7
```
"We're essentially doing the opposite."

---

## Part 4 — Type conversion (00:16:35–00:17:54)

There are **two kinds**:

| | Implicit | Explicit |
|---|---|---|
| Who does it | Python, using predefined rules | **You**, using `int(...)`, `str(...)` |
| When | it can convert without losing data | Python's rules can't decide |
| Example | `40 + 3.14` → `float` | `"hello" + str(2)` |

> [!warning] Explicit conversion can lose data (00:17:32–00:17:54)
> ```python
> int(3.14)    # 3   (the .14 is gone)
> ```
> "You'll end up with an integer three, and you'll have lost data as a result of that."

Why Python is easy to learn: "it does this type conversion for you most of the time. But it tries to guess sometimes what you want ... if it can't guess, it will give you some sort of error" (00:15:04–00:15:31).

> [!note] Not from the lecture
> `int("3.5")` raises `ValueError`. `int` on a string only accepts whole numbers. Convert with `int(float("3.5"))` if you really need to.

---

## Part 5 — Comparison operators (00:17:54–00:19:34)

Each takes **two operands** (literals or variables, one either side) and returns a **Boolean**.

| Operator | Meaning | `3 ? 4` |
|---|---|---|
| `==` | equal to | `3 == 4` → `False` |
| `!=` | not equal to | `3 != 4` → `True` |
| `<` | less than | `3 < 4` → `True` |
| `>` | greater than | `3 > 4` → `False` |
| `<=` | less than or equal | `3 <= 4` → `True` |
| `>=` | greater than or equal | `3 >= 4` → `False` |

> [!warning] `==` is not `=` (00:19:15–00:19:34)
> `==` is the **equality** operator: it tests whether two values are the same. A single `=` is **assignment** (next lecture, [[02 Variables, assignment, input and output]]). "We need to be very careful not to confuse" them.

---

## Part 6 — Logical operators (00:19:34–00:21:51)

They also return a Boolean.

| Operator | Operands | Result |
|---|---|---|
| `not` | one, on the **right** | the opposite: `not True` is `False`, `not False` is `True` |
| `and` | two | `True` only if **both** are `True` |
| `or` | two | `True` if **either** is `True` |

Truth table:

| `a` | `b` | `a and b` | `a or b` |
|---|---|---|---|
| `True` | `True` | `True` | `True` |
| `True` | `False` | `False` | `True` |
| `False` | `True` | `False` | `True` |
| `False` | `False` | `False` | `False` |

```python
True and False    # False
True or False     # True
not False         # True
not True          # False
```

Used in the Codio problems, for example `if name1 == name2 and number1 != number2:` ([[10 Codio - cross_check]]).

---

> [!warning] Common slips
> - Writing `"hello" + 2`. One side has to be converted first.
> - Writing `=` when you meant `==` in a comparison.
> - Thinking `/` gives an `int`. It always gives a `float`, even for `4 / 2` (that's `2.0`).
> - Quoting `True`: `"True"` is a string, not a Boolean.
> - Converting a float with `int(...)` and not noticing the lost decimals.

---

## Practice

Try each on paper first. Click the answer to check.

**1.** What are the types of `40`, `40.0`, `"40"` and `True`?
> [!success]- Answer
> `int`, `float`, `str`, `bool`. The `.0` makes it a `float`, and the quotes make it a `str`.

**2.** What are `17 // 5`, `17 % 5`, `17 / 5` and `2 ** 4`?
> [!success]- Answer
> `3`, `2`, `3.4`, `16`. Check: $5 \times 3 + 2 = 17$, so quotient 3 and remainder 2.

**3.** What are the types of `7 // 2`, `7 / 2` and `2 + 1.0`?
> [!success]- Answer
> `int`, `float`, `float`. `//` always gives an `int`, `/` always gives a `float`, and `int + float` gives a `float` so no data is lost.

**4.** `"ab" + 3` gives an error. Which error, and how do you fix it so the result is `"ab3"`?
> [!success]- Answer
> `TypeError`: you can only concatenate a string to another string. Fix: `"ab" + str(3)`.

**5.** `"4" + 2` gives an error. Change it so the result is `6`.
> [!success]- Answer
> `int("4") + 2`. This time the string is converted to an integer (the opposite of question 4).

**6.** What is `int(9.99)`? Is the conversion implicit or explicit? Is anything lost?
> [!success]- Answer
> `9`. It's **explicit**, because you called `int`. The `.99` is lost, and `int` doesn't round.

**7.** Evaluate `not (3 < 4 and 5 == 5)`.
> [!success]- Answer
> Inside: `3 < 4` is `True` and `5 == 5` is `True`, so `True and True` is `True`. Then `not True` is `False`.

**8.** Evaluate `(3 > 4) or (2 != 2)`.
> [!success]- Answer
> `3 > 4` is `False` and `2 != 2` is `False`. `False or False` is `False`, since neither side is `True`.

**9.** What's the difference between `x = 5` and `x == 5`?
> [!success]- Answer
> `x = 5` is **assignment**: it stores 5 in `x`. `x == 5` is the **equality** comparison: it returns `True` or `False` and changes nothing.

---

## Next
- [[02 Variables, assignment, input and output]]: storing values in variables, and reading and printing data.
