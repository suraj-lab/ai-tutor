---
topic: Principles of Programming (BUCI063H7), Topic 2, functions
lecture: "~/Projects/ai-tutor/lectures/BUCI063H7/Functions_default.txt"
---
# Functions

**The question:** how do you write code once and use it many times?
**The answer:** a **function** is a named body of code that does one defined task. You **define** it with `def`, then **call** it. A function can `return` a value (fruitful) or just do something (non-fruitful).

> [!tip] The one idea
> Defining a function **does not run it**. `def` only creates it. The body runs when you **call** it.
> - Variables made inside a function (`k`) exist only **while it runs**.
> - A function with no `return` gives back `None`.

*Timestamps are `hh:mm:ss`. Examples were run in Python.*

---

## Part 1 — What a function is, and why (00:00:00–00:01:19)

You've used built-in functions already: `print`, `input`, `range`, and also `type`, `id`, `int`, `str` ([[01 Simple data types]], [[02 Variables, assignment, input and output]]). Now you write your own.

"A function is a body of code that performs a specific and defined task" (00:00:28–00:00:47). Two reasons:
1. **Avoid repeating code** (00:00:47–00:00:57).
2. **Break a complex program into manageable chunks**, instead of "hundreds of lines of monolithic code" (00:00:57–00:01:19).

---

## Part 2 — Syntax (00:01:19–00:04:03)

```python
def function_name(parameter1, parameter2):
    """Doc string: what the function does, its parameters, what it returns."""
    code body
    return value
```

| Part | Meaning |
|---|---|
| `def` | reserved word, short for "define" (00:01:19) |
| `function_name` | uniquely identifies the function, like a variable name (00:01:28) |
| `(parameters)` | any number, and "doesn't have to have any" (00:01:35–00:01:51). The round brackets are still needed. |
| indented body | any control structures (`if`, `for`, `while`...) can go inside (00:01:51) |
| `return` | **optional**. It doesn't have to be the last line, "but it normally is" (00:02:12) |
| doc string | optional, between `"""` marks. The interpreter ignores it. It tells the reader what the function does, what its parameters are and what it returns (00:02:35–00:03:13) |

### Naming (00:03:13–00:04:03)
Identical to variables ([[02 Variables, assignment, input and output]]):
- Begin with a letter or underscore, then letters, numbers or underscores.
- Meaningful names: not `A` or `B`, but something like `update_hotel_booking`.
- Separate words with underscores.

---

## Part 3 — Fruitful and non-fruitful (00:04:03–00:04:29)

| | Fruitful | Non-fruitful |
|---|---|---|
| Returns a value? | **yes** | no |
| Example | `next_number` | `print_double` |

---

## Part 4 — The first function (00:04:29–00:07:13)

```python
def next_number(n):
    k = n + 1
    return k

a = 10
c = next_number(a)
print(c)             # 11
```

- `n` is the **parameter**, "just an identifier ... just like a variable" (00:04:54–00:05:16).
- "If we were to run this as it stands, it wouldn't do anything because all we've done is defined a function. So we actually need to **call** the function" (00:05:40–00:05:59).

### Control flow (00:06:31–00:07:13)
1. Python sees the `def`, creates the function but does **not run it**.
2. It goes to the first line that's **not indented**: `a = 10`.
3. Then `c = next_number(a)`: this **calls** the function, passing `a`.
4. Inside, `n` is `10`, so `k = 10 + 1` is `11`, and `return k` gives `11` back.
5. `c` becomes `11`, then `print(c)` prints it.

---

## Part 5 — What memory does (00:07:13–00:14:01)

The lecturer uses **Python Tutor** (PythonTutor.com, also built into Codio) to see how memory is used (00:07:13–00:08:31). It's "a really good learning tool for ... small pieces of code, up to probably about 20 lines". Red arrow: next line. Green arrow: line just run (00:08:43–00:09:22).

What it shows for the `next_number` code:

```
GLOBAL FRAME                          FRAME next_number  (exists only during the call)
  next_number ──► (function object)     n ──► [ 10 ]     (a different box from a)
  a ──► [ 10 ]                           k ──► [ 11 ]
  c ──► [ 11 ]   (after the call)        return value: 11
```

- Python treats a function as an **object**: `next_number` is a name pointing to it (00:09:55–00:10:25).
- `a = 10` makes a box with 10, labelled `a` (00:10:25–00:10:55).
- Calling creates a **new frame** just for that call. The variable `n` is only visible in it, and "we can't actually see the variable a in this function" (00:11:05–00:11:34).
- `n` is "a different box than ... where the value 10 is for the variable `a`" (00:11:39–00:12:01).
- `k` is created in the function frame and isn't visible to the main code (00:12:14–00:12:32).
- After `return`, "the frame for next_number has now gone ... `k` no longer exists" (00:13:03–00:13:41). `c` holds the returned `11`.
- The frames and "scope" are covered more in topic 4 (00:09:47–00:09:55).

---

## Part 6 — More examples (00:14:01–00:17:48)

### No parameters (00:14:01–00:14:46)
```python
def pi():
    return 3.14

print(pi())          # 3.14
```
"Even though it takes no parameters, we have to put the open and close round brackets in."

### Non-fruitful: `print_double` (00:14:46–00:15:30)
```python
def print_double(n):
    print(n * 2)

print_double(5)      # 10   (no extra print needed)
```

### What `print_double` gives back (00:15:30–00:17:48)
```python
c = print_double(5)  # prints 10; no error
print(c)             # None
```
- `pi()` returns a value, so you `print` it yourself. `print_double` has nothing to return, so printing a call to it would be pointless (00:15:55–00:16:17).
- A non-fruitful function "will return the data type None", "a null object": "no value in the box" (00:16:17–00:17:17).
- Adding a bare `return` makes no difference: still non-fruitful (00:17:21–00:17:48).

