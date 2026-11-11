---
topic: Principles of Programming (BUCI063H7), 26 Functions and memory, worksheet
lecture: "Functions and memory (topic 4, lecture 3), 00:08:22 for the rule. Transcript: `lectures/BUCI063H7/Functions and memory_default.txt`"
---
# Worksheet: functions and memory

Keep this note open beside the chat. Fill in the `?` cells yourself. Method: [[26 Functions and memory]].

## Program A (stays here, no scrolling)

```python
def reduce_by_1(n):
    n = n - 1

a = 5
reduce_by_1(a)
print(a)
```

## Step 1: predict the output
`print(a)` shows: ?

## Step 2: trace it line by line
A new `n` is created when the function is called. It exists only while the function runs.

| Line                | `a`  | `n` |
| ------------------- | ---- | --- |
| `a = 5`             | 5    | (none) |
| `reduce_by_1(a)` is called | ? | ? |
| `n = n - 1`         | ?    | ? |
| the function returns | ?   | (gone) |

## Step 3: run it
Run it in Python. The output is: ?

> [!success]- Answer (open after Step 3)
> `5`. The call copies the value 5 into a new `n`. `n - 1` changes only that copy, and `n` disappears when the function returns. `a` was never touched. An int is passed by value.

## Program B (stays here)

```python
def reduce_by_1(lst):
    for i in range(len(lst)):
        lst[i] = lst[i] - 1

a = [5, 20]
reduce_by_1(a)
print(a)
```

## Step 4: predict, then say why
`print(a)` shows: ?

Why is it different from Program A? Your answer in one sentence: ?

> [!success]- Answer (open after the prediction)
> `[4, 19]`. The call copies the **reference** to the list into `lst`. `lst` and `a` point at the same list, so `lst[i] = ...` writes into the caller's list. A list is passed by reference.

## Step 5: rebinding or mutating?
Program C changes the name instead of the items:

```python
def replace(lst):
    lst = ["new"]

a = ["orig"]
replace(a)
print(a)
```

Predict: ?

> [!success]- Answer (open after the prediction)
> `['orig']`. `lst = ["new"]` points the local name `lst` at a new list. It does not change the list `a` points to. Mutation (`lst[i] = ...`, `append`) changes the shared list. Rebinding (`lst = ...`) only changes the name.
>
> Picture:
> ```
> a = ["orig"]       a → list X ["orig"]
> replace(a)         a → list X,  lst → list X
> lst = ["new"]      lst → list Y ["new"]     a → list X still
> ```
> After `lst = ["new"]`, `a` still points to list X, which still holds `"orig"`.

## Step 6: the return path
Program D:

```python
def f(lst):
    return lst

a = [1, 2]
c = f(a)
c.append(3)
print(a)
```

Predict: ?

> [!success]- Answer (open after the prediction)
> `[1, 2, 3]`. `return lst` hands back the same list, not a copy. `c` and `a` name one list. To return an independent copy, use `return lst[:]`.

## Check your rule
A new variable is created on the stack when you call a function, and the stack content of the argument is copied into it. For a list, what is copied: the value or the reference? ?

> [!success]- Answer (open after the check)
> The reference. That is why Program B changed the caller's list and Program C did not.


Today's worksheet is linked: in Obsidian, open **Learning → Principles of Programming → Worksheet 26 functions and memory**. Step 1 is a prediction, and I'll wait for your answer before going further.

Here is the program:

```python
def reduce_by_1(n):
    n = n - 1

a = 5
reduce_by_1(a)
print(a)
```

Before running it, what does `print(a)` show: `4` or `5`?

---
---


Yes, `5`. Now the reason. When `reduce_by_1(a)` is called, a new name `n` is created. What value does `n` hold at the start of the call: the number 5 itself, or a link back to `a`?

---
---


That's fine, and it's a sign to switch format. Here's the same thing as a picture. Each name is a box, and the arrow shows what the box holds.

```
a = 5                       a → [ 5 ]
reduce_by_1(a) is called    a → [ 5 ]     n → [ 5 ]   new box, filled with a COPY of 5
n = n - 1                   a → [ 5 ]     n → [ 4 ]   only n's box changed
function returns            a → [ 5 ]                 n's box is thrown away
```

