---
topic: Principles of Programming (BUCI063H7), Topic 3 synthesis lesson — the collection data types in practice
lecture: "Objects, methods and mutation (06), Lists and sets (07), Dictionaries, tuples and strings (08) — worked through the nine Codio problems 14–22"
---
# Topic 3 lesson — collections in practice

**The question:** given a programming problem and a pile of data, which collection type do you reach for, and which loop shape do you write?

**The answer:** two decisions cover most of it. **What the data needs to do** picks the type; **what the loop does with each element** picks the loop. The other eight rules in this lesson are consequences of those two.

> [!tip] The one idea
> Every collection problem in topic 3 reduces to two questions:
> 1. **What does the data need?** Order? No duplicates? Fixed size? A lookup by name?
> 2. **What does the loop do?** Read each element → values loop. Need its position, or write back → positions loop.
>
> Get those two right and the code falls out. Get either wrong and you get a `KeyError`, an `IndexError`, or a silently wrong answer.

*Built from [[06 Objects, methods and mutation]], [[07 Lists and sets]] and [[08 Dictionaries, tuples and strings]]. Every code example below was run in Python.*

---

## Part 1 — Choosing the type

Lecture definitions, in the lecturer's words:

| Type | Order matters? | Duplicates? | Mutable? | Syntax | Lecture |
|---|---|---|---|---|---|
| **list** | yes | allowed | **yes** | `[1, 2, 3]` | 07, 00:00:23 |
| **set** | **no** | **removed** | yes | `{1, 2, 3}` | 07, 00:26:59 |
| **tuple** | yes | allowed | **no** | `(1, 2, 3)` | 08, 00:13:33 |
| **dictionary** | yes (3.6+) | keys unique | yes | `{'a': 1}` | 08, 00:00:43 |
| **string** | yes | allowed | **no** | `'abc'` | 08, 00:23:39 |

Two traps in that table:

- `{}` is an **empty dictionary**, not an empty set. An empty set needs `set()` (07, 00:24:54–00:25:49; 08, 00:03:37).
- "Immutable" describes the **container**, not its contents. A tuple cannot gain or lose elements, but a list *inside* it can still be changed (08, 00:21:11–00:23:30).

### The decision, in order

| the question you are really asking | the type |
|---|---|
| "what order did they come in?" / "index 2" | **list** |
| "does this value appear at all?" / "how many distinct?" | **set** |
| "these three things always travel together" | **tuple** |
| "look it up by name" | **dictionary** |
| "these are characters, one at a time" | **string** |

---

## Part 2 — The four decisions that solve most problems

### 2.1 Values loop or positions loop?

This caused more errors than anything else in the nine problems.

| what the body does | loop |
|---|---|
| reads the element — compare, print, membership test, append elsewhere | `for x in nums:` |
| needs the position — even/odd, compare with a neighbour, **write back into the slot** | `for i in range(len(nums)):` |

The reason is mechanical, and I ran it:

```python
seq = ['1', '2']
for x in seq:
    x = int(x)
print(seq)              # ['1', '2']   <- unchanged!
for i in range(len(seq)):
    seq[i] = int(seq[i])
print(seq)              # [1, 2]       <- changed
```

`x` is a **copy** of the element. Assigning to it changes nothing in the list. To change the list you must write through `seq[i]`.

Corollary for pairs: if the body uses `i+1`, the range must be `range(len(nums) - 1)`, or the last pass asks for a slot that does not exist (`IndexError`).

### 2.2 String or number?

`split()` **always** returns strings. Most problems never care. Two cases do.

```python
'20' < '4'        # True  — text compares character by character
20 < 4            # False — numbers compare by size

sorted(['20', '4', '45'])   # ['20', '4', '45']  <- wrong order
sorted([20, 4, 45])         # [4, 20, 45]        <- right order
```

