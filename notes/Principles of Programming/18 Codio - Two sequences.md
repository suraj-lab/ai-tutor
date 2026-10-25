---
topic: Principles of Programming (BUCI063H7), Topic 3 Codio problem, Two sequences (membership, values vs positions, conversion before sorting)
lecture: "Lists and sets (07), Dictionaries, tuples and strings (08), Objects, methods and mutation (06)"
---
# Codio: Two sequences

> [!question] The question
> Given two sequences of numbers, print the numbers that are in the fist sequence but not in the second. Print those numbers in the ascending order. For simplicity, only consider the sequences without repeating numbers (in each sequence separately) as input.
>
> Example — Input `20 4 45 6 10` and `9 10 6 3`, Output `4 20 45`.
> >
> *Hint: use the `sort()` method of lists.*

**The problem:** read two lines, each a sequence of numbers with no repeats within itself. Print the numbers that are in the first sequence but **not** in the second, in ascending order.

| Input | Output |
|---|---|
| `20 4 45 6 10` | |
| `9 10 6 3` | `4 20 45` |

Codio's hint: *use the `sort()` method of lists.*

**The answer in one line:** read two lines into two lists, convert both to numbers, collect the survivors of `x not in seq2`, then sort that collected list and print it.

**Runnable file:** `~/Projects/ai-tutor/codio-solutions/18_two_sequences.py`

> [!tip] The one idea
> "In the first but not the second" is a **membership** question, not a **position** question. `seq1[i] != seq2[i]` compares position 0 with position 0, position 1 with position 1 — a different question, and one that crashes when the lists have different lengths. `x not in seq2` asks *"does this value appear anywhere in there?"* and doesn't care how long either list is.

*Built from [[07 Lists and sets]], [[08 Dictionaries, tuples and strings]] and [[06 Objects, methods and mutation]]. All code run in Python.*

---

## Part 1 — The wrong shape, and exactly how it breaks

The tempting first attempt compares the two lists side by side:

```python
if int(seq1[i]) != int(seq2[i]):
```

Run on the example:

```
IndexError: list index out of range
```

`seq1` has 5 elements, `seq2` has 4. Indexes 0–3 pair up; at `i = 4` there is `seq1[4]` but no `seq2[4]`. Forced to finish by using equal lengths, it printed `[3]` — a single **index**, not four elements — so the answer was wrong in two separate ways.

| approach | the question it asks | needs equal lengths? | right here? |
|---|---|---|---|
| `seq1[i] != seq2[i]` | "do they differ **at this position**?" | **yes** | ✗ |
| `x not in seq2` | "is this value **absent from seq2**?" | no | ✓ |

The membership operator belongs to dictionaries in [[08 Dictionaries, tuples and strings]] (00:08:03–00:09:05), but it works identically on lists.

---

## Part 2 — Which loop shape?

This is the decision the whole exercise turns on. From the rule table (see [[14 Codio - Even positions]]):

| the loop does | shape |
|---|---|
| reads each element — compare, print, membership test, append | **values** — `for x in seq1` |
| needs the position — even/odd, compare to neighbour, write back | **positions** — `for i in range(len(seq1))` |

Here you **read** each element of `seq1` and **append** survivors to a *different* list. You never write back into `seq1`. So: values. No index, no `range`.

The conversion loops are the opposite case — they overwrite each slot in place, so those **do** need positions:

```python
for i in range(len(seq1)):
    seq1[i] = int(seq1[i])
```

Same file, two different loop shapes, for two different reasons. That is the lesson.

---

## Part 3 — Conversion must come before sorting

This is the trap the hint walks you into. `split()` gives strings, and strings sort character by character:

| sort of | result | right? |
|---|---|---|
| strings `['20','4','45']` | `20 4 45` | ✗ |
| numbers `[20, 4, 45]` | `4 20 45` | ✓ |

Reason: `'20' < '4'` is `True`, because `'2'` comes before `'4'`. A computer comparing text never notices that `20` is the larger number.

