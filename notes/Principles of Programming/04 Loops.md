---
topic: Principles of Programming (BUCI063H7), Topic 2, loops and iteration
lecture: "~/Projects/ai-tutor/lectures/BUCI063H7/Loops_default.txt"
---
# Loops and iteration: `while`, `for`, `range`

**The question:** how do you repeat code without copying it?
**The answer:** a **loop** runs a code body over and over. `while` repeats while a condition is `True`. `for` goes through an **iterable** one item at a time.

> [!tip] The one idea
> The deciding question: **do I know how many times to go round before the loop starts?**
> - **Yes** → `for` (usually with `range`). It's shorter and keeps count for you.
> - **No** (e.g. "until the user types stop") → `while`.
>
> Every `for` can be written as a `while`. The reverse isn't true.

*Timestamps are `hh:mm:ss`. Examples were run in Python.*

---

## Part 1 — Why loops? (00:00:00–00:03:06)

**Iteration** is "the repetitive execution of the same block of code over and over again" (00:00:43–00:00:57). It's the third control structure, after sequential and selection ([[03 Conditions]]).

The problem (00:01:05–00:02:58):
```python
s = "hello"
s += "!"        # same as  s = s + "!"
s += "!"
s += "!"        # ... five more times for six in total
```
"You can see this isn't really very scalable, is it?" A thousand marks would mean a thousand lines. Python has two kinds of loop: `while` and `for`.

---

## Part 2 — The `while` loop (00:03:06–00:10:03)

```
          ┌───────────────┐
 ───────► │  condition ?  │──── False ──► (leave the loop, carry on)
          └───────┬───────┘
                True
                  ▼
          ┌───────────────┐
          │   code body   │──┐
          └───────────────┘  │
                  ▲──────────┘   (back to the test)
```

Syntax (00:03:55–00:04:23):
```python
while condition:
    code body
```
- `condition` is a Boolean expression.
- While it's `True`, the body runs, then the condition is **tested again**.
- When it becomes `False`, the loop ends and the next line after the body runs.
- The body is **indented**, as with `if`.

### Example 1: append `!` n times (00:04:34–00:10:03)
Work in a **file** now, not the shell: "once we start using indentation and writing code bodies, this is the point where we really need to start putting our lines of code into a file" (00:04:41–00:05:01). Name it with a `.py` extension (convention, 00:05:01–00:05:31).

```python
s = "hello"
n = int(input("How many times? "))    # input is a string, so convert
m = 0                                 # counter, starts at 0
while m < n:
    s += "!"
    m += 1                            # increment the counter
print(s)
```
With `n = 10` this prints `hello!!!!!!!!!!`.

| Pass | `m` before | `m < n` | Action | `m` after |
|---|---|---|---|---|
| 1 | 0 | `True` | add `!` | 1 |
| 2 | 1 | `True` | add `!` | 2 |
| ... | | | | |
| 10 | 9 | `True` | add `!` | 10 |
| (test) | 10 | `False` | leave loop | |

> [!warning] Where `print` goes (00:08:47–00:09:23)
> The editor treats an indented `print(s)` as part of the body. "We want to make sure that the print statement is outside this body of code. Otherwise it will execute every time we loop around." Remove the indentation so it runs **once**, after the loop.

Why it's "scalable": the `s += "!"` line is written **once** (00:09:43–00:10:03).

### Example 2: words until `stop` (00:10:03–00:16:01)
We don't know how many words the user will type. Keep reading until they type `stop`:

```python
current_word = input("Enter a word ")
result = ""                               # empty string first
while current_word != "stop":
    result += current_word + " "          # word plus a space
    current_word = input("Enter a word ") # read the NEXT word
print(result)
```
Typing `one`, `two`, `three`, `stop` prints `one two three ` (a trailing space).

How it works:
- `current_word != "stop"` is `True` until the user types `stop`, and then the loop ends (00:11:38–00:11:58).
- The second `input` is inside the body, so each pass reads a new word (00:12:43–00:12:55).
- "Before we ran the code, we didn't know how many times round the loop we needed to go" (00:14:09–00:14:35). That's the clue to use `while`.

### Why `result = ""` first (00:14:35–00:16:01)
Comment the line out (a `#` at the start of a line makes it a comment) and the program fails:

```
NameError: name 'result' is not defined
```

> [!warning] `+=` needs a starting value
> `result += x` is shorthand for `result = result + x`. The right-hand side is evaluated first, and "the first time around the loop, result doesn't exist" (00:15:18–00:15:47). "You must make sure that your variable has been initialized to some value beforehand."