| Function | Parameters? | Returns? | Kind |
|---|---|---|---|
| `next_number(n)` | yes | `n + 1` | fruitful |
| `pi()` | no | `3.14` | fruitful |
| `print_double(n)` | yes | `None` | non-fruitful |

---

## Part 7 — Functions calling functions (00:17:48–00:22:45)

"We can also nest functions ... This is a very powerful programming technique" (00:17:48–00:17:58).

**Task:** `next_number_even(n)` returns `True` if the next number is even, otherwise `False`.

```python
def next_number_even(n):
    k = next_number(n)            # reuse the function we already wrote
    result = k % 2 == 0           # remainder 0 means even
    return result

a = 10
print(next_number_even(a))        # False  (11 is odd)
print(next_number_even(11))       # True   (12 is even)
```
- Reuse `next_number` "rather than duplicating the code". Here it's one line, "but in more complex examples, it could be hundreds" (00:18:38–00:18:57).
- `k % 2 == 0` is a Boolean expression ([[01 Simple data types]]) (00:19:16–00:19:49).
- The lecturer tests both outcomes (10 → `False`, 11 → `True`) (00:20:19–00:20:48).

### Making it shorter (00:20:49–00:22:45)
```python
def next_number_even(n):
    return next_number(n) % 2 == 0
```
- First return the Boolean expression directly (no `result` variable, and the brackets aren't needed).
- Then drop `k` too and call `next_number` inside the expression: one line.
- "It's normally good practice to do that within reason ... students have taken this to an extreme such that their code becomes unreadable" (00:21:27–00:21:50).
- "While you're learning to program, don't worry too much if your code is not necessarily as succinct" as someone else's or the sample solution (00:22:29–00:22:45).

---

## Part 8 — Scope of variables (00:22:45–00:24:04)

> [!warning] Inside is private. Outside is visible.
> - A variable made **inside** a function (like `k`) is only visible **while the function runs**. After the call it "just doesn't exist anymore" (00:22:55–00:23:06).
> - A variable defined **outside** (like `a = 11`) **can** be read inside the function (00:23:40–00:24:00).

```python
next_number_even(10)
print(k)        # NameError: name 'k' is not defined
```
Putting `print(k)` after the call gives "k is not defined" (00:23:10–00:23:30). Putting `print(a)` inside the function works (00:23:52–00:24:00).

---

> [!warning] Common slips
> - Defining a function and never calling it (nothing happens).
> - Leaving off the brackets when calling: `pi` is the function object, `pi()` is the call.
> - Printing the result of a non-fruitful function: you get `None`.
> - Using a function's local variable (like `k`) outside the function.
> - Forgetting `return`, so the caller gets `None`.
> - Indenting a `print`/`return` wrongly. Indentation says what's inside the function.

> [!note] Not from the lecture
> `print(pi)` without the brackets shows `<function pi at 0x...>`, which is the function object, not `3.14`.

---

## Practice

**1.** What does this print? Which lines run, and in what order?
```python
def next_number(n):
    k = n + 1
    return k

a = 10
c = next_number(a)
print(c)
```
> [!success]- Answer
> `11`. Order: the `def` is read (but not run), then `a = 10`, then `c = next_number(a)` (which runs lines 2 and 3 with `n = 10`), then `print(c)`.

**2.** Fruitful or non-fruitful?
```python
def pi():
    return 3.14

def print_double(n):
    print(n * 2)
```
> [!success]- Answer
> `pi` is fruitful (returns `3.14`). `print_double` is non-fruitful: it prints but returns nothing.

**3.** After `c = print_double(5)`, what is `c`, and what was printed?
> [!success]- Answer
> `10` is printed by the function. `c` is `None`, since `print_double` has no return value.

**4.** Why must `pi()` have brackets even though it takes no parameters?
> [!success]- Answer
> The brackets are what **call** the function. Without them you only have the name, i.e. the function object. "Even though it takes no parameters, we have to put the open and close round brackets in."

**5.** After a call to `next_number_even(10)`, what does `print(k)` do? And what if `a = 11` is set outside and a function does `print(a)`?
> [!success]- Answer
> `print(k)` gives `NameError: name 'k' is not defined`, because `k` only existed during the call. `print(a)` inside the function works, because variables outside a function are visible inside it.

**6.** What does `next_number_even(10)` return, and `next_number_even(11)`?
> [!success]- Answer
> `False` and `True`. `10 + 1 = 11` is odd, so `False`. `11 + 1 = 12` is even, so `True`.

**7.** Shorten this to a single line:
```python
def next_number_even(n):
    k = next_number(n)
    result = k % 2 == 0
    return result
```
> [!success]- Answer
> ```python
> def next_number_even(n):
>     return next_number(n) % 2 == 0
> ```

**8.** Write a function `is_even(n)` that returns `True` if `n` is even.
> [!success]- Answer
> ```python
> def is_even(n):
>     return n % 2 == 0
> ```
> `is_even(4)` is `True` and `is_even(7)` is `False`. It has a parameter and returns a Boolean, so it's fruitful.

**9.** Write `double(n)` that **returns** twice `n`, and say how it differs from `print_double`.
> [!success]- Answer
> ```python
> def double(n):
>     return n * 2
> ```
> `double(6)` gives back `12`, so you can store it (`x = double(6)`) or use it in another expression. `print_double(6)` only prints `12`, and storing its result gives `None`.

**10.** What does a function without a `return` give back?
> [!success]- Answer
> `None`: "a null object ... no value in the box."

---

## Next
- [[06 Objects, methods and mutation]]: objects, methods, and what "mutation" means.
