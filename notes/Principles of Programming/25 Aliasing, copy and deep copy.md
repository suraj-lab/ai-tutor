---
topic: Principles of Programming (BUCI063H7), Topic 4.2, Aliasing, copy and deep copy
lecture: "Aliasing, copy and deep copy (topic 4, lecture 2) — 16:37. Transcript: `lectures/BUCI063H7/Aliasing_ copy and deep copy_default_19d61e1c.txt`"
---
# Aliasing, copy and deep copy

**The question:** `C = B` — did that copy the data or not?

**The answer:** it depends on the type. For a **simple** type it copies the value; for a **complex** type it copies the **reference**, so `B` and `C` end up pointing at the same data. To get a real copy you must ask for one — and for nested data you must ask for a **deep** copy.

> [!tip] The one idea
> Assignment never copies a list. `C = B` for a list gives you **two names for one list**. Changing the data through either name changes it for both — because there is only one list.
>
> Three escalating answers, and each one only fixes the level it reaches:
> | what you write | what you get |
> |---|---|
> | `C = B` | **alias** — one object, two names |
> | `C = B[:]` or `copy.copy(B)` | **shallow copy** — new outer container, inner objects still shared |
> | `copy.deepcopy(B)` | **deep copy** — everything independent |

*Lecture quotes are the lecturer's, transcribed. Every code example below was run in Python.*

---

## Part 1 — What aliasing is

> "Aliasing is just reassigning one variable to another, but we need to understand what's happening at the memory level in order to make sure that our programs behave in the way that we want them to." (00:00:51–00:01:04)

He flags up front why this lecture matters (00:00:14–00:00:47):

> "For programmers new to the Python programming language, this is a common source of errors and bugs."

Everything here is [[24 Data types and memory]] applied to the `=` sign.

---

## Part 2 — Simple types: the value is copied

```python
B = 10
C = B
B = 5
print(C)
```
```
10
```

What happens (00:01:21–00:02:45), using the stack from [[24 Data types and memory]]:

| step | stack |
|---|---|
| `B = 10` | `B → 10` |
| `C = B` | `B → 10`, `C → 10` — **a copy of the value** |
| `B = 5` | `B → 5`, `C → 10` |

> "we're going to look at the value in B, which is an integer 10, and it's going to create a copy of this integer 10 and place it into the location on the stack that corresponds to variable C." (00:01:52–00:02:07)

So changing `B` afterwards cannot affect `C`. They are two separate boxes holding two separate values.

---

## Part 3 — Complex types: the reference is copied

```python
B = ["a", "b"]
C = B
B[0] = "x"
print(C)
```
```
['x', 'b']
```

`C` changed, even though you only wrote to `B`. His summary (00:04:37–00:05:00):

> "in the previous example, where B and C were just integers, we had two copies of the integers for B and C, but in this example, now we're using the complex or heavyweight data types, it's actually creating a reference to the same list."

and then (00:05:03–00:05:46):

> "what's counterintuitive is that we've actually changed the element zero for both the lists B and C… because when we reassigned C, it hasn't made a copy of B… it's created a pointer to the same data."

| step | stack | heap |
|---|---|---|
| `B = ["a","b"]` | `B → ●` | `['a','b']` |
| `C = B` | `B → ●`, `C → ●` | `['a','b']` — **one list, two arrows** |
| `B[0] = "x"` | same | `['x','b']` — both names see it |

> [!warning] This is the bug that bites
> Nothing errors. `C` silently changes. He warns at 00:06:54–00:07:05 that you must **decide deliberately** whether this is what you want — it depends on the problem.

---

## Part 4 — Asking for a copy: slicing

> "The first is to use the slicing operator here when we do the assignment." (00:07:28–00:07:48)

```python
B = ["a", "b"]
C = B[:]
B[0] = "x"
print(C)
```
```
['a', 'b']
```

`[:]` means "every element, copied into a new list". A second list is created on the heap (00:08:29–00:08:49), so the two names now point at different data.

---

## Part 5 — Asking for a copy: the `copy` module

> "there's actually an alternative way of achieving the same thing, and that's using a standard library or a module" (00:09:05–00:09:31)

```python
import copy

B = ["a", "b"]
C = copy.copy(B)
B[0] = "x"
print(C)
```
```
['a', 'b']
```

**He recommends this over slicing** (00:10:39–00:11:06):

> "this is achieved exactly the same thing as the previous example, but this is a more generic way of doing this because this will work with any object. Whereas that previous approach really only worked with lists because that particular technique utilised the slicing."

| method | works on | verdict from the lecture |
|---|---|---|
| `C = B[:]` | lists only | fine, but narrow |
| `C = copy.copy(B)` | any object | **preferred** |

> [!note] Modules come later
> He notes at 00:09:16 that *"we'll be covering the concept of modules in a future topic"*. For now, `import copy` at the top and use it.

---

## Part 6 — Nested data: where shallow copies fail

A matrix is a list of lists (00:12:28–00:13:14):

```python
M = [[1, 2], [3, 4]]
```

`M` holds a reference to a list of **three** levels of references — the outer list, and each element pointing to its own inner list.

### Plain assignment copies nothing

```python
M = [[1, 2], [3, 4]]
N = M
M[0][0] = 99
print(N)
```
```
[[99, 2], [3, 4]]
```

He puts it plainly (00:13:23–00:13:47): *"you can see it hasn't copied anything at all. All it's done is create a new variable on the stack called N and it's a reference to the same list of lists."*

