---
topic: Principles of Programming (BUCI063H7), Topic 3 Codio problem, Sort some sums
lecture: "Live lecture solution (typed from what the lecturer wrote). Background: Lists and sets (07), Loops (04), Variables and input (02), Dictionaries, tuples and strings (08)"
---
# Codio: Sort some sums

**The problem:** read two lines of numbers (separated by spaces). Print the items `i` from the **first** line that add up to `10` with some number `j` from the **second** line, from smallest to largest. If a number is repeated in the first line, print it several times.

| Input line 1 | Input line 2 | Output |
|---|---|---|
| `5 6 3 2 5` | `5 1 7 1 2` | `3 5 5` |

**The answer in one line:** split both lines, try every pair `a`, `b` with two nested loops, keep `a` when `int(a) + int(b) == 10`, sort, print.

> [!tip] The one idea
> The numbers arrive as **strings** and stay strings. You convert **at the moment you use them**:
> - `int(a) + int(b)` to **add** them,
> - `int(a)` when you **store** a result, so `sort()` sorts by number and not alphabetically,
> - `print` converts ints back to text for you.
>
> A **nested loop** tries every pair: for each `a`, every `b`.

*Built from [[07 Lists and sets]], [[04 Loops]], [[02 Variables, assignment, input and output]] and [[08 Dictionaries, tuples and strings]]. All code was run in Python.*

---

## Part 1 — Do the example by hand first

For each `i` in the first line, which `j` would it need (`10 - i`), and is that in the second line `5 1 7 1 2`?

| `i` | needed `j` | in the second line? | printed? |
|---|---|---|---|
| 5 | 5 | yes | yes |
| 6 | 4 | no | no |
| 3 | 7 | yes | yes |
| 2 | 8 | no | no |
| 5 | 5 | yes | yes |

That gives `5, 3, 5`. Sorted from smallest to largest: `3 5 5`. The `5` appears twice because it appears twice in the **first** line.

---

## Part 2 — The lecturer's solution

Exactly as he wrote it (his indentation was 2 spaces, with 5 on the `append` line):

```python
first = input().split()
second = input().split()

result = []

for a in first:
  for b in second:
    if int(a) + int(b) == 10:
     result.append(int(a))

result.sort()

for n in result:
  print(n, end=" ")
```

It's valid Python: inside one block every line must be indented the **same** amount, and a body must be indented **more** than the line above it. The common style is 4 spaces per level, so here it is again with comments:

```python
first = input().split()          # one string -> list of STRINGS, e.g. ['5','6','3','2','5']
second = input().split()         # same for the second line

result = []                      # the answers; created once, before the loops

for a in first:                  # outer loop: take one a from the first line
    for b in second:             # inner loop: try EVERY b from the second line
        if int(a) + int(b) == 10:        # convert both to ints to add them
            result.append(int(a))        # store a as an INT

result.sort()                    # smallest to largest; changes the list in place

for n in result:                 # one pass over the sorted answers
    print(n, end=" ")            # end=" " keeps everything on one line
```

### Line by line

| Lines | What happens | Why |
|---|---|---|
| `first = input().split()` | `input()` returns **one string**. `.split()` cuts it at the spaces into a **list of strings**. | `input` always returns a string ([[02 Variables, assignment, input and output]], 00:14:10). `split` is in [[08 Dictionaries, tuples and strings]], 00:31:05–00:31:55. |
| `result = []` | an empty list for the answers | created **once, before** the loops ([[09 Codio - rev]]) |
| `for a in first:` | `a` is each string from the first line in turn | looping over a list ([[07 Lists and sets]], 00:10:28–00:11:54) |
| `for b in second:` | for **each** `a`, `b` runs through the whole second line | a loop inside a loop ([[04 Loops]], 00:27:08–00:33:02) |
| `int(a) + int(b) == 10` | convert both strings to ints, add, compare to `10` | `'5' + '5'` would be `'55'`, not `10` ([[01 Simple data types]]) |
| `result.append(int(a))` | add `a` as an **int** | so `sort()` orders by number |
| `result.sort()` | sort the answers | after both loops, so it runs **once**. It returns `None`: don't write `result = result.sort()` ([[06 Objects, methods and mutation]]) |
| `print(n, end=" ")` | print each number followed by a space, not a new line | `end` replaces the default new line ([[04 Loops]], 00:31:14). `print` converts the int to text itself. |

