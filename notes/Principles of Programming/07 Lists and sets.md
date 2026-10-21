---
topic: Principles of Programming (BUCI063H7), Topic 3.2, lists and sets
lecture: "~/Projects/ai-tutor/lectures/BUCI063H7/Lists and sets_default.txt"
---
# Lists and sets

**The question:** how do you store a collection of values, and when do you pick a list or a set?
**The answer:** a **list** is ordered, indexable and allows duplicates. A **set** is unordered, removes duplicates and can't be indexed. Both are **mutable**.

> [!tip] The one idea
> Ask two questions about your data:
> - Does **order** matter? Are **duplicates** allowed?
> - Yes and yes → **list** (`[ ]`, index with `my_list[0]`).
> - No and no → **set** (`{ }`, test membership with `in`).

*Timestamps are `hh:mm:ss`. Examples were run in Python.*

---

## Part 1 — Lists (00:00:00–00:22:25)

"A collection of zero or more elements where the order is significant" (00:00:15–00:00:23). Square brackets, elements separated by commas. Elements can be any type: simple types, other collections, or types you define later (00:00:29–00:00:47).

```python
my_list = []            # an empty list (00:00:58–00:01:10)
len(my_list)            # 0
my_list = [1, 2, 3]
```
`len` is "not actually a method because it's not specific to the object" ([[06 Objects, methods and mutation]]) (00:01:22).

### Order matters (00:01:53–00:03:09)
```python
[1, 2, 3] == [1, 3, 2]     # False
```
"Because the elements are in a different order, these two lists are not the same." (Sets are the opposite, see Part 2.)

### Mixed types are allowed, but think first (00:03:09–00:04:03)
```python
mixed = [1, "2", 3.5]      # an int, a string and a float
```
In most Python implementations "if you start mixing data types in a list your code is not going to be very efficient. So think very carefully before mixing your data types."

### Indexing (00:04:03–00:06:48)
Square brackets **index** into a list. Counting starts at **0**: that's why element 0 is "the zeroth element". Indexes go from `0` to `number of elements - 1` (00:04:03–00:04:29).

```
 index        0    1    2
 negative    -3   -2   -1
 my_list = [  1,   2,   3 ]
```

```python
my_list = [1, 2, 3]
my_list[1]       # 2
my_list[3]       # IndexError: list index out of range
my_list[-1]      # 3   (the last element)
my_list[-2]      # 2   (last but one)
```
- Index `-1` is the last element, `-2` the one before, and so on. "Useful if you don't know how many elements in your list but you need to access the last but one" (00:05:36–00:06:14).
- For a 3-element list the valid indexes are `-3` to `+2` (00:06:19–00:06:48).

### Processing a list one element at a time (00:06:48–00:11:54)
You already know every tool needed: `for`, `range`, `len` and indexing ([[04 Loops]]) (00:06:48–00:07:34).

**Version 1: by index** (00:07:41–00:09:56):
```python
my_list = [5, 2, 1, 4, 7]
for index in range(len(my_list)):
    print(index, my_list[index])
```
- Use `len(my_list)` instead of writing `5`: "it's good practice not to assume the length of the list ... because we might put this code into a function" (00:08:30–00:08:43).
- `range(0, 5)` gives indexes `0` to `4`, exactly the valid ones (00:08:55–00:09:09).

**Version 2: by element** (00:10:28–00:11:54):
```python
for element in my_list:
    print(element)
```
When you "don't actually need to know the index as we go around the loop", this is "a much more succinct and elegant" way. `element` is set to each list item in turn (5, then 2, and so on).

> [!warning] Not from the lecture: changing a list while you loop
> `for element in my_list: element += 100` does **not** change the list. `element` is just a label on one item. To change items in place you need the index: `my_list[i] += 100`. I ran both: the first leaves `[100, 200]` unchanged, the second gives `[200, 300]`.

### Slicing (00:11:54–00:14:38)
Two indexes with a colon give "effectively a subset of the elements between two indexes" (00:11:57–00:12:13):