So the order of operations is fixed:

1. read both lines, `split()` both
2. **convert** both to numbers
3. filter with `not in`
4. **then** `sort()`

Sorting at step 2 instead, or before converting, bakes in the wrong order and no later step repairs it.

---

## Part 4 — `sort()` is a method, and it returns `None`

Two facts from [[06 Objects, methods and mutation]] (00:03:17–00:05:08 on function vs method, 00:07:20–00:10:30 on mutating methods):

**It is a method, not a function.**

| form | correct? | why |
|---|---|---|
| `seq1.sort()` | ✓ | `sort` belongs to the list |
| `sort(seq1)` | ✗ `NameError: name 'sort' is not defined` | there is no builtin `sort` |
| `len(seq1)` | ✓ | `len` is a **function** — not tied to one object, so the object is the argument |

**It mutates, and returns `None`.** Same as `append`:

```python
x = seq1.sort()     # x is None; seq1 itself is now sorted
```

That is the identical trap the lecture demonstrated with `bigger_list = my_list.append(...)` → `None`.

---

## Part 5 — The solution

```python
num = input()
num2 = input()

seq1 = num.split()
seq2 = num2.split()

for i in range(len(seq1)):
    seq1[i] = int(seq1[i])
for j in range(len(seq2)):
    seq2[j] = int(seq2[j])

new_seq = []
for x in seq1:
    if x not in seq2:
        new_seq.append(x)

new_seq.sort()
for x in new_seq:
    print(x, end=" ")
```

| Step | Lines | Shape | Why |
|---|---|---|---|
| read | `input()` twice | — | **two lines**, so two calls. A bare `input()` throws a line away |
| split | `.split()` × 2 | — | each line becomes a list of number-strings |
| convert | both `range(len(...))` loops | **positions** | writes back into each slot |
| filter | `for x in seq1:` + `not in` | **values** | reads only, appends elsewhere |
| order | `new_seq.sort()` | — | last, after filtering |
| print | `for x in new_seq: print(x, end=" ")` | **values** | one line, no brackets |

---

## Part 6 — The mistakes we hit (all reproduced)

| # | What was written | What happened | The fix |
|---|---|---|---|
| 1 | `num2 = (input)` | `AttributeError: 'function' object has no attribute 'split'` | `num2 = input()` — brackets **call** it |
| 2 | nested `j` loop inside the `i` loop | worked, but `seq2` was converted **20×** for 4 elements | sequential loops at the same indentation |
| 3 | `seq1.sort()` before converting | `20 4 45` — wrong order | sort **after** conversion and filtering |
| 4 | `seq2.sort()` | pointless — nothing reads `seq2` in order | delete it |
| 5 | `for i in range(len(seq1)):` for filtering | wrong shape — nothing is written back | `for x in seq1:` |
| 6 | `new_seq = [i]` | stored the **index**, and `=` wiped the list each pass → `[3]` | `new_seq.append(x)` |
| 7 | `int(seq1)` | `TypeError: int() argument must be a string … not 'list'` | convert one element at a time |
| 8 | `if seq1[i] = int(seq1[i]):` | `SyntaxError: cannot assign to subscript here` | no `if` needed — the conversion is unconditional |

### Why `new_seq = [i]` destroys the answer
`=` **rebinds** the name; `append` **grows** the list. Each time round the loop, `new_seq = [i]` throws away everything collected so far and starts again from a one-item list. Run it and you get exactly one value — the last match.

---

## Part 7 — Tested

| seq1 | seq2 | output |
|---|---|---|
| `20 4 45 6 10` | `9 10 6 3` | `4 20 45` ✓ |
| `5 3 1` | `1 5` | `3` |
| `1 2 3` | `1 2 3` | (blank line — nothing survives) |

The third case prints nothing at all, which is correct: this problem never asks for `NONE`. Compare [[15 Codio - Neighbours of same sign]], which **does** need a `NONE` branch.

---

