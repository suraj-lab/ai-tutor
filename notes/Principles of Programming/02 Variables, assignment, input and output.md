---
topic: Principles of Programming (BUCI063H7), Topic 1, variables, assignment, input and output
lecture: "~/Projects/ai-tutor/lectures/BUCI063H7/Variables_ assignments_ input and output_default_0ceedf57.txt"
---
# Variables, assignment, input and output

**The question:** how does a program remember data, and how does it get data in and out?
**The answer:** a **variable** is a named label for a value in memory. `=` assigns, `input()` reads a string from the keyboard, and `print()` shows values on the screen.

> [!tip] The one idea
> A variable is a **label on a value**, and `=` points the label at a value.
> - **Reassigning** `num_days = 3` doesn't overwrite the 2. It makes a **new** 3 and moves the label (the `id` changes).
> - `input()` **always returns a string**. If you want a number, convert it: `int(input())`.

*Timestamps are `hh:mm:ss`. Examples were run in Python.*

---

## Part 1 — What a variable is (00:00:32–00:02:54)

"A variable is a named location for data. We can consider it as a labelled box which we put our data in" (00:00:32–00:00:41).

- Every variable has a **data type** ([[01 Simple data types]]).
- Python gives each variable a unique **identifier** that references where the data is stored in memory. On some Python versions it's the memory address, but not necessarily (00:01:03–00:01:20).

### Naming rules (00:01:20–00:02:54)
- Must start with a **letter or an underscore**.
- May contain letters, numbers and underscores. **No other special characters** (no `&`, `*`).
- Must **not** be a **reserved word** (`if`, `while`, `for`, `True`, `False`).
- Convention: meaningful names, and separate words with an underscore, e.g. `num_days`. "If you want to become a professional programmer, it's very important that you adhere to the accepted coding styles" (00:03:48–00:04:07).

| Name | Legal? | Why |
|---|---|---|
| `num_days` | yes | letters and underscore |
| `a2` | yes | a digit is fine, just not first |
| `_total` | yes | may start with underscore |
| `2a`, `1` | **no** | starts with a digit (syntax error) |
| `for` | **no** | reserved word (syntax error) |
| `my-var` | **no** | `-` is a special character |

### Loosely typed (00:02:54–00:03:20)
Python is "loosely typed", or type inferred, unlike Java and C++. You don't declare a variable's type. Python works it out from the value.

---

## Part 2 — Assignment (00:03:20–00:06:04)

```python
num_days = 2
type(num_days)    # <class 'int'>
id(num_days)      # a unique number: the identifier
```

What happened: Python "allocated a new piece of memory", labelled it `num_days` and stored `2` there (00:04:21–00:04:40). `id(...)` is a built-in function, like `type`, that shows the identifier (00:05:14–00:05:58).

### Reassignment makes a new object (00:06:04–00:07:26)
```python
num_days = 2
id(num_days)        # e.g. 140...A
num_days = 3
id(num_days)        # a DIFFERENT number
```

> [!warning] "Quite important to understand in Python"
> It looks as though the value changed from 2 to 3. But "rather than overwriting the value two in memory with the value three, it's created a new identifier and put three in that memory location". The label moved to a new `3`.

This idea is the foundation of mutability in [[06 Objects, methods and mutation]].

```
Before reassigning           After  num_days = 3

num_days ──► [ 2 ]           num_days ──► [ 3 ]
                                          [ 2 ]  (no longer labelled)
```

---

## Part 3 — More assignment (00:07:26–00:12:01)

### Many variables (00:07:26–00:08:32)
```python
a = 1
b = 2
c = 3
```
"Complex programs may have hundreds and possibly even thousands of variables."

### Variable to variable (00:08:32–00:09:26)
```python
d = c
id(c) == id(d)    # True
```
Both names point at the **same** memory location.

```
c ──┐
    ├──► [ 3 ]
d ──┘
```

### Arithmetic in an assignment (00:09:26–00:10:52)
```python
a = a + 1
```
"Mathematically, that actually looks quite dubious. But in programming, this is fine." Evaluate the **right-hand side** first (`a + 1`), then set the variable on the left to that result.

### Shorthand: `+=` (00:10:11–00:10:52)
```python
a += 1      # exactly equivalent to  a = a + 1
```
This is "syntactic sugar": a more succinct way of writing the same thing.

### Any data type (00:10:52–00:11:49)
```python
s = "hello world"
s1 = s
type(s1)    # <class 'str'>
print(s1)   # hello world
```

---

## Part 4 — The most common beginner error (00:12:01–00:13:09)