```python
my_list = [5, 2, 1, 4, 7]
my_list[2]       # 1            (a single element)
my_list[2:4]     # [1, 4]       (from index 2 up to 4 minus 1)
my_list[1:4]     # [2, 1, 4]
my_list[:4]      # [5, 2, 1, 4]   (left side missing: defaults to 0)
my_list[2:]      # [1, 4, 7]      (right side missing: defaults to the length)
```
The result starts at the first index and ends at the second **minus 1**, the same exclusive rule as `range` (00:12:54–00:13:09). Both sides are optional (00:13:23–00:14:19).

### Changing elements: lists are mutable (00:15:05–00:15:47)
```python
my_list[1] = 3      # [5, 2, 1, 4, 7] becomes [5, 3, 1, 4, 7]
```
"At this point, we can make an interesting observation that a list is **mutable**, because we've been able to change it."

### Methods (00:14:38–00:19:19)
The full list is in the Python documentation (data structures in the tutorial, docs.python.org) (00:14:38–00:14:58). All of these **mutate** the list.

| Method | What it does | Example | List afterwards |
|---|---|---|---|
| `append(x)` | add **one** element to the end (00:15:58–00:16:30) | `l.append(8)` | `[5, 3, 1, 4, 7, 8]` |
| `extend(items)` | add **several** elements to the end (00:16:32–00:17:22) | `l.extend([10, 11, 12])` | `[5, 3, 1, 4, 7, 8, 10, 11, 12]` |
| `insert(i, x)` | put `x` at index `i`; the rest move along one place (00:17:22–00:18:13) | `l.insert(2, 99)` | `[5, 3, 99, 1, 4, 7, 8, 10, 11, 12]` |
| `sort()` | sort into order, in place (00:18:23–00:18:54) | `[5,2,1,4,7].sort()` | `[1, 2, 4, 5, 7]` |
| `reverse()` | reverse the order, in place (00:18:54–00:19:19) | `[1,2,4,5,7].reverse()` | `[7, 5, 4, 2, 1]` |

- Arguments always go in **round brackets** (00:16:11).
- `extend` needs the items **inside square brackets** within the round brackets (00:17:01–00:17:12).
- `sort` is "a mutating method here in that it's changed the object on which it's operated on" (00:18:39).
- The lecturer also mentions merging lists with other lists (00:18:15). That isn't demonstrated; `[1, 2] + [3, 4]` gives `[1, 2, 3, 4]` (I checked, not from the lecture).

> [!warning] Not from the lecture: `append` vs `extend`
> `x.append([3, 4])` adds one element which is a list: `[1, 2, [3, 4]]`. `x.extend([3, 4])` adds two: `[1, 2, 3, 4]`.

> [!warning] Remember
> These return `None`, so never write `x = my_list.append(...)` or `x = my_list.sort()`.

### Nested lists: a matrix (00:19:19–00:22:25)
Elements can be other lists. A matrix is a list of lists (00:19:19–00:20:26):

```python
mtrx = [[1, 2, 3, 4],
        [5, 6, 7, 8],
        [9, 0, 1, 2]]
len(mtrx)        # 3   rows = elements in the outer list
len(mtrx[0])     # 4   columns = elements in each inner list
```

Access the element in row 2, column 1:
```python
mtrx[2][1]       # 0
```
- Longhand: take `mtrx[2]` (the inner list), then index it with `[1]` (00:20:37–00:21:19).
- Shorthand: "the first index will be the first level of nesting, and the second index will be the second level" (00:21:22–00:21:54).
- You can nest to "any arbitrary level": lists of tuples, of dictionaries (00:21:59–00:22:21). Matrices come back in topic 4.

---

## Part 2 — Sets (00:22:33–00:30:37)

### What a set is
"A collection of zero or more elements where the order is not significant. And also we cannot have duplicates in a set." (Sets 00:22:40–00:22:50)

The lecturer ties this to maths: you already know sets from your mathematics.

### Creating a set
Curly brackets (00:23:04–00:23:09). Lists use square brackets, sets use curly brackets.

```python
s1 = {1, 2.5, "a"}
```

The lecture mixes an integer, a float, a string and a boolean in one set (00:23:14–00:23:22). Like a list, a set can mix types.

