---
topic: Principles of Programming (BUCI063H7), Topic 3.1, objects, methods and mutation
lecture: "~/Projects/ai-tutor/lectures/BUCI063H7/Objects_ methods and mutation_default_cf129c14.txt"
---
# Objects, methods and mutation

**The question:** why can you do some operations on some data types and not others?
**The answer:** data are **objects** with **state** and **behaviour**. A **method** is an operation on one specific object. A method either **changes** (mutates) the object or **returns something new**. If any method can change an object, the object is **mutable**.

> [!tip] The one idea
> Two kinds of methods:
> - **Mutating**: changes the object it's called on, and returns `None` (e.g. `append`).
> - **Non-mutating**: leaves the object alone and returns a new value (e.g. `difference`).
>
> So **never assign the result of a mutating method**: `x = my_list.append(...)` makes `x` equal to `None`.

*Timestamps are `hh:mm:ss`. Examples were run in Python.*

---

## Part 1 — What an object is (00:00:00–00:02:39)

"An object consists of some data and some operations that we can perform on that data" (00:00:40).

| Term | Meaning | Person example |
|---|---|---|
| **State** | the data of the object | weight, age, height (00:01:00–00:01:20) |
| **Behaviour** | operations on that data | eating: changes the weight (00:01:20–00:01:40) |
| **Identity** | lets you tell objects of the same type apart (00:02:39–00:03:17) | the variable name |

- Lists, sets, tuples and dictionaries are all objects (00:01:40).
- So are the **simple** types: booleans, integers, strings and floats (00:01:46–00:02:09).
- You'll define your own objects in topics 7 and 8 (object-oriented programming, 00:02:09–00:02:26).

### Identity is the variable name (00:02:39–00:03:17)
You can create many lists, many sets, many tuples. "How do we differentiate between two lists? Quite simply, using variables. Each list that we create will have a different variable name."

---

## Part 2 — Functions vs methods (00:03:17–00:06:24)

| | **Function** | **Method** |
|---|---|---|
| Belongs to an object? | **No**: "an operation that is not part of an object" (00:03:29) | **Yes**: "an operation on a specific object" (00:05:13) |
| Syntax | `function(arguments)` | `variable.method(arguments)` |
| Example | `len(my_list)` | `my_list.sort()` |

A function "may take other objects as arguments or return them as results" (00:03:45).

### A function: `len` (00:04:30–00:05:08)
"A very useful function because it works with pretty much all the collection data types." It returns the number of elements.
```python
len([1, 2, 3])      # 3
len({1, 2})         # 2
len("abc")          # 3
len((1, 2))         # 2
```
It isn't specific to one list, even though it takes a list as an argument.

### A method: `.sort()` (00:05:08–00:06:24)
Syntax: **variable name**, a **dot**, the **method name**, **arguments in brackets**.
```python
my_list.sort()      # [1, 3, 2] becomes [1, 2, 3]; no arguments here
```
The variable name goes first because it's the object's **identity**: you have to say *which* object (00:05:13–00:05:32).

### What methods exist on a list (00:06:34–00:06:57)
A preview of the next lecture ([[07 Lists and sets]]): add elements, remove items ("popping"), search for an element, sort, and reverse.

---

## Part 3 — Mutating methods (00:06:57–00:10:36)

> "We need to consider very carefully which methods modify the objects on which they're called on and which don't. And this is where we introduce the terms mutable and immutable objects." (00:06:57–00:07:15)

A **mutating method** "changes the state of an object that calls it" (00:07:20).

```python
my_list = ["one", "two"]                    # square brackets = list (00:08:18–00:08:30)
print(my_list)                              # ['one', 'two']

bigger_list = my_list.append("four")        # tries to capture the result
print(bigger_list)                          # None
print(my_list)                              # ['one', 'two', 'four']
```

What this shows:
- `append` **mutated** `my_list`: it now has three elements (00:09:52).
- `append` returned nothing, so `bigger_list` is `None` ("a null value ... it just means it's empty", 00:09:34–00:10:30).
- "This line of code here really doesn't make any sense" (00:10:11–00:10:21).

```
Before                       After  my_list.append("four")
my_list ──► [ "one", "two" ]   my_list ──► [ "one", "two", "four" ]   (SAME object, changed)
                               bigger_list ──► None
```

---

## Part 4 — Non-mutating methods (00:10:36–00:13:13)