> [!warning] `=` is assignment. `==` is equality.
> - `=` stores a value in a variable.
> - `==` compares two values and returns a Boolean.
>
> `s2 == s1` when `s2` doesn't exist yet gives an error, because "it's trying to work out whether string s2 is the same as string s1. But string s2 hasn't actually been declared or initialized yet" (00:12:23–00:12:46). In Python that's a `NameError`.
>
> Also: when writing a comparison, "make sure you use two equals rather than a single equals" (00:12:46–00:13:01).

---

## Part 5 — Input (00:13:09–00:17:56)

A program needs the user to give it data and to see its results (00:13:15–00:13:27). **Most of the Codio problems need input** (00:13:39–00:13:59).

```python
s1 = input()
```
- `input()` waits for a line from the keyboard and for **Enter**.
- It **returns a string** and you assign it to `s1`.

### The optional prompt (00:15:16–00:15:54)
Many functions take **optional arguments**. `input` takes a prompt string:
```python
s2 = input("Please enter name ")      # the trailing space makes the prompt look neat
```

### `input` always returns a string (00:16:06–00:17:56)
```python
num_days = input()      # you type 3
num_days += 1           # error: you can't add 1 to a string
```
Fix with **explicit type conversion** ("casting"):
```python
num_days = int(input())
num_days += 1           # works
```
> [!warning] "Remember, it always returns a string"
> If you want a float or another type, convert it yourself.

> [!note] Not from the lecture
> The error you get here is `TypeError`, as in [[01 Simple data types]].

---

## Part 6 — Output with `print` (00:17:56–00:20:52)

- `print` converts a variable to a string for you: no need to call `str` (00:18:07–00:18:18).
- It takes a **variable number of arguments**, separated by commas.
- It puts **a space** between them automatically (00:19:44–00:19:55).
- You can mix explicit strings and variables (00:19:55–00:20:30).

```python
s1 = "Richard"
num_days = 5
print(s1, num_days)                                  # Richard 5
print(s1, "has a booking for", num_days, "days")     # Richard has a booking for 5 days
```
"The print statement is actually a really flexible function." String formatting comes in later topics (00:20:35–00:20:52).

### A full little program
```python
name = input("Please enter name ")
num_days = int(input("Please enter days "))
print(name, "has a booking for", num_days, "days")
```
With the inputs `Richard` and `3`, this prints `Richard has a booking for 3 days`.

---

> [!warning] Common slips
> - Starting a name with a digit, or using `for`, `if` or `while` as a name.
> - Using `==` when you mean `=`, or the other way round.
> - Forgetting that `input()` gives a **string**, and then adding to it.
> - Thinking `d = c` makes a copy. Both names point at the same object.
> - Thinking reassignment overwrites the old value in memory.

---

## Practice

**1.** Which are legal variable names: `num_days`, `2days`, `for`, `_total`, `a2`, `my-var`?
> [!success]- Answer
> Legal: `num_days`, `_total`, `a2`. `2days` starts with a digit, `for` is reserved, `my-var` has a `-`.

**2.** After `a = 4`, `a = a + 1`, `a += 2`, what is `a`?
> [!success]- Answer
> `7`. `a = a + 1` makes 5, and `a += 2` is the same as `a = a + 2`.

**3.** After `x = 3`, `y = x`, `x = 5`, what is `y`? Why?
> [!success]- Answer
> `3`. `y = x` points `y` at the object `3`. `x = 5` makes a **new** object `5` and moves only the label `x`. `y` still points at `3`.

**4.** `n = input()` and the user types `7`. What does `n + 1` do? How do you fix it?
> [!success]- Answer
> `TypeError`, because `n` is the **string** `"7"`. Fix: `n = int(input())`, then `n + 1` is `8`.

**5.** What does `print("a", 1, "b")` output?
> [!success]- Answer
> `a 1 b`. `print` separates arguments with a space and converts `1` to a string itself.

**6.** With `s = "5"`, what are `s + s` and `int(s) + int(s)`?
> [!success]- Answer
> `"55"` (string concatenation), then `10` (integer addition).

**7.** You type `s2 == s1` before `s2` exists. What happens?
> [!success]- Answer
> A `NameError`: `s2` hasn't been assigned. `==` compares two existing values. It doesn't create anything.

**8.** Write a program that asks for a name and a number of days, then prints `Richard has a booking for 3 days` when the inputs are `Richard` and `3`.
> [!success]- Answer
> ```python
> name = input("Please enter name ")
> num_days = int(input("Please enter days "))
> print(name, "has a booking for", num_days, "days")
> ```
> `int(...)` is needed only if you do arithmetic on the number. For printing alone, the string works too.

---

## Next
- [[03 Conditions]]: making decisions with `if`, `elif` and `else`.