> [!note] Not from the lecture
> `{1, 2.5, "a", True}` ends up with only `1`, because `True == 1` and a set keeps one copy of equal elements. Avoid mixing `True` with `1` in a set.

### Order does not matter
The lecture swaps two elements in a second set and compares with `==` (00:23:35–00:24:13). For a list the result was `False`. For sets it's `True`:

```python
{1, 2, 3} == {3, 2, 1}      # True
[1, 2, 3] == [3, 2, 1]      # False
```

This is "a key difference between a list and a set" (00:23:26–00:23:29).

### No duplicates
The lecture builds a set with `3.6` twice. It doesn't give an error, but the duplicate is removed when you print it (00:24:15–00:24:48).

```python
{3.6, 3.62, 3.6}            # {3.6, 3.62}
```

### Empty set: a trap
(00:24:54–00:25:49)

```python
type([])        # list
type({})        # dict   <-- not a set
type(set())     # set
```

An empty list is `[]`, so it's natural to expect `{}` to be an empty set. It's a dictionary. To make an empty set, call `set()`.

This is why `restricted_included` starts with `s = set()` ([[11 Codio - restricted_included]]).

### Adding with `add`
(00:26:09–00:26:35)

```python
s = {1, 2, 3}
s.add(5)        # {1, 2, 3, 5}
s.add(3)        # {1, 2, 3, 5}  (already there, nothing changes)
```

- `add` changes the set in place, like `append` on a list. It returns `None`, so don't assign it.
- The new element doesn't necessarily go at the end. "That doesn't actually matter, because remember, the order is not significant" (00:26:25–00:26:35).

### No indexing
(00:26:35–00:26:58, 00:29:39–00:29:46)

```python
{1, 2}[0]       # TypeError: 'set' object is not subscriptable
```

"It's actually an invalid operation to assume the ordering of a set." No operation on sets relies on order, so indexing makes no sense.

### Set operations
(00:27:00–00:28:22) With `s1 = {1, 2, 3}` and `s2 = {3, 4, 5}`:

| Operation | Symbol | Meaning | Result |
|---|---|---|---|
| union | `s1 \| s2` | all elements in either set (duplicates removed) | `{1, 2, 3, 4, 5}` |
| intersection | `s1 & s2` | elements in both | `{3}` |
| difference | `s1 - s2` | elements in `s1` that are not in `s2` | `{1, 2}` |

Order matters for difference: `s2 - s1` is `{4, 5}`.

Used in the Codio problem: `s <= s2` means "every element of `s` is in `s2`". It isn't on the lecture slide, but I ran it:

```python
{3, 4} <= {3, 4, 5}     # True
{3, 6} <= {3, 4, 5}     # False
```

Membership works as for other collections: `3 in {3, 4}` is `True` and `7 not in {3, 4}` is `True`.

### What can go in a set
(00:28:29–00:28:57, 00:29:05–00:29:14)

"The data types that we can store in a set have to be immutable."

| Element | In a set? | Why |
|---|---|---|
| `5`, `2.5`, `"hi"`, `True` | yes | immutable (00:28:40–00:28:48) |
| `(1, 2)` (a tuple) | yes | immutable (I checked this in Python) |
| `[1, 2]` (a list) | no | mutable |
| `{3}` (a set) | no | mutable |

```python
{[1, 2]}    # TypeError: unhashable type: 'list'
```

The error message is `unhashable type: list` (00:29:06–00:29:08). For now, read it as "mutable, so not allowed".

### Set vs list (the lecture's summary, 00:29:18–00:30:22)

| | List | Set |
|---|---|---|
| Mutable | yes | yes |
| Ordered | yes | no |
| Indexing | yes | no (`not subscriptable`) |
| Duplicates | allowed | removed |
| Can store | any object | immutable objects only |

---

> [!warning] Common slips
> - Indexing a set (`s[0]`): sets have no order, so no index.
> - Writing `{}` for an empty set: it's a dictionary. Use `set()`.
> - Putting a list or a set inside a set.
> - Going past the end of a list: for 3 elements the last index is `2`, and `[3]` is an `IndexError`.
> - Assigning the result of `append`, `sort`, `add` or `reverse`: they return `None`.
> - Expecting `my_list[1:4]` to include index 4: the end is excluded.