So the rule: **convert with `int()` before any comparison that depends on size, and before any `sort()`.** Note `int()` takes **one** value — `int(seq1)` on a list raises `TypeError`, so conversion is a loop over positions.

Problems where no conversion was needed, and why:

| problem | why no `int()` |
|---|---|
| [[14 Codio - Even positions]] | only position is tested, never the value |
| [[16 Codio - Number of distinct elements]] | only `==` and counting |
| [[20 Codio - Number of distinct numbers]] | identical strings group identically |
| [[21 Codio - Number of common numbers]] | set membership on strings is exact |

Problems where it was essential: [[15 Codio - Neighbours of same sign|15]] (sign is a size question), [[17 Codio - Swap min and max|17]] (`'10'` vs `'9'`), [[18 Codio - Two sequences|18]] (the sort).

### 2.3 Mutating or not — and what a method returns

Some methods change the object they are called on; some return a new object. The lecture's test (06, 00:13:04–00:13:22): if **any** method on a type can mutate it, the type is mutable.

The trap is that **mutating methods return `None`**, and I ran both:

```python
lst = ['a']
r = lst.append('b')     # r is None,      lst is ['a', 'b']

lst2 = [3, 1, 2]
r2 = lst2.sort()        # r2 is None,     lst2 is [1, 2, 3]
```

So never write `x = lst.sort()`. Call it on its own line and use `lst`.

Also from 06, 00:03:17–00:05:08: `len(nums)` is a **function** (object passed in), `nums.sort()` is a **method** (called on the object). There is no builtin `sort`.

### 2.4 Membership or position?

| expression | the question | needs equal lengths? |
|---|---|---|
| `seq1[i] != seq2[i]` | "do they differ **at this position**?" | **yes** — else `IndexError` |
| `x not in seq2` | "is this value **anywhere** in seq2?" | no |

"Which numbers are in A but not B" is the second one. Pairing by index is a different question and breaks the moment the two lists have different sizes — which they almost always do.

---

## Part 3 — Sets: the shortcut when order doesn't matter

Sets are the fastest tool in this topic, and three of the nine problems were set problems.

| fact | evidence |
|---|---|
| duplicates are silently removed | 07, 00:24:15–00:24:48 |
| you **cannot** index a set — order is not significant | 07, 00:26:39–00:26:58 |
| a set holds only **immutable** elements — a list raises `unhashable type` | 07, 00:28:29–00:29:14 |
| `{}` is a dict; an empty set is `set()` | 07, 00:24:54–00:25:49 |

The three operators (07, 00:27:00–00:28:22), run here:

```python
a = {1, 2, 3}
b = {3, 4, 5}
a | b      # {1, 2, 3, 4, 5}   union
a & b      # {3}               intersection
a - b      # {1, 2}            difference
```

Which one a problem wants:

| phrasing | operator |
|---|---|
| "in either" | `\|` |
| "in both" / "common" | `&` |
| "in the first but not the second" | `-` |

> [!warning] `-` is not always the answer
> [[18 Codio - Two sequences|18]] asked "in the first but not the second", which is literally `set(seq1) - set(seq2)` — **but that problem also required ascending order**, and sets have no order. So it needed a list, `not in`, `append`, then `sort()`. Read **all** the constraints, not just the first one.

### Counting distinct things
`len(set(nums))` — 07, 00:01:22. Compare with [[16 Codio - Number of distinct elements|16]], which **banned sets** and gave sorted input: there the same question needed a loop comparing each element with the one before it (`count = 1`, `range(1, len(nums))`, `nums[i] != nums[i-1]`). Same question, opposite constraint, opposite tool.

---

## Part 4 — Dictionaries: four patterns

**Keys must be immutable** (08, 00:02:08–00:03:01) — strings, numbers, tuples. Not lists, not sets.

**Lookup by key**, with square brackets (08, 00:04:42–00:06:49). A missing key raises `KeyError` — it does not fail quietly.