### The nesting, step by step
The inner loop runs completely for **each** value of `a`, so `if` runs $5 \times 5 = 25$ times for the example (I counted). Only three of those pairs add to 10:

| `a` | `b` | `int(a) + int(b)` | kept? |
|---|---|---|---|
| `'5'` | `'5'` | 10 | yes → `result = [5]` |
| `'3'` | `'7'` | 10 | yes → `result = [5, 3]` |
| `'5'` (second one) | `'5'` | 10 | yes → `result = [5, 3, 5]` |

After `sort()`: `[3, 5, 5]`. The loop prints `3 5 5 `.

---

## Part 3 — Tested

I ran the lecturer's code exactly as written:

| Line 1 | Line 2 | Output |
|---|---|---|
| `5 6 3 2 5` | `5 1 7 1 2` | `3 5 5 ` |
| `4 9 1 4` | `6 1 9 5` | `1 4 4 9 ` |
| `1 2` | `3 4` | (nothing) |
| `10 3` | `0 7` | `3 10 ` |
| `5` | `5 5` | `5 5 ` ← see below |
| `3 3` | `7 7 7` | `3 3 3 3 3 3 ` ← see below |

The output has a **trailing space** after the last number, because every number is printed followed by `" "`.

> [!warning] Two things about the last two rows
> The `append` is inside the inner `if`, so `a` is added **once for every `b` that matches**. If the second line has repeated numbers, `a` is repeated too. `5` with `5 5` gives two 5s, and `3 3` with `7 7 7` gives six 3s (2 copies × 3 matches). The problem's example has no repeats in the second line, so the lecture's code passes it.
>
> Only repeats in the **first** line are meant to repeat in the output. Whether Codio's tests include repeats in the second line, I haven't seen. If you ever need "print `a` once however many `b` match", see the variants below.

---

## Part 4 — Getting the answer out (ints and lists → strings)

The lecturer's point: you often need to turn ints and lists **back into strings** to print properly.

| From | To | How |
|---|---|---|
| `'5'` (string) | `5` (int) | `int('5')` |
| `'5 6 3'` (one string) | `['5', '6', '3']` | `.split()` |
| `5` (int) | `'5'` | `str(5)` |
| `['3', '5', '5']` (list of strings) | `'3 5 5'` | `" ".join(...)`, the reverse of `.split()` |
| `[3, 5, 5]` (list of ints) | `'3 5 5'` | `" ".join(str(n) for n in result)` |

### `str` (Simple data types, 00:14:12–00:14:48)
```python
"Total: " + 5           # TypeError: can only concatenate str (not "int") to str
"Total: " + str(5)      # 'Total: 5'
```
`print("n is", n)` works with an int, because `print` converts for you. You need `str(...)` only when you join with `+` or build a string yourself.

### A list is not printed as `3 5 5`
```python
print(result)           # [3, 5, 5]   brackets and commas come too
```
`str([3, 5, 5])` is the 9-character string `'[3, 5, 5]'`.

### Two ways to print the numbers on one line

| Way | Code | Output |
|---|---|---|
| the lecturer's loop | `for n in result:` / `print(n, end=" ")` | `3 5 5 ` (trailing space) |
| `join` | `print(" ".join(str(n) for n in result))` | `3 5 5` (no trailing space) |

`join` glues a list of **strings** into one string, with the text before the dot **between** the pieces:

```python
" ".join(["3", "5", "5"])      # '3 5 5'
",".join(["3", "5"])           # '3,5'
"".join(["3", "5"])            # '35'
" ".join([])                   # ''
" ".join([3, 5, 5])            # TypeError: sequence item 0: expected str instance, int found
```
It only accepts strings, so convert each int first (`str(n) for n in result`, or `map(str, result)`; both give `3 5 5`).

> [!note] Source
> `join` was covered in the live lecture. It isn't in the recorded lectures I have transcripts for, so the examples here come from running them in Python.

---

## Part 5 — Variants (not what the lecturer wrote)

### Variant 1: add `a` only once, however many `b` match
```python
for a in first:
    found = False                    # reset for each a
    for b in second:
        if int(a) + int(b) == 10:
            found = True             # at least one partner
    if found:                        # after the inner loop: once per a
        result.append(int(a))
```
Same answers as the lecturer's code on the example. On `3 3` / `7 7 7` it gives `3 3`, and on `5` / `5 5` it gives `5`.

