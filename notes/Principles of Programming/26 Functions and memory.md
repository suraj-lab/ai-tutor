---
topic: Principles of Programming (BUCI063H7), Topic 4.3, Functions and memory (call by value vs call by reference)
lecture: "Functions and memory (topic 4, lecture 3) — 11:25. Transcript: `lectures/BUCI063H7/Functions and memory_default.txt`"
---
# Functions and memory

**The question:** a function changes its parameter `n` — does the caller's variable change?

**The answer:** it depends on the type, and the mechanism is exactly the aliasing from [[25 Aliasing, copy and deep copy]]. When you call a function, the **stack contents of the argument are copied into the parameter**. For a simple type that copies the **value**; for a complex type it copies the **reference** — so the function can reach the caller's list and change it.

> [!tip] The one idea
> ```python
> def fun(n):   # a new n is created on the stack, copied from the caller's a
> ```
> **"The stack content of `a` is copied to the stack content of `n`."** (00:08:22–00:08:32)
>
> - simple type → the stack content *is* the value → the function works on its **own copy** → caller unchanged
> - complex type → the stack content *is a reference* → the function points at the **same data** → caller's data changes

*Lecture quotes are the lecturer's, transcribed. Every code example below was run in Python.*

---

## Part 1 — A simple type: nothing happens to the caller

The function (00:01:08–00:01:15):

```python
def reduce_by_1(n):
    n = n - 1
```

No `return`, so it is a **non-fruitful** function — his term, used throughout.

```python
a = 5
reduce_by_1(a)
print(a)
```
```
5
```

He poses it as a three-way question first (00:01:37–00:01:50): is it `4`, is it `5`, or "the string toilet paper"? Then walks the visualiser (00:02:30–00:04:03):

| step | what happens |
|---|---|
| `def reduce_by_1(n)` | the function is defined; code inside is **skipped** |
| `a = 5` | `a → 5` in the global frame (the stack) |
| `reduce_by_1(a)` | a **new** `n` is created, holding a **copy** of `5` |
| `n = n - 1` | that copy becomes `4`; `a` is untouched |
| return from the function | the frame **disappears** — `n` is out of scope |
| `print(a)` | `5` |

Two things he names along the way:

- **scope** (00:02:06–00:02:24): `n` exists only while the function runs; `a` has global scope.
- **frames** (00:02:46–00:02:51): the visualiser's "global frame" is the stack — same mapping as [[24 Data types and memory]].

> "n is no longer in scope, we haven't changed the value of a, so when we print out a it's still going to be 5." (00:03:56–00:04:03)

---

## Part 2 — A complex type: the caller's data changes

Same name, same non-fruitful shape, but the parameter is now a list (00:04:16–00:04:37):

```python
def reduce_by_1(lst):
    for i in range(len(lst)):
        lst[i] = lst[i] - 1
```

```python
a = [5, 20]
reduce_by_1(a)
print(a)
```
```
[4, 19]
```

Why the difference (00:06:06–00:06:20): `a` holds a **reference** to a list on the heap. Passing `a` copies that *reference* into `lst`. So `lst` and `a` point at the same list, and `lst[i] = ...` writes into the caller's data.

He is explicit that this is the same mechanism as aliasing (00:06:20–00:06:30):

> "it's actually no different than what was happening in aliasing when we're doing assignment and reassignment of the heavyweight or complex data types such as lists"

and states the consequence (00:07:05–00:07:19):

> "because that is pointing to the heap we've actually modified the version of the list on the heap… this is very different from when we were handling the simple data types just now"

---

## Part 3 — The general rule

> "for any variable a a new variable n is created on the stack. The stack content of a is copied to the stack content of n." (00:08:03–00:08:32)

That single sentence covers both lectures' worth of behaviour:

| argument type | what gets copied | function can change caller's data? |
|---|---|---|
| int, float, bool, string | the **value** | ✗ no |
| list, dict, set | the **reference** | ✓ yes, by mutating it |

---

## Part 4 — The two names for the mechanisms

> "for the simple data types the mechanism is called passing arguments by value and … for the heavyweight or complex data types like lists and sets this is called call by reference" (00:08:48–00:09:11)

| mechanism | Python types | meaning |
|---|---|---|
| **call by value** | int, float, bool, **string** | the function gets its own copy |
| **call by reference** | list, set, dict | the function gets a reference to the caller's data |

He notes the principles carry into C++ and Java, though *which* types fall in *which* camp varies by language (00:09:11–00:09:24).

> [!warning] Strings are the exception people forget
> 00:09:44–00:10:00: *"it's easy to get confused with strings because sometimes we consider those a simple data type and sometimes we consider those a complex or collection data type. **For the purpose of calling functions a string [is] passed by value in Python.**"*
>
> ```python
> def shout(s):
>     s = s.upper()
> a = "hello"
> shout(a)
> print(a)          # hello   — unchanged, verified
> ```

---

## Part 5 — Returning values works the same way

The examples used non-fruitful functions, but the rule is not about parameters (00:10:03–00:10:37):