**Build in a loop, one key at a time** (08, 00:06:54–00:08:03). Create `d = {}` **before** the loop; inside it, it would reset every pass.

**Both directions.** The pattern from [[22 Codio - Dictionary of synonyms|22]]:

```python
d[words[0]] = words[1]
d[words[1]] = words[0]
```

Two assignments per pair, because the relationship ran both ways. Store one direction and half the lookups raise `KeyError`.

### Reading a count as a count
When the first line says *how many things follow*, it is not data — it is a number:

```python
n = int(input())
for i in range(n):
    ...
```

Without `int()`, `range(n)` fails with `TypeError: 'str' object cannot be interpreted as an integer`.

---

## Part 5 — Which rule each problem turned on

| # | Problem | The rule it tested |
|---|---|---|
| 14 | [[14 Codio - Even positions]] | `split()` makes a list; positions loop; `i % 2` |
| 15 | [[15 Codio - Neighbours of same sign]] | `range(len-1)`; **`and` binds tighter than `or`**; flag instead of `break` |
| 16 | [[16 Codio - Number of distinct elements]] | sorted order → compare with the previous element; count starts at 1 |
| 17 | [[17 Codio - Swap min and max]] | track **indices**, not values; `int()` before comparing; tuple swap |
| 18 | [[18 Codio - Two sequences]] | membership ≠ position; `append`; convert → filter → sort |
| 19 | [[19 Codio - First and last occurrence]] | positions loop over a **string**; `-1` sentinel; branch order |
| 20 | [[20 Codio - Number of distinct numbers]] | `len(set(nums))` |
| 21 | [[21 Codio - Number of common numbers]] | `set(a) & set(b)` |
| 22 | [[22 Codio - Dictionary of synonyms]] | bidirectional dictionary; `int(input())` for a count |

---

## Part 6 — The slips that actually bit

Consolidated from the nine problems, in order of frequency:

| # | Slip | Symptom | Fix |
|---|---|---|---|
| 1 | positions loop for a read-only job | works but confusing; or `IndexError` when writing back wasn't intended | values loop |
| 2 | values loop for a write-back job | **silently** no change — no error at all | positions loop |
| 3 | `sort()` before `int()` | output out of order, no error | convert first |
| 4 | `x = lst.sort()` | `x` is `None` | call it on its own line |
| 5 | `sort(lst)` | `NameError: name 'sort' is not defined` | it is a method: `lst.sort()` |
| 6 | missing brackets in a mixed `and`/`or` | one branch ignores a guard | bracket the whole condition |
| 7 | `range(len(nums))` with `i+1` | `IndexError` on the last pass | `range(len(nums) - 1)` |
| 8 | `seq1[i] != seq2[i]` | `IndexError` when lengths differ | `x not in seq2` |
| 9 | `new_list = [x]` | list keeps only the last item | `new_list.append(x)` |
| 10 | `int(whole_list)` | `TypeError` | convert element by element |
| 11 | variable never assigned (`s` vs `num`) | `NameError` | match the names |
| 12 | `num2 = (input)` | `AttributeError: 'function' object has no attribute 'split'` | `num2 = input()` |
| 13 | dict built with one direction only | `KeyError` on half the queries | assign both ways |
| 14 | `{}` used as an empty set | it is a dict | `set()` |

> [!warning] The dangerous ones
> 2, 3 and 4 fail **silently** — no traceback, wrong answer. Errors 5, 7, 8, 10, 11, 12 at least tell you where to look. When a result looks right but a check fails, suspect 2, 3 or 4 first.

---

## Practice

Mixed questions across all nine problems. Answers are collapsed — try first.

**1.** For `nums = ['5','3','2','3','2','4']`, what are `len(nums)` and `len(set(nums))`?
> [!success]- Answer
> `6` and `4`. The first counts elements, the second counts distinct values. Verified.