A **non-mutating method** "doesn't change the state of an object". It produces **other objects** as return values (00:10:40–00:10:52).

Sometimes there is **both** a mutating and a non-mutating version that does the same action (00:10:52):

| | Non-mutating | Mutating |
|---|---|---|
| Method | `difference` | `difference_update` |
| Effect on `my_set` | unchanged | replaced by the difference |
| Returns | a **new** set | `None` |

```python
my_set = {1, 2, 3}

d = my_set.difference({1, 2})
print(d)             # {3}            new set
print(my_set)        # {1, 2, 3}      unchanged

my_set.difference_update({1, 2})
print(my_set)        # {3}            my_set itself changed
```
(00:11:34–00:12:56; set differences are in [[07 Lists and sets]].)

The lecture said `my_set.difference(...)` "returns a new set and doesn't modify the set on which it's been called upon", while `difference_update` "is a mutating version" (00:11:42–00:12:00).

---

## Part 5 — Mutable vs immutable (00:12:56–00:14:23)

> [!tip] The rule from the lecture
> - If **all** of an object's methods are non-mutating, "the object itself is **immutable**, because it is actually not possible to change the state of that object" (00:12:56–00:13:13).
> - It only takes **one** mutating method for the object to be **mutable** (00:13:13).

| Type | Mutable? | Evidence |
|---|---|---|
| list | **yes** | `append`, `sort` change it |
| set | **yes** | `add`, `difference_update` change it |
| tuple, string, int, float, bool | no | see [[08 Dictionaries, tuples and strings]] and [[02 Variables, assignment, input and output]] |

"Some of those data types are mutable, and some of them are immutable. And it's important when we start using those data types that we use the correct and most appropriate data type for our particular programming problem" (00:13:22–00:13:51).

---

> [!warning] Common slips
> - `x = my_list.append(...)`: `x` is `None`.
> - `x = my_list.sort()`: `x` is `None`, but `my_list` was sorted in place.
> - Expecting `difference` to change the set (use `difference_update`), or `difference_update` to give you a new set (it returns `None`).
> - Mixing up a function (`len(my_list)`) and a method (`my_list.sort()`).
> - Forgetting the object comes **first**: `variable.method(...)`.

> [!note] Not from the lecture
> `sort` and `reverse` return `None`, like `append` (I checked in Python). `pop` is different: it changes the list **and** gives back the removed item.

---

## Practice

**1.** For a person object with weight, age and height, which is state and which is behaviour: weight, eating?
> [!success]- Answer
> Weight is **state** (data). Eating is **behaviour** (an operation that changes the weight).

**2.** Function or method: `len(x)`, `x.sort()`? How can you tell from the syntax?
> [!success]- Answer
> `len(x)` is a **function** (the object is passed as an argument, and it works on any collection). `x.sort()` is a **method** (called on a specific object: variable, dot, method name).

**3.** What does this print?
```python
my_list = ["one", "two"]
bigger_list = my_list.append("four")
print(bigger_list)
print(my_list)
```
> [!success]- Answer
> `None`, then `['one', 'two', 'four']`. `append` mutates `my_list` and returns nothing.

**4.** With `my_set = {1, 2, 3}`, what are `my_set` and `d` after `d = my_set.difference({1, 2})`? Then what is `my_set` after `my_set.difference_update({1, 2})`?
> [!success]- Answer
> After `difference`: `d` is `{3}` and `my_set` is still `{1, 2, 3}` (non-mutating). After `difference_update`: `my_set` is `{3}` (mutating, and the call returned `None`).

**5.** What makes an object mutable?
> [!success]- Answer
> It only takes **one** mutating method you can call on it. If **all** its methods are non-mutating, it's immutable.

**6.** Mutating or non-mutating: `append`, `difference`, `difference_update`, `len`?
> [!success]- Answer
> `append`: mutating. `difference`: non-mutating. `difference_update`: mutating. `len`: not a method at all. It's a function that doesn't change the object either.

**7.** What's the identity of an object, as the lecture defines it?
> [!success]- Answer
> The variable name you assigned it to. That's how you tell one list from another.

**8.** What is wrong with `new_list = old_list.sort()`, and what do you write instead?
> [!success]- Answer
> `sort` is mutating and returns `None`, so `new_list` is `None`. Write `old_list.sort()` and then use `old_list`.

---

## Next
- [[07 Lists and sets]]: the first two collection types in depth.
