---
topic: Principles of Programming (BUCI063H7), 05 Functions, worksheet
lecture: "~/ai-tutor/lectures/BUCI063H7/Functions_default.txt"
---
# Worksheet: functions and `return`
Keep this note open beside the chat. Fill in the `?` cells yourself. Method: [[05 Functions]].

## Where `return` placement comes from (read this first)
- The 05 recording says only: `return` is optional and "doesn't have to be the last line of code by the way, but it normally is" (00:02:12–00:02:35).
- **The recording skips `return` inside a loop.** It never shows `return False` in a loop with `return True` after it.
- That pattern comes from our Codio session in [[10 Codio - cross_check]] (Part 1, mistake 3). It is not from a lecture.

So the plan is: first the lecture's own trace of `return` (Part A), then the loop version using the `cross_check` note as the source (Part B), if you agree.

## Part A: the paper item (lecture, 00:04:29–00:14:01)
```python
def next_number(n):
    k = n + 1
    return k
a = 10
c = next_number(a)
print(c)
```
The `def` only creates the function. The body runs at the call `c = next_number(a)`.

### Step 1: the order the lines run (00:06:31–00:07:13)
| Order | Line | What happens |
|---|---|---|
| 1 | `def next_number(n):` | Creates the function. The body does not run yet. |
| 2 | `a = 10` | Box `a` with `10` inside, on the stack. Ints sit in the box; the heap is for lists and dicts (Data types and memory, 00:07:44–00:08:44). |
| 3 | `c = next_number(a)` | Call: new frame. `n` is a separate box holding `10`, not the same box as `a` (00:11:39–00:12:01). |
| 4 | `k = n + 1` | `k` is `11`, a new box in the `next_number` frame (00:12:14–00:12:32). |
| 5 | `return k` | Hands `11` back to the caller. The frame is then gone: `n` and `k` both no longer exist (00:13:03–00:13:41). |
| 6 | `print(c)` | `c` holds the returned `11`; prints `11`. `a` and `c` exist, `n` and `k` do not. |

### Step 2: the boxes while the call runs (Python Tutor layout, 00:09:55–00:13:41)
```
GLOBAL FRAME                    FRAME next_number (during the call)
  next_number -> (function)       n -> [ 10 ]
  a -> [ 10 ]                     k -> [ 11 ]
  c -> [ 11 ] (after the call)    return value: 11
```
After the call, neither `n` nor `k` exists: the frame is gone. Part A done.

## Part B: `return` in a loop (source: [[10 Codio - cross_check]] Part 1, not the lecture)
**Task:** `b1`, `b2` are phone books (name to number). Return `False` if a name in **both** has different numbers, otherwise `True`.
```python
def cross_check(b1, b2):
    for name1 in b1:
        if name1 in b2:
            if b1[name1] != b2[name1]:
                return False
    return True
```
Test: `cross_check({"john": 12345, "jim": 1}, {"john": 12345, "jim": 2})`. Expected answer: `False`.

### Step 1: trace the loop (one row per pass)
| Pass | `name1` | In `b2`? | Numbers equal? | What runs |
|---|---|---|---|---|
| 1 | `john` | yes | yes (12345 and 12345) | Test `!=` is false, so `return False` is skipped. The loop goes on to the next name; `return True` is not reached. |
| 2 | `jim` | yes | no (1 and 2) | `!=` is true, so `return False` runs. The function ends here with `False`; `return True` is never reached. |

### Step 2: move `return True` inside the loop
If `return True` is indented under the `for`, what does the same test return, and on which pass? Pass 1 returns `True` and the function ends, so pass 2 never runs. Result `True`, which is wrong (expected `False`).


Correct, and Part A is done. `a` and `c` exist, `n` and `k` are gone, and `print(c)` shows `11`. The worksheet is filled in.

**Part B: `return` in a loop.** This is from our `cross_check` session, not a lecture (the recording skips it). Source: [[10 Codio - cross_check]], Part 1.

The idea: as soon as a `return` runs, the function ends. No more passes of the loop happen. That is why `return False` can sit inside the loop and `return True` has to sit after it.

**The paper item:**

```python
def cross_check(b1, b2):
    for name1 in b1:
        if name1 in b2:
            if b1[name1] != b2[name1]:
                return False
    return True
```

Test: `b1 = {"john": 12345, "jim": 1}`, `b2 = {"john": 12345, "jim": 2}`. The answer should be `False`.

**Step 1, pass 1.** `name1` is `"john"`. Is `"john"` in `b2`? Are the numbers equal? What runs next?

