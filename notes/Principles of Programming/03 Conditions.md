---
topic: Principles of Programming (BUCI063H7), Topic 1, programming with conditions
lecture: "~/Projects/ai-tutor/lectures/BUCI063H7/Programming with conditions_default.txt"
---
# Programming with conditions: `if`, `elif`, `else`

**The question:** how does a program make a decision?
**The answer:** an `if` statement tests a **Boolean condition**. If it's `True`, the indented **code body** runs. `elif` and `else` add more branches, and exactly one branch runs.

> [!tip] The one idea
> Python uses **indentation** to say which lines belong to which branch.
> - The `if`, `elif` and `else` lines start at the **same** indentation.
> - Their bodies are indented **one level in**.
> - Only **one** body of an `if`/`elif`/`else` chain ever runs.

*Timestamps are `hh:mm:ss`. Examples were run in Python.*

---

## Part 1 — Program control structures (00:00:20–00:01:57)

"A program control structure" decides the order lines run. Python has **three** (00:00:29):

| Structure | What it does | Lecture |
|---|---|---|
| **Sequential** (the default) | each line runs one after another | every example so far |
| **Selection** (`if`) | choose what to run based on a condition | this one |
| **Repetition** (loops, "iteration") | repeat code | [[04 Loops]] |

Textbooks sometimes describe a fourth, the **case** control structure. "Python does not support the case control structure" (00:01:35–00:01:52).

---

## Part 2 — Code bodies and indentation (00:01:57–00:03:02)

A **code body** is "one or more lines of code that always executes as a unit" (00:02:02). In Python a body is **indented** to show which control structure it belongs to.

- Java and C++ use curly brackets for this. Python uses indentation, "so we have to be very, very careful to get our indentation correct. Otherwise, we can completely change the way a program will run" (00:02:35–00:03:02).
- The lecturer indents by two spaces, other tools use four. "It doesn't matter as long as the indentation is consistent" (00:08:04–00:08:18).

```python
n = 5
if n > 10:
    print("big")
print("done")        # not indented: always runs
```
Only `done` is printed. The `print("done")` line isn't part of the `if` body.

---

## Part 3 — The single `if` (00:03:02–00:09:29)

Flow diagram: a **diamond** is a decision, a **box** is an action (00:03:12–00:03:28).

```
          ┌───────────────┐
 ───────► │  condition ?  │──── False ───────────────┐
          └───────┬───────┘                          │
                True                                 ▼
                  ▼                          (carry on with the
          ┌───────────────┐                   next line of code)
          │   code body   │──────────────────────────┘
          └───────────────┘
```

Syntax (00:03:34–00:04:14):
```python
if condition:
    code body
```
- `condition` **must** be a Boolean expression: it returns `True` or `False` ([[01 Simple data types]]).
- The **colon** after the condition is required: "Make sure you put your colons on the end. Otherwise your code will not run" (00:15:29–00:15:37).
- `True` → the body runs. `False` → it's skipped.

### Demo problem (00:04:14–00:09:29)
Ask for two numbers. If the first is greater, print `The first number is greater`. Otherwise print nothing.

```python
s1 = input("Enter first number ")
s2 = input("Enter second number ")
n1 = int(s1)                  # input gives strings, so convert
n2 = int(s2)
if n1 > n2:
    print("The first number is greater")
```

The conversion is needed because "the input function returns a string" and we want an integer comparison (00:06:15–00:06:58; [[02 Variables, assignment, input and output]]).

| `n1` | `n2` | `n1 > n2` | Output |
|---|---|---|---|
| 10 | 20 | `False` | (nothing) |
| 20 | 10 | `True` | `The first number is greater` |

---

## Part 4 — `if` / `else` (00:09:29–00:13:04)

`else` gives a second body for when the condition is `False`: "rather than doing nothing" (00:10:10–00:10:20).

```python
if n1 > n2:
    print("The first number is greater")
else:
    print("The first number is not greater")
```

> [!warning] Layout
> "The else statement must be at the **same indentation level** as the if statement it is associated with" (00:11:10–00:11:24).

### The equal case (00:12:27–00:12:55)
With two equal numbers, `n1 > n2` is `False`, so the `else` body runs and prints `The first number is not greater`. A case that "isn't greater" includes "equal".

| `n1` | `n2` | `n1 > n2` | Branch |
|---|---|---|---|
| 20 | 10 | `True` | `if` |
| 10 | 20 | `False` | `else` |
| 20 | 20 | `False` | `else` |

---

## Part 5 — `if` / `elif` / `else` (00:13:04–00:17:54)

