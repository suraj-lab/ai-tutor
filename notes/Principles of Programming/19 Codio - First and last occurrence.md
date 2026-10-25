---
topic: Principles of Programming (BUCI063H7), Topic 3 Codio problem, First and last occurrence (strings, indexing, sentinels)
lecture: "Dictionaries, tuples and strings (08), Lists and sets (07)"
---
# Codio: First and last occurrence

> [!question] The question
> The first line of input contains a string (that may or may not contain a letter of interest). The second line of input contains the letter of interest. Print the position (index) of the first and last appearance of the letter in the string. If the letter occurs only once, print only once its position. If the letter does not occur, print -1.

| Input | Output |
|---|---|
| `fearful`<br>`f` | `0 4` |

**Runnable file:** `~/Projects/ai-tutor/codio-solutions/19_first_last_occurrence.py`

> [!tip] The one idea
> `first` is written **only while it is still `-1`**, so it keeps the earliest match. `last` is written on **every** match, so it ends on the final one. One pass, no second loop — and `first == last` at the end means the letter appeared exactly once.

*Built from [[08 Dictionaries, tuples and strings]] and [[07 Lists and sets]]. All code run in Python.*

---

## Part 1 — Strings are collections

Lecture 3.3 (00:23:39–00:24:09) treats a string as a collection — indexable and iterable, like a list but immutable.

| | value |
|---|---|
| `s` | `'fearful'` |
| `s[0]` | `'f'` |
| `len(s)` | `7` |
| `s[4]` | `'f'` |

So no `split()` here: the answer is about **characters**, and `split()` would break the word into a one-item list.

---

## Part 2 — The code

```python
s = input()
letter = input()

first = -1
last = -1

for i in range(len(s)):
    if s[i] == letter:
        if first == -1:
            first = i
        last = i

if first == -1:
    print(-1)
elif first == last:
    print(first)
else:
    print(first, last)
```

| Line | Why |
|---|---|
| `s = input()` | the whole first line, as one string |
| `letter = input()` | also a string, length 1 — no conversion needed |
| `first = -1`, `last = -1` | sentinel. Safe because real indexes start at 0 |
| `for i in range(len(s)):` | **positions** loop — the answer is an index, and a values loop gives the character but not where it was |
| `if s[i] == letter:` | one character at a time |
| `if first == -1: first = i` | records the earliest match, then never again |
| `last = i` | overwritten every match, so it holds the final one |
| `if first == -1` | nothing found → `-1` |
| `elif first == last` | one occurrence set both variables to the same index |
| `else` | two different indexes → print both |

### Why the branch order matters
`first == -1` must be tested **first**. If nothing was found, `last` is also `-1`, and the later branches would print nonsense instead of `-1`.

---

## Part 3 — Tested

| Input | Output | case |
|---|---|---|
| `fearful` / `f` | `0 4` | the example |
| `fearful` / `e` | `1` | appears once |
| `fearful` / `z` | `-1` | never appears |
| `banana` / `a` | `1 5` | three times |
| `banana` / `n` | `2 4` | twice |
| `aaa` / `a` | `0 2` | every character matches |
| `a` / `a` | `0` | single-character string |
| (empty) / `a` | `-1` | empty line |

---

> [!warning] Common slips
> - Testing `s` instead of `s[i]` — comparing the whole word with one letter.
> - Overwriting `first` unconditionally, so `first == last` at the end and the first position is lost.
> - Creating `first`/`last` **inside** the loop, so they reset every pass.
> - Testing `first == last` before `first == -1`.
> - Using a values loop (`for ch in s`) and then having no index to print.

---

## Practice

**1.** Why is there no `split()` in this solution?
> [!success]- Answer
> The question is about **characters**, not separate words. `split()` would produce the single-item list `['fearful']` and you could no longer index individual letters.

**2.** What are `first` and `last` after the loop for `fearful` / `f`?
> [!success]- Answer
> `first = 0`, `last = 4`. At index 0 the `if first == -1` branch fires; at index 4 only `last` is updated.

**3.** For `fearful` / `e`, what are `first` and `last`, and what prints?
> [!success]- Answer
> Both are `1`, so it prints `1` once — exactly what a single occurrence requires.

**4.** What breaks if you remove the inner `if first == -1` and write `first = i` every time?
> [!success]- Answer
> `first` ends equal to `last`, so the `elif` branch always fires and you print a single number even when the letter appears several times.

**5.** Why must `first == -1` be the first test?
> [!success]- Answer
> Because when nothing is found, both variables stay `-1`. Testing `first == last` first would match, and print `-1` as if it were an index.

**6.** What does `s[i]` mean, and what would `i` alone give?
> [!success]- Answer
> `s[i]` is the **character** at position `i`. `i` on its own is the position number — comparing it with a letter is always `False`.

---

## Next
- Back to [[Principles of Programming/00 Progress]].