> "the examples we've given have been non-fruitful functions but the principle also applies to returning variables from fruitful functions… if it's a lighter data type then the value of r is copied… if it's a heavier data type then it's a reference"

```python
def f_int(n):
    n = n - 1
    return n

a = 5
b = f_int(a)
b = 99
print(a, b)        # 5 99   — value copied, verified
```

```python
def f_list(lst):
    return lst

a = [1, 2]
c = f_list(a)
c.append(3)
print(a)           # [1, 2, 3]   — reference returned, verified
```

That second one is the practical sting: the function hands back the **same list**, not a copy, so mutating the result mutates the original.

---

## Part 6 — Putting topic 4 together

| you write | simple type | complex type |
|---|---|---|
| `C = B` | value copied | **alias** — reference copied |
| `C = B[:]` / `copy.copy(B)` | n/a | shallow copy |
| `copy.deepcopy(B)` | n/a | full independent copy |
| `fun(a)` | works on a copy | can mutate your data |
| `return r` | value returned | reference returned |

The one mechanism behind all five rows: **the stack box is copied; what the box contains depends on the type.**

---

> [!warning] Common slips
> - Expecting a function to modify an int or a string argument. It cannot — it has a copy.
> - Expecting a function *not* to modify a list argument when it does `lst[i] = ...` or `lst.append(...)`.
> - Forgetting a string counts as simple here even though it is a collection.
> - Assuming `return` gives you a fresh object. For a list it gives you the same one.
> - Thinking the mechanism is Python-specific — he says the *principle* is general, the *classification* is Python's (00:09:11–00:09:24).

---

## Practice

**1.** What does this print, and why?
> ```python
> def f(n):
>     n = n - 1
> a = 5
> f(a)
> print(a)
> ```
> [!success]- Answer
> `5`. `n` is a new stack variable holding a **copy** of the value `5`; changing it cannot touch `a`. Verified.

**2.** And this?
> ```python
> def f(lst):
>     for i in range(len(lst)):
>         lst[i] = lst[i] - 1
> a = [5, 20]
> f(a)
> print(a)
> ```
> [!success]- Answer
> `[4, 19]`. The reference was copied, so `lst` points at the caller's list and the item assignments change it. Verified.

**3.** Complete the rule: a new `n` is created on the stack, and ______.
> [!success]- Answer
> The **stack content of `a` is copied to the stack content of `n`** — the value for a simple type, the reference for a complex one (00:08:22–00:08:32).

**4.** What are the two mechanisms called, and which Python types use which?
> [!success]- Answer
> **Call by value** for int, float, bool and string; **call by reference** for lists, sets and dictionaries (00:08:48–00:09:44).

**5.** A string is a collection, so does a function receive it by reference?
> [!success]- Answer
> No. For function calls a string is passed **by value** in Python (00:09:50–00:10:00). Verified: `s.upper()` inside the function leaves the caller's string unchanged.

**6.** What is a "non-fruitful" function?
> [!success]- Answer
> One with no `return` — it produces no value. Both of the lecture's `reduce_by_1` examples are non-fruitful.

**7.** Why does `f(a)` create a *new* variable `n` rather than reusing `a`?
> [!success]- Answer
> Because `a` is global and `n` is local to the function — different scope, different stack frame. The frame disappears when the function returns.

**8.** What does this print?
> ```python
> def f(lst):
>     return lst
> a = [1, 2]
> c = f(a)
> c.append(3)
> print(a)
> ```
> [!success]- Answer
> `[1, 2, 3]`. A complex type returned from a function is the same object, so mutating `c` mutates `a`. Verified.

**9.** And what would print if line 4 were `return lst[:]` instead?
> [!success]- Answer
> `[1, 2]` — `lst[:]` returns a **copy**, so `c` is independent of `a`. This is the standard way to hand back data without sharing it.

**10.** You want a function to *count* the elements of a list without changing it. Is that safe by default?
> [!success]- Answer
> Yes, as long as the body only **reads** — e.g. `len(lst)` or a loop that compares. The danger is only in mutation (`lst[i] = ...`, `append`, `sort`), which writes through the shared reference.

**11.** A parameter holding a list is reassigned inside the function: `lst = ["new"]`. Does the caller's list change?
> [!success]- Answer
> No. That is **rebinding** the local name, not mutating the shared list — it points `lst` at a different object and leaves the caller's list alone. Verified: caller's list stayed `['orig']`.

**12.** Why does the lecturer say this topic matters for real code?
> [!success]- Answer
> Because these are the bugs beginners hit most: unused aliasing and accidental mutation produce wrong answers with **no error message** (00:01:09–00:01:23, 00:00:14–00:00:47).

---

## Next
- Back to [[Principles of Programming/00 Progress]].
- [[24 Data types and memory]] — the stack/heap basis.
- [[25 Aliasing, copy and deep copy]] — the same rule at the `=` sign.
- Next: the topic 4 Codio problems (memory visualiser demos).