> [!warning] Common slips
> - `num2 = (input)` — storing the function instead of calling it.
> - `int()` on a whole list instead of one element.
> - `sort(seq1)` instead of `seq1.sort()`.
> - `x = seq1.sort()` — `sort` returns `None`.
> - Sorting **before** converting — `'20'` beats `'4'`.
> - Positional comparison (`seq1[i] != seq2[i]`) instead of membership.
> - `range(len(...))` for a read-only loop.
> - `new_seq = [x]` (wipes the list) instead of `new_seq.append(x)`.
> - Nesting two independent loops, so one runs many times for no reason.
> - Sorting `seq2`, which nothing reads in order.

---

## Practice

**1.** Why does `int(seq1[i]) != int(seq2[i])` crash here, and why doesn't `x not in seq2`?
> [!success]- Answer
> Positional comparison needs an element at index `i` in **both** lists, so with lengths 5 and 4 the last pass has no partner (`IndexError`). `not in` asks whether the value appears **anywhere** in `seq2`, so lengths are irrelevant.

**2.** What does `'20' < '4'` give, and what does that tell you about sorting before converting?
> [!success]- Answer
> `True` — `'2'` comes before `'4'` character by character. So the order becomes `20 4 45` instead of `4 20 45`. Conversion must happen first.

**3.** Which loop shape for the conversion loops, and which for the filter? Say why for each.
> [!success]- Answer
> Conversion: **positions** (`range(len(...))`), because it writes back into each slot. Filter: **values** (`for x in seq1`), because it only reads and appends elsewhere.

**4.** What does `seq1.sort()` return, and what does that break?
> [!success]- Answer
> `None`. So `x = seq1.sort()` stores `None` and the list is sorted but unreachable through `x`. Call it on its own line.

**5.** Name the three things wrong with `new_seq = [i]`.
> [!success]- Answer
> (a) `[i]` is a list holding the **index**, not the element; (b) `=` **replaces** the whole list each pass instead of adding, so only the last match survives; (c) the method that adds one element is `append`.

**6.** Why is nesting the two conversion loops wrong even though the output is right?
> [!success]- Answer
> They are independent — converting `seq2` doesn't depend on which element of `seq1` you're on. Nesting converts `seq2` once per element of `seq1` (20 writes for 4 elements) with no benefit.

**7.** What does `seq2.sort()` change in the final answer?
> [!success]- Answer
> Nothing. `seq2` is only ever searched with `not in`, and membership doesn't care about order. It's wasted work.

**8.** Why must `sort()` come after the filtering loop rather than before?
> [!success]- Answer
> Sorting `seq1` early sorts the **whole** first sequence, but the answer contains only the survivors. Sorting the survivors afterwards is what gives the ascending output.

**9.** What would `print(new_seq)` output, and why is it wrong?
> [!success]- Answer
> `[4, 20, 45]` — brackets and commas. The problem wants `4 20 45`, so print the elements with `for x in new_seq: print(x, end=" ")`.

**10.** For `seq1 = 5 3 1` and `seq2 = 1 5`, trace the filter loop.
> [!success]- Answer
> `5 not in [1,5]` → False; `3 not in [1,5]` → True, append `3`; `1 not in [1,5]` → False. `new_seq = [3]`, printed as `3`.

**11.** What if the input lines are empty? What does the program do?
> [!success]- Answer
> `split()` on `''` gives `[]`, the conversion loop runs zero times, the filter collects nothing, and nothing prints. No crash — though a trailing blank line is the visible result.

**12.** Rewrite the filter without `append`.
> [!success]- Answer
> As a sketch: start `new_seq = []` and use `new_seq = new_seq + [x]` inside the `if`. It works, but it builds a whole new list every match — `append` is the tool for this job.

---

## Next
- Back to [[Principles of Programming/00 Progress]].
- The values-vs-positions rule is first introduced in [[14 Codio - Even positions]]; the sorting trap reappears wherever `split()` meets `sort()`.