---

## Part 3 — Iterables and `range` (00:16:01–00:18:19)

An **iterable** is "a data type which we can return the values from one at a time" (00:16:14). We know one already: the **string** (its characters). More arrive in topic 3 ([[07 Lists and sets]], [[08 Dictionaries, tuples and strings]]).

### `range(start, stop[, step])` (00:16:50–00:18:19)
A built-in function that returns a sequence of **integers**. Square brackets in syntax mean **optional** (00:17:18–00:17:35).

- `start`: first value.
- `stop`: the sequence goes "up to stop minus one": **exclusive** of `stop` (00:17:35–00:17:52).
- `step`: defaults to `+1`. It can be "any integer and even a negative number" (00:18:03–00:18:12).

| Call | Values | Lecture |
|---|---|---|
| `range(0, 3)` | `0, 1, 2` | 00:17:52–00:18:03 |
| `range(0, 4)` | `0, 1, 2, 3` | 00:20:30–00:21:26 |
| `range(0, 100, 2)` | `0, 2, ..., 98` (max is 98, not 100 or 99) | 00:21:42–00:22:13 |
| `range(5, 0, -1)` | `5, 4, 3, 2, 1` (no `0`) | 00:22:13–00:22:41 |

```python
list(range(0, 4))         # [0, 1, 2, 3]
list(range(0, 100, 2))[-1]# 98
list(range(5, 0, -1))     # [5, 4, 3, 2, 1]
```
The more detailed breakdown of `range(len(lst)-1, -1, -1)` is in [[09 Codio - rev]].

---

## Part 4 — The `for` loop (00:18:19–00:24:03)

```
          ┌──────────────────────┐
 ───────► │ last item reached ?  │── Yes ──► (carry on after the body)
          └──────────┬───────────┘
                    No
                     ▼
          set  i  to the next item
                     ▼
          ┌───────────────┐
          │   code body   │──┐
          └───────────────┘  │
                  ▲──────────┘
```

Syntax:
```python
for i in sequence:
    code body
```
- `sequence` **must be an iterable** (a string, or `range(...)`) (00:18:33–00:18:56).
- Before each pass, Python checks whether the last item has been reached. If so it moves on. If not, it runs the body again (00:18:56–00:19:27).
- `i` is the **control variable**: "each time around the for loop, i will be set to the next value in the iterable" (00:19:27–00:19:42).
- Any name works. `i` is a convention for an index. A more meaningful name is better (00:19:59–00:20:22).

```python
for i in range(0, 4):
    print(i)
print("done")        # not indented: after the loop
```
Prints `0`, `1`, `2`, `3`, then `done`. "It prints from the first value to the second value minus one" (00:21:22).

### Looping over a string (00:22:52–00:24:03)
```python
s1 = "hello"
for i in s1:
    print(i)
```
Each pass, `i` is the **next character**: `h`, `e`, `l`, `l`, `o` (one per line). "The for loop will terminate when it gets to the end of the string. You don't have to work that out yourself."

### Example 1 again as a `for` (00:24:03–00:26:00)
```python
s = "hello"
n = int(input("How many times? "))
for m in range(0, n):
    s += "!"
print(s)
```
- No counter variable and no `m += 1`: "the for loop does that for us" (00:24:55–00:25:13).
- `m` isn't used inside the body, but takes `0, 1, ..., n-1` (00:25:13).
- "Less lines of code. It's much more succinct. And it's much more efficient for that reason. When you can use a for loop, it's much better to use a for loop than a while loop" (00:25:46–00:26:00).

---

## Part 5 — `for` or `while`? (00:26:00–00:27:08)

| | `for` | `while` |
|---|---|---|
| Use when | you know **before the loop starts** how many times to go | you don't know in advance |
| Example | add `!` n times | read words until `stop` |
| Counter | kept for you | you manage it (`m = 0`, `m += 1`) |

"Whenever you use a for loop, you can always implement this as a while loop instead." It's good practice "to identify beforehand whether you should use a while loop or a for loop" (00:26:41–00:26:58).

---

## Part 6 — Nested loops: a pyramid (00:27:08–00:33:02)

You can nest any control structure inside any other, "to any arbitrary level" (00:27:08–00:27:32).

**Task:** for `n = 3`, print
```
1 
2 2 
3 3 3 
```

```python
n = 3                              # hard-coded for simplicity (00:28:15–00:28:27)
for i in range(1, n + 1):          # outer loop: one pass per LINE
    for j in range(0, i):          # inner loop: i copies on this line
        print(i, end=" ")
    print()                        # new line after each row
```