---

## Practice

### Lists

**1.** What are `my_list[2]`, `my_list[-1]`, `my_list[-2]` and `my_list[1:4]` for `my_list = [5, 2, 1, 4, 7]`?
> [!success]- Answer
> `1`, `7`, `4`, `[2, 1, 4]`. The slice runs from index 1 up to 4 minus 1.

**2.** For a list with 4 elements, what are the valid indexes? What happens at `my_list[4]`?
> [!success]- Answer
> `0` to `3`, and `-4` to `-1`. `my_list[4]` is `IndexError: list index out of range`.

**3.** What is `my_list[:3]` and `my_list[3:]` for `my_list = [5, 2, 1, 4, 7]`?
> [!success]- Answer
> `[5, 2, 1]` and `[4, 7]`. A missing left side defaults to `0`, and a missing right side defaults to the length.

**4.** With `l = [5, 3, 1, 4, 7]`, what is `l` after `l.append(8)`, `l.extend([10, 11])` and `l.insert(2, 99)`?
> [!success]- Answer
> `[5, 3, 99, 1, 4, 7, 8, 10, 11]`. `append` adds one at the end, `extend` adds several at the end, and `insert(2, 99)` puts 99 at index 2 so the rest move along.

**5.** Why is `x = my_list.sort()` a mistake?
> [!success]- Answer
> `sort` is a mutating method and returns `None`. `my_list` gets sorted in place, but `x` is `None`.

**6.** With `mtrx = [[1, 2, 3, 4], [5, 6, 7, 8], [9, 0, 1, 2]]`, what are `len(mtrx)`, `len(mtrx[0])` and `mtrx[2][1]`?
> [!success]- Answer
> `3` (rows), `4` (columns), and `0`. `mtrx[2]` is `[9, 0, 1, 2]`, and `[1]` of that is `0`.

**7.** Write a loop that adds 100 to every number in `salaries`, changing the list itself. Why doesn't `for element in salaries: element += 100` work?
(Not from the lecture, but important.)
> [!success]- Answer
> ```python
> for i in range(len(salaries)):
>     salaries[i] += 100
> ```
> `element` is only a label for one item, so `element += 100` makes a new number and leaves the list alone. You need the index to assign back into the list.


### Sets

**1.** What type is `{}`? How do you make an empty set?
> [!success]- Answer
> `dict`. Use `set()` for an empty set (00:25:27–00:25:49).

**2.** What does `{1, 2, 2, 3, 3, 3}` give?
> [!success]- Answer
> `{1, 2, 3}`. Duplicates are removed (00:24:40–00:24:48).

**3.** What do these two lines give?
```python
{4, 5, 6} == {6, 5, 4}
[4, 5, 6] == [6, 5, 4]
```
> [!success]- Answer
> `True`, then `False`. Order doesn't matter in a set but does in a list (00:23:35–00:24:13).

**4.** With `a = {1, 2, 3, 4}` and `b = {3, 4, 5}`, what are `a | b`, `a & b`, `a - b` and `b - a`?
> [!success]- Answer
> `a | b` is `{1, 2, 3, 4, 5}`, `a & b` is `{3, 4}`, `a - b` is `{1, 2}`, `b - a` is `{5}`.

**5.** What happens on `{[1, 2], 3}`? And on `{(1, 2), 3}`? Why?
> [!success]- Answer
> `{[1, 2], 3}` gives `TypeError: unhashable type: 'list'`, because a set can't hold a mutable element. `{(1, 2), 3}` works because a tuple is immutable.

**6.** Fill the blank so the function returns `True` only if every element of `s1` below `limit` is also in `s2`:
```python
def only_small_in_both(s1, s2, limit):
    for el in s1:
        if el < limit and ??:
            return False
    return True
```
What does `only_small_in_both({1, 2, 50}, {1, 2}, 10)` return?
> [!success]- Answer
> `el not in s2`. It returns `True`: 50 is not below 10, so it's ignored, and 1 and 2 are both in `s2`.


---

## Next
- [[08 Dictionaries, tuples and strings]]: pairs, fixed sequences and text.