---
---


Right on both: `"john"` is in `b2`, and 12345 equals 12345. I've filled those two cells.

The last cell on pass 1 is still open. The innermost test is `b1[name1] != b2[name1]`, which is `12345 != 12345`.

```python
def cross_check(b1, b2):
    for name1 in b1:
        if name1 in b2:
            if b1[name1] != b2[name1]:     # <- the test
                return False
    return True
```

Is that test true or false? Does `return False` run on this pass? After pass 1, what does Python do next?

---
---


**Pass 2.** `name1` is `"jim"`, with `b1 = {"john": 12345, "jim": 1}` and `b2 = {"john": 12345, "jim": 2}`.

Is `"jim"` in `b2`? Is `1 != 2` true or false? Does `return False` run, and what does the function give back?

---
---


Right: `"jim"` is in `b2` and `1` and `2` differ, so `1 != 2` is **true**. I've filled those cells.

```python
def cross_check(b1, b2):
    for name1 in b1:
        if name1 in b2:
            if b1[name1] != b2[name1]:     # true on pass 2
                return False               # <- ?
    return True
```

Does `return False` run now? What does the function give back, and does Python ever reach `return True`?

---
---


Correct. `return False` runs on pass 2, the function ends there with `False`, and `return True` is never reached. The trace table is complete.

**Step 2.** Move `return True` **inside** the loop, indented under the `for`:

```python
def cross_check(b1, b2):
    for name1 in b1:
        if name1 in b2:
            if b1[name1] != b2[name1]:
                return False
        return True              # <- moved: now inside the for
```

Run the same test (`john` matches, `jim` differs). On which pass does the function return, and what does it return? Is that the right answer?

---
---


Not quite. A function can return only **once**. The first `return` that runs ends the function, so the loop stops on the spot.

```python
def cross_check(b1, b2):
    for name1 in b1:
        if name1 in b2:
            if b1[name1] != b2[name1]:
                return False
        return True              # pass 1 reaches this and the function ends
```

- Pass 1 (`john`): the `!=` test is false, so `return False` is skipped. Then `return True` runs, and the function ends with `True`.
- Pass 2 (`jim`) never happens.

So the function gives back `True`, but the correct answer for this test is `False`. That's the bug. I've written this into the worksheet.

**Check:** the `return True` is inside the loop, so it runs on the first name no matter what. In your own words, what does `return True` need to know before it's safe to run? Hint: how many names must have been checked?

---
---

> [!tip] The rule
> `return False` inside the loop: one mismatch answers the question. `return True` after the loop: only a loop that ran out of names with no mismatch proves it. (Source: [[10 Codio - cross_check]], not the lecture.)

### Step 3: a fresh case (the original code, `return True` after the loop)
`cross_check({"jim": 54321}, {"mary": 56789})`. No name is in both books. What does it return, and which line gives that answer? `"jim"` is not in `b2`, so `if name1 in b2:` is false and the whole body is skipped. The loop runs out of names, so `return True` (after the loop) gives `True`. `return False` never runs. The task says nothing mismatched, so `True` is right ([[10 Codio - cross_check]] mistake 4).


**Step 3, a fresh case.** This is the correct version, with `return True` after the loop:

```python
def cross_check(b1, b2):
    for name1 in b1:
        if name1 in b2:
            if b1[name1] != b2[name1]:
                return False
    return True
```

Test: `b1 = {"jim": 54321}` and `b2 = {"mary": 56789}`.

Is `"jim"` in `b2`? Which `return` ends the function, and what does it give back?

---
---


`"jim"` is not in `b2` is correct. The `return False` part is not, so look at what that "not in" does:

```python
def cross_check(b1, b2):
    for name1 in b1:
        if name1 in b2:                    # False for "jim", so everything below is skipped
            if b1[name1] != b2[name1]:
                return False
    return True
```

`return False` sits two levels down, under both `if` lines. Since `"jim" in b2` is false, Python never gets to it. The body is skipped, the loop has no more names, and the function reaches `return True` after the loop.

The result is `True`, which is the right answer: no shared name means nothing mismatched. I've written this into the worksheet.

**Check.** `return False` is only reached when the `if name1 in b2:` test is true **and** the `!=` test is true. Test it on this one: `b1 = {"jim": 54321}` and `b2 = {"jim": 99999}`. What does the function return, and which line gives that answer?

---
---

### Step 4: `{"jim": 54321}` and `{"jim": 99999}`
`"jim"` is in both and the numbers differ, so `return False` runs: `False`. Got it right.