For more than two outcomes, add `elif` ("else if") (00:13:04–00:14:18):

```python
if n1 > n2:
    print("The first number is greater")
elif n1 == n2:
    print("The two numbers are equal")
else:
    print("The first number is less")
```

How it runs (00:13:18–00:14:18):
1. Test the `if` condition. If `True`, run its body, then **skip the rest**.
2. If `False`, test the next `elif`. If `True`, run its body.
3. If **all** are `False`, run the `else` body.

> [!tip] "Only one of these code bodies will be executed" (00:13:42–00:13:51)
> You can have "any arbitrary number of else if statements between an if statement and an else statement" (00:14:06).

Use `==` in the `elif`, not `=` (00:15:16–00:15:29). `if n1 = n2:` is a `SyntaxError`.

### Test every path (00:16:39–00:17:54)
There are three paths, so test with three inputs. "Each time I run it, I've tested a different path through the code."

| Inputs | Path tested | Output |
|---|---|---|
| 5, 3 | `if` | `The first number is greater` |
| 4, 4 | `elif` | `The two numbers are equal` |
| 3, 5 | `else` | `The first number is less` |

---

## Part 6 — Codio output must match exactly (00:15:52–00:16:20)

> [!warning] From the lecturer
> "It's very important that you adhere very precisely to these problem definitions ... You need to make sure your output is exactly as defined in the problem. Otherwise your code will not run correctly against our test cases, and it will be marked as incorrect."

The lecturer copies and pastes the strings from the problem text.

---

> [!warning] Common slips
> - Missing the colon after `if`, `elif` or `else` (`SyntaxError: expected ':'`).
> - Using `=` instead of `==` in a condition.
> - `else` or `elif` indented differently from its `if`.
> - Putting a line inside the body when it should run always, or the other way round.
> - Testing only one path. Three branches need three tests.
> - Misspelling the output text in a Codio problem.

> [!note] Not from the lecture
> Colour coding in the editor ("brown", "red", "blue" in Codio) quickly shows syntax errors (00:05:31–00:05:57). Use it.

---

## Practice

**1.** With `n1 = 20`, `n2 = 20` and the `if`/`else` version from Part 4, what is printed?
> [!success]- Answer
> `The first number is not greater`. `20 > 20` is `False`, so the `else` body runs.

**2.** For the `if`/`elif`/`else` from Part 5, what is printed for `(5, 3)`, `(3, 5)` and `(4, 4)`?
> [!success]- Answer
> `The first number is greater`, `The first number is less`, `The two numbers are equal`.

**3.** What's wrong with this?
```python
if n1 > n2
    print("greater")
```
> [!success]- Answer
> The colon is missing after the condition: `SyntaxError: expected ':'`. Write `if n1 > n2:`.

**4.** What's wrong with `if n1 = n2:`?
> [!success]- Answer
> `=` is assignment. A condition needs the equality operator `==`. Python gives a `SyntaxError`.

**5.** What is printed?
```python
n = 5
if n > 10:
    print("big")
print("done")
```
> [!success]- Answer
> `done` only. `n > 10` is `False`, so the indented `print("big")` is skipped. The `done` line isn't indented, so it always runs.

**6.** In an `if`/`elif`/`else` chain, can two bodies run in one pass?
> [!success]- Answer
> No. "Only one of these code bodies will be executed." The first condition that's `True` runs, then the rest are skipped. If none is `True`, the `else` runs.

**7.** How many test runs do you need to cover every path of an `if`/`elif`/`else`, and why?
> [!success]- Answer
> Three: one for the `if`, one for the `elif`, one for the `else`. Each run tests a different path through the code.

**8.** Write a program that reads an integer and prints `even` or `odd`. (Hint: `%` gives the remainder, see [[01 Simple data types]].)
> [!success]- Answer
> ```python
> n = int(input())
> if n % 2 == 0:
>     print("even")
> else:
>     print("odd")
> ```
> `n % 2 == 0` is `True` when 2 divides `n` exactly. `7` prints `odd` and `10` prints `even`.

**9.** Extend the `elif` demo so it also prints `Both numbers are positive` when both are above 0, after the comparison message. Which control structure do you need, and where does the new line go?
> [!success]- Answer
> A **second, separate** `if` after the whole chain, not another `elif`:
> ```python
> if n1 > 0 and n2 > 0:
>     print("Both numbers are positive")
> ```
> An `elif` would be skipped whenever an earlier branch ran, and one of the three earlier branches always runs.

---

## Next
- [[04 Loops]]: repeating code with `while` and `for`.