Step by step:
1. **Outer loop** `range(1, n + 1)`: starts at 1 and "because the range goes from a start value to a stop value minus 1, we're going to have to add 1 to n" (00:28:49–00:29:26). So `i` is `1, 2, 3`.
2. **Inner loop** `range(0, i)`: goes round `i` times: once for `i = 1`, twice for `i = 2`, three times for `i = 3` (00:30:15–00:30:56, 00:32:31–00:33:02).
3. **`end=" "`**: by default `print` ends with a **new line**. The optional `end` parameter replaces it, here with a space (00:31:14–00:31:51).
4. **`print()`** with no arguments just prints a new line, ending the row (00:32:01–00:32:20).

| `i` | Inner loop `j` values | Printed on that line |
|---|---|---|
| 1 | `0` | `1` |
| 2 | `0, 1` | `2 2` |
| 3 | `0, 1, 2` | `3 3 3` |

---

> [!warning] Common slips
> - Putting `print(result)` inside the loop body when you wanted it after the loop.
> - Using `+=` on a variable that doesn't exist yet (`NameError`).
> - Expecting `range(0, 4)` to include 4, or `range(5, 0, -1)` to include 0. `stop` is never included.
> - Using `while` when `for` would do (more lines, more to get wrong).
> - Using `for` for "until the user types stop" (you can't know the count).
> - Forgetting that `input` returns a string before using it in `range` or `<`.

> [!note] Not from the lecture
> If a `while` body never changes the variable in the condition (for example, you forget `m += 1`), the condition stays `True` and the loop never ends. In a terminal, stop it with Ctrl+C.

---

## Practice

**1.** Write the values of `range(0, 4)`, `range(2, 10, 3)` and `range(5, 0, -2)`.
> [!success]- Answer
> `0, 1, 2, 3`, then `2, 5, 8` (the next, 11, is past the stop), then `5, 3, 1` (the next, -1, is past the stop at 0).

**2.** What is the largest value of `range(0, 100, 2)`?
> [!success]- Answer
> `98`. `stop` (100) is excluded, and with a step of 2 the last value below 100 is 98.

**3.** With `s = "hello"`, `n = 3`, `m = 0` and the `while m < n` loop from Part 2, what is `s` afterwards and what is `m`?
> [!success]- Answer
> `hello!!!` and `m` is `3`. The loop runs for `m = 0, 1, 2`, adding a `!` each time. At `m = 3` the test `3 < 3` is `False`.

**4.** This crashes with `NameError`. Why, and how do you fix it?
```python
for w in ["a", "b"]:
    result += w
print(result)
```
> [!success]- Answer
> `result += w` means `result = result + w`, and `result` doesn't exist the first time round. Fix: add `result = ""` before the loop.

**5.** Which loop do you use for each: (a) print every character of a word, (b) keep asking for a password until it's correct?
> [!success]- Answer
> (a) `for`: the string is an iterable, so you know the count up front. (b) `while`: you can't know how many tries it will take.

**6.** What does this print?
```python
for i in range(3):
    print(i, end=" ")
```
> [!success]- Answer
> `0 1 2 ` on one line. `end=" "` replaces the default new line with a space. (`range(3)` is `range(0, 3)`.)

**7.** Predict the output for `n = 4`:
```python
for i in range(1, n + 1):
    for j in range(0, i):
        print(i, end=" ")
    print()
```
> [!success]- Answer
> ```
> 1 
> 2 2 
> 3 3 3 
> 4 4 4 4 
> ```

**8.** Rewrite the `while m < n` loop for adding `!` as a `for` loop. What do you remove?
> [!success]- Answer
> ```python
> for m in range(0, n):
>     s += "!"
> ```
> Remove `m = 0` and `m += 1`. The `for` loop does the counting.

**9.** Write a loop that prints the characters of `"hey"` one per line.
> [!success]- Answer
> ```python
> for ch in "hey":
>     print(ch)
> ```
> Each pass `ch` is the next character: `h`, `e`, `y`.

**10.** Write a program that sums the numbers 1 to n, with `n` read from the keyboard.
> [!success]- Answer
> ```python
> n = int(input())
> total = 0
> for i in range(1, n + 1):
>     total += i
> print(total)
> ```
> `range(1, n + 1)` includes `n`. `total` is set to `0` first, as in the `result = ""` rule. For `n = 4` this prints `10`.

---

## Next
- [[05 Functions]]: packaging code you want to reuse.