### Variant 2: `in` instead of an inner loop
```python
first = []
for s in input().split():
    first.append(int(s))
second = []
for s in input().split():
    second.append(int(s))

result = []
for i in first:
    if 10 - i in second:
        result.append(i)
result.sort()
```
Shorter in the loops, longer in the set-up (the strings are converted to ints once). It also adds each `i` once.

---

> [!warning] Common slips
> - Forgetting `int(...)`: `'5' + '5'` is `'55'`, and `'5' == 5` is `False`.
> - Appending the **string** `a` instead of `int(a)`: `sort()` then orders alphabetically, so `'10'` comes before `'3'` (`10 3` instead of `3 10`).
> - Writing `result = result.sort()`: the result is `None`.
> - `result = []` **inside** the loops.
> - Indenting `result.sort()` under the outer loop. It must run once, after both loops.
> - Mixing indentation inside one block (some lines 4 spaces, some 5 where they should match).
> - Printing the list directly: you get `[3, 5, 5]` with brackets.
> - A trailing space after the last number: check whether Codio compares exactly.
> - `" ".join(result)` on a list of ints (`TypeError`).

---

## Practice

**1.** Line 1 is `4 9 1 4`, line 2 is `6 1 9 5`. What does the lecturer's code print?
> [!success]- Answer
> `1 4 4 9 ` (with a trailing space). Every `a` has a partner: `4`→`6`, `9`→`1`, `1`→`9`, `4`→`6`. All four are kept, then sorted.

**2.** After `first = input().split()` and typing `5 6 3 2 5`, what is `first`, and what type are its items?
> [!success]- Answer
> `['5', '6', '3', '2', '5']`: a list of **strings**. They aren't numbers until you use `int(...)`.

**3.** With 5 numbers in each line, how many times does the `if` line run?
> [!success]- Answer
> $5 \times 5 = 25$. The inner loop runs fully (5 times) for each of the 5 values of `a`.

**4.** Why is `int(a)` written twice in the lecturer's code?
> [!success]- Answer
> Once inside the `if` to **add** (`int(a) + int(b)`), and once in `append(int(a))` to **store** an int, so that `sort()` sorts by number. Neither converts `a` itself: `a` stays a string.

**5.** If `append(int(a))` were `append(a)`, what happens for line 1 `10 3` and line 2 `0 7`?
> [!success]- Answer
> `result` holds the **strings** `['10', '3']`. `sort()` sorts them alphabetically (`'10'` before `'3'`) and it prints `10 3 `. The right answer is `3 10 `.

**6.** What does `print(n, end=" ")` do, compared with `print(n)`?
> [!success]- Answer
> `end=" "` ends each print with a space instead of a new line, so all the numbers appear on one line: `3 5 5 `. Plain `print(n)` gives each number on its own line (`3`, `5`, `5`).

**7.** What is wrong with `result = result.sort()`?
> [!success]- Answer
> `sort` is a mutating method and returns `None`, so `result` becomes `None`. Write `result.sort()` on its own.

**8.** Predict the lecturer's output for line 1 `3 3` and line 2 `7 7 7`. Is that what the problem intends?
> [!success]- Answer
> `3 3 3 3 3 3 `: six 3s. Each of the 2 copies of `3` matches all 3 sevens, and `append` runs for every match (2 × 3). The problem intends `3 3`: repeats in the **first** line repeat, but a second-line repeat shouldn't. The `found` variant gives `3 3`.

**9.** Replace the last two lines of the lecturer's code with one `print` using `join`. What changes in the output?
> [!success]- Answer
> `print(" ".join(str(n) for n in result))`. The output is the same numbers, but **without the trailing space**: `3 5 5` instead of `3 5 5 `.

**10.** What does the program print when no pair adds to 10 (for example `1 2` and `3 4`)?
> [!success]- Answer
> Nothing. `result` is empty, so the last loop never runs and nothing is printed (not even a new line).

**11.** Where must `result.sort()` go, and why?
> [!success]- Answer
> After **both** loops, at the same indentation as the outer `for`, so it runs once on the complete list. Inside the loops it would run again after every addition.

---

## Next
- Back to [[Principles of Programming/00 Progress]].