**2.** Which loop shape: "print every value over 10" — and which: "replace every value with its `int()`"?
> [!success]- Answer
> Values loop for the first (read only). Positions loop for the second (writes back into each slot).

**3.** What does `x = lst.sort()` leave in `x`, and in `lst`?
> [!success]- Answer
> `x` is `None`; `lst` is sorted. `sort` mutates and returns nothing.

**4.** `'20' < '4'` — true or false, and what does that mean for `sort()`?
> [!success]- Answer
> `True`, because text compares character by character. So `sort()` on strings orders them `['20','4','45']` instead of `[4,20,45]`. Convert to `int` first.

**5.** Why does `for x in nums: x = int(x)` change nothing?
> [!success]- Answer
> `x` is a copy of the element. Rebinding it does not touch the list. You must assign through the index: `nums[i] = int(nums[i])`.

**6.** Given `a = {1,2,3}` and `b = {3,4,5}`, give `a|b`, `a&b`, `a-b`, `b-a`.
> [!success]- Answer
> `{1,2,3,4,5}`, `{3}`, `{1,2}`, `{4,5}`.

**7.** "Numbers in the first sequence but not the second, in ascending order." Which two tools fight each other, and which one wins?
> [!success]- Answer
> `-` on sets is the literal answer, but sets have no order and the output must be ascending — so the list route wins: `not in` + `append` + `sort()`.

**8.** Why is `set()` needed for an empty set rather than `{}`?
> [!success]- Answer
> `{}` already means an empty **dictionary**. `type({})` is `dict`.

**9.** In "number of distinct elements" (no sets, sorted input), why does the count start at `1`?
> [!success]- Answer
> The first element is always distinct, but the loop starts at index 1 (it needs a previous element to compare against), so the first must be counted before the loop.

**10.** What is wrong with `d[words[0]] = words[1]` for a synonyms dictionary?
> [!success]- Answer
> Only one direction exists. Query the second word of a pair and you get `KeyError`. Both `d[a] = b` and `d[b] = a` are needed.

**11.** Why does `n = int(input())` need `int()` when `nums = input().split()` did not?
> [!success]- Answer
> `n` is used as a number in `range(n)`, which needs an integer. The other leads to `len(...)`, which already returns an integer.

**12.** A check fails but the output looks right. Name three silent failures to suspect.
> [!success]- Answer
> Values loop where a write-back was needed (2), `sort()` before `int()` (3), and `x = lst.sort()` giving `None` (4). All produce no traceback.

**13.** Which of the nine problems needed `int()` and which did not — and what is the rule?
> [!success]- Answer
> **Needed:** 15, 17, 18 (size comparisons and sorting). **Not needed:** 14, 16, 20, 21 (position, equality, membership, counting). Rule: convert before anything that depends on **size** or **order**.

**14.** Write the four lines that read a count `n`, then `n` pairs of words, storing each pair both ways, then read a query.
> [!success]- Answer
> ```python
> n = int(input())
> d = {}
> for i in range(n):
>     words = input().split()
>     d[words[0]] = words[1]
>     d[words[1]] = words[0]
> word = input()
> ```

---

> [!warning] Common slips
> - Choosing the loop shape by habit instead of by what the body does.
> - Converting to `int` too late — after a comparison or after a `sort`.
> - Assuming a method changed the list when it returned a new value, or the reverse.
> - Using `-` on sets when the problem also demands ordered output.
> - Building a dictionary with only one direction.
> - Forgetting `int()` on a line that is a **count**.

---

## Next
- Back to [[Principles of Programming/00 Progress]].
- Per-problem detail: [[14 Codio - Even positions|14]] → [[22 Codio - Dictionary of synonyms|22]].
- Source lectures: [[06 Objects, methods and mutation]], [[07 Lists and sets]], [[08 Dictionaries, tuples and strings]].
- Next topic: topic 4 covers matrices as nested lists — the nested loop that was correctly *not* used in these nine problems.