The table in step 2 of the worksheet has the same rows. Look at the `n = n - 1` row. After that line, what number is in `a`'s box?

---
---


Yes, `5`. Only `n`'s box changed, so `a` stays 5.

Your first answer was "not sure", so let me check the core idea again. At the start of the call, what does `n`'s box hold: the number 5 (a copy), or a link to `a`'s box?

---
---


Correct: a copy of 5. That's why changing `n` can't reach `a`.

Next is Program B, a list instead of a number:

```python
def reduce_by_1(lst):
    for i in range(len(lst)):
        lst[i] = lst[i] - 1

a = [5, 20]
reduce_by_1(a)
print(a)
```

What does `print(a)` show?

---
---


Yes, `[4, 19]`. Python prints a list with square brackets.

Now the contrast with the number. At the start of the call, what does `lst`'s box hold: a copy of the whole list, or a link to the same list that `a` points to?

---
---


Correct. For a list, `lst`'s box holds a link to the same list, so `lst[i] = ...` changes the list `a` points to.

Now the last case, where the function gives the name a new list instead of changing the items:

```python
def replace(lst):
    lst = ["new"]

a = ["orig"]
replace(a)
print(a)
```

What does `print(a)` show?

---
---


Not quite. Here's the same picture with the links shown:

```
a = ["orig"]       a → list X ["orig"]
replace(a)         a → list X,  lst → list X
lst = ["new"]      lst → list Y ["new"]     a → list X still
```

The line `lst = ["new"]` makes `lst` point at a new list Y. After that line, which list does `a` point to: X or Y?

---
---


No, it wasn't in the file. I've added it to Worksheet 26 under Step 5, inside the answer box, so it won't give the answer away before you predict.

Your guess was `new`. Here is the question again. After the line `lst = ["new"]`, which list does `a` point to: list X or list Y?

---
---


The diagram is inside the answer box, which is folded until you open it. In Obsidian, click the title line **"Answer (open after the prediction)"** under Step 5 and the box expands. If you're in editing view, switch to reading view first.

Opening the box also shows the answer, so answer the question first: after `lst = ["new"]`, which list does `a` point to, list X or list Y?

---
---


You're right that `lst` now points to list Y. But `a` never moved. It still points to list X. The line `lst = ["new"]` changes only the name `lst`, not the list that `a` holds.

So for the original question: what does `print(a)` show, `['new']` or `['orig']`?

---
---


Yes, `['orig']`. `a` still points to list X, which was never changed.

Last one, the return path:

```python
def f(lst):
    return lst

a = [1, 2]
c = f(a)
c.append(3)
print(a)
```

What does `print(a)` show?

---
---


That's right in substance. Python prints it as `[1, 2, 3]`, with brackets and spaces, not commas alone.

Why? After `c = f(a)`, does `c` point to the same list as `a`, or to a copy?

---
---


Correct. `c` and `a` point to the same list, so the `append` shows up through `a` too.

One more check, on the exception the lecture warned about. A string is a collection, but Python passes it by value in a function call. So what does this print?

```python
def shout(s):
    s = s.upper()

a = "hello"
shout(a)
print(a)
```

---
---


Good session. Function calls are clearer now, and the list-rebinding case is the one to re-check next time.

**Results (topic 26, Functions and memory):**
- **Right first time:** an int argument is passed as a copy, so `a` stays 5. A list argument is passed as a link, so `[4, 19]`. Returning a list gives you the same list, so `[1, 2, 3]`. A string argument behaves like an int, so `hello`.
- **Needed a picture:** `lst = ["new"]` inside a function only moves the name `lst`. The caller's list stays `['orig']`. The first answer was `new`, and the boxes fixed it.
- **Status:** 🟡 in the progress note. I haven't tested it without help yet.

**Saved:**
- Worksheet: **Learning → Principles of Programming → Worksheet 26 functions and memory**. The box diagram is under Step 5, inside the answer callout.
- `00 Progress.md` is updated, including the next items: re-check rebinding unaided, then 05 Functions (❌).
- Committed as `e2cd236` and pushed. I didn't include the uncommitted block at the end of `Worksheet 03 conditions.md`, so it's still unstaged. Tell me if you want it kept or removed.

---
---