### `copy.copy` copies only the outer level

```python
import copy

M = [[1, 2], [3, 4]]
N = copy.copy(M)
M[0][0] = 99      # writing INSIDE a shared inner list
M[1] = [7, 8]     # replacing an outer slot
print("M =", M)
print("N =", N)
```
```
M = [[99, 2], [7, 8]]
N = [[99, 2], [3, 4]]
```

Read those two lines carefully — this one example shows the whole idea:

| change to `M` | appears in `N`? | why |
|---|---|---|
| `M[0][0] = 99` | **yes** (`N[0]` is `[99, 2]`) | the inner list is **shared** |
| `M[1] = [7, 8]` | **no** (`N[1]` is still `[3, 4]`) | the outer list was **copied** |

> "it's created a new element 0, a new element 1 and a new element 2. But each of those elements is still referencing this list here." (00:14:17–00:14:34)
>
> "So it's only copied at the outermost level of the nesting of our data structures." (00:14:35–00:14:41)

---

## Part 7 — Deep copy

```python
import copy

M = [[1, 2], [3, 4]]
N = copy.deepcopy(M)
M[0][0] = 99
print(N)
```
```
[[1, 2], [3, 4]]
```

> "what deep copy does, it actually recurses down through the levels of nesting." (00:15:10–00:15:32)

His warning is as important as the feature (00:15:32–00:16:11):

> "you don't want to be doing that unless you have to, because it's actually very inefficient… Firstly, your utilisation of memory. And secondly, the speed at which your code is going to execute."

And the decision procedure he gives (00:16:00–00:16:11):

> "Do you need a copy of the data? If not, don't create one. If you do need a copy of the data, maybe you only need a copy at the outermost nesting. But if you need a complete copy, use the deep copy."

---

## Part 8 — The three-way summary

| code | copy made? | independent of the original? | cost |
|---|---|---|---|
| `C = B` | none — an alias | ✗ nothing is independent | free |
| `C = B[:]` | outer list only | partly — inner objects shared | cheap |
| `C = copy.copy(B)` | outer container only | partly — inner objects shared | cheap |
| `C = copy.deepcopy(B)` | every level, recursively | ✓ fully | expensive |

> [!warning] Common slips
> - Believing `C = B` copies a list. It copies a reference.
> - Using `copy.copy` on a matrix and expecting independence — the rows are still shared.
> - Using `copy.deepcopy` "to be safe" on big nested structures. The lecture calls it out as inefficient in memory *and* speed.
> - Forgetting `import copy` before `copy.copy(...)`.
> - Using `[:]` on a dictionary. Slicing is a list operation; use `copy.copy` instead.

---

## Practice

**1.** What does this print?
> ```python
> B = 10
> C = B
> B = 5
> print(C)
> ```
> [!success]- Answer
> `10`. For a simple type the value is copied, so `C` keeps its own `10`. Verified.

**2.** What does this print?
> ```python
> B = ["a", "b"]
> C = B
> B[0] = "x"
> print(C)
> ```
> [!success]- Answer
> `['x', 'b']`. `C` is an alias, not a copy — there is only one list. Verified.

**3.** Name two ways to make a real copy of a list, and say which the lecturer prefers.
> [!success]- Answer
> `C = B[:]` (slicing) and `C = copy.copy(B)`. He prefers `copy.copy` because it works for any object, while slicing only works for lists (00:10:39–00:11:06).

**4.** For `M = [[1, 2], [3, 4]]` and `N = copy.copy(M)`, what is `N` after `M[0][0] = 99`?
> [!success]- Answer
> `[[99, 2], [3, 4]]`. The outer list was copied but the inner list is shared, so the `99` is visible through `N` too. Verified.

**5.** Same, but after `M[1] = [7, 8]` instead. What is `N[1]`?
> [!success]- Answer
> Still `[3, 4]`. Replacing an element of the **outer** list only affects the outer list, which was copied. The contrast with question 4 is the whole lesson. Verified.

**6.** What does `copy.deepcopy` do that `copy.copy` does not?
> [!success]- Answer
> It recurses down every level of nesting, so no data structure is shared between the original and the copy (00:15:10–00:15:32).

**7.** Give the lecture's two reasons for avoiding `deepcopy` unless necessary.
> [!success]- Answer
> Memory use and execution speed — both get worse with depth and size (00:15:47–00:15:53).

**8.** You need to modify a matrix in a function without touching the caller's matrix. What must you use?
> [!success]- Answer
> `copy.deepcopy` — `copy.copy` would leave the rows shared, and the caller would see changes inside the rows.

**9.** Why does `C = B` behave *differently* for `10` and for `[1, 2]`?
> [!success]- Answer
> Because of where the data lives. For `10` the value is in the stack box, so copying the box copies the value. For `[1, 2]` the box holds only a reference, so copying the box copies the reference ([[24 Data types and memory]], Part 3).

**10.** Does `C = B[:]` help if `B` is a dict? Why?
> [!success]- Answer
> No — slicing is a list operation; dictionaries are not sliceable. Use `copy.copy(B)`, which is why the lecturer prefers the module approach.

**11.** Two variables share a list. One calls `append`. Does the other see the new element?
> [!success]- Answer
> Yes. `append` mutates the shared list, so both names see it — the same mechanism as question 2, with a method instead of item assignment.

---

## Next
- Back to [[Principles of Programming/00 Progress]].
- **[[26 Functions and memory]]** — the identical rule, but across a function call.
- [[24 Data types and memory]] — where the stack and heap came from.
